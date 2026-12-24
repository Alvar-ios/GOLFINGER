-- Golfinger · propuesta del 24 de diciembre de 2026. SIN APLICAR: espera el visto bueno de Álvaro.
-- Todo es nuevo salvo tres funciones de amigos que se sustituyen: golf_friends, golf_friend_ask y golf_friend_answer.
-- No cambia ninguna tabla que ya existe ni toca datos de nadie. Para deshacerlo: deshacer.sql, en esta misma carpeta.

-- ---------- 1. Solicitudes de amistad ----------
-- Hoy, quien sabe tu código de amigo (sale en las tablas) puede hacerse amigo tuyo sin que tú digas nada. Con esto:
--   · con tu enlace, que lleva una clave tuya, funciona como siempre: tú ya has dicho que sí y decide el otro;
--   · sin la clave, te llega una solicitud y decides tú. Si dices que no, esa persona no puede volver a pedírtelo en 30 días.
create table golf.fno (
  player uuid not null references golf.players(id) on delete cascade,
  who uuid not null references golf.players(id) on delete cascade,
  at timestamptz not null default now(),
  primary key (player, who)
);
create index fno_who on golf.fno(who);
alter table golf.fno enable row level security;
revoke all on golf.fno from public, anon, authenticated;

create function golf.amk(p uuid) returns text language sql stable security definer set search_path to '' as $function$
 select left(encode(sha256(convert_to((select v from golf.conf where k='salt')||':amigo:'||p::text,'UTF8')),'hex'),10) $function$;

drop function public.golf_friend_ask(text, text);
create function public.golf_friend_ask(p_code text, p_tag text, p_key text default null) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare me uuid := golf.who(p_code); a golf.players; ck boolean; begin perform golf.hit('friend',60);
 select * into a from golf.players where tag=upper(btrim(p_tag));
 if a.id is null then raise exception 'Ese enlace de amistad ya no vale.'; end if;
 if a.id=me then return jsonb_build_object('name',a.name,'state','self'); end if;
 if exists(select 1 from golf.friends where player=me and friend=a.id) then return jsonb_build_object('name',a.name,'state','friends','hcp',a.hcp); end if;
 ck := coalesce(p_key=golf.amk(a.id),false);
 -- los dos han dicho que sí: él me lo pidió y ahora se lo pido yo, o se lo pedí y ahora traigo su enlace
 if (not ck and exists(select 1 from golf.freq where fr=a.id and too=me)) or (ck and exists(select 1 from golf.freq where fr=me and too=a.id)) then
  insert into golf.friends(player,friend) values(me,a.id),(a.id,me) on conflict do nothing;
  delete from golf.freq where (fr=me and too=a.id) or (fr=a.id and too=me); delete from golf.fno where (player=me and who=a.id) or (player=a.id and who=me);
  return jsonb_build_object('name',a.name,'state','friends','hcp',a.hcp); end if;
 if ck then insert into golf.freq(fr,too) values(a.id,me) on conflict do nothing; return jsonb_build_object('name',a.name,'state','pending','hcp',a.hcp,'tag',a.tag); end if;
 -- sin clave: decide él. Si hace poco dijo que no, no se le vuelve a molestar (y a mí no se me cuenta)
 if not a.hidden and not exists(select 1 from golf.fno where player=a.id and who=me and at>now()-interval '30 days') then
  if (select count(*) from golf.freq where fr=me)>=60 then raise exception 'Tienes demasiadas solicitudes sin responder.'; end if;
  insert into golf.freq(fr,too) values(me,a.id) on conflict do nothing; end if;
 return jsonb_build_object('name',a.name,'state','sent','hcp',a.hcp); end $function$;

create or replace function public.golf_friend_answer(p_code text, p_tag text, p_ok boolean) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare me uuid := golf.who(p_code); a uuid; begin
 select id into a from golf.players where tag=upper(btrim(p_tag));
 if a is null or not exists(select 1 from golf.freq where fr=a and too=me) then raise exception 'Esa solicitud ya no está.'; end if;
 delete from golf.freq where (fr=a and too=me) or (fr=me and too=a);
 if p_ok then insert into golf.friends(player,friend) values(me,a),(a,me) on conflict do nothing; delete from golf.fno where (player=me and who=a) or (player=a and who=me);
 else insert into golf.fno(player,who) values(me,a) on conflict (player,who) do update set at=now(); end if;
 return '{"ok":true}'::jsonb; end $function$;

create or replace function public.golf_friends(p_code text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare me uuid := golf.who(p_code); begin
 return jsonb_build_object('tag',(select tag from golf.players where id=me),'hcp',(select hcp from golf.players where id=me),'key',golf.amk(me),
  'requests',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hcp',p.hcp) order by q.at desc) from golf.freq q join golf.players p on p.id=q.fr where q.too=me),'[]'::jsonb),
  'sent',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag) order by q.at desc) from golf.freq q join golf.players p on p.id=q.too where q.fr=me),'[]'::jsonb),
  'friends',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hcp',p.hcp,
   'rounds',(select count(distinct rid) from golf.rounds r where r.player=p.id),'best18',(select min(total) from golf.rounds r where r.player=p.id and course='c'),
   'last',(select max(at) from golf.scores s where s.player=p.id)) order by p.name) from golf.friends f join golf.players p on p.id=f.friend where f.player=me),'[]'::jsonb)); end $function$;

-- ---------- 2. Clasificación del evento de la semana ----------
-- Tabla propia: no se mezcla con scores ni rounds, así que no afecta al hándicap, a las estadísticas ni a The Challenge.
create table golf.evt (
  sem integer not null,
  player uuid not null references golf.players(id) on delete cascade,
  rid uuid not null,
  total smallint not null,
  sc smallint[] not null,
  at timestamptz not null default now(),
  primary key (sem, player, rid)
);
create index evt_total on golf.evt(sem, total, at);
create index evt_player on golf.evt(player, at);
alter table golf.evt enable row level security;
revoke all on golf.evt from public, anon, authenticated;

create function public.golf_evt(p_code text, p_sem integer, p_rid uuid, p_sc integer[]) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid := golf.who(p_code); s numeric := extract(epoch from now()-'2026-12-21 00:00:00+01'::timestamptz); w int; t int; mejor int; pos int; tot int; begin
 w := floor(s/604800);
 if p_rid is null or p_sc is null or array_ndims(p_sc) is distinct from 1 or cardinality(p_sc)<>3 or exists(select 1 from unnest(p_sc) x where x is null or x not between 1 and 40) then raise exception 'Datos no válidos.'; end if;
 -- vale la semana en curso; la anterior, dos horas más para quien estuviera terminando
 if p_sem is null or not (p_sem=w or (p_sem=w-1 and s-w*604800<7200)) then raise exception 'Ese evento ya ha terminado.'; end if;
 if (select count(*) from golf.evt where player=i and at>now()-interval '1 day')>=80 then raise exception 'Demasiados resultados por hoy.'; end if;
 select sum(x) into t from unnest(p_sc) x;
 insert into golf.evt(sem,player,rid,total,sc) values(p_sem,i,p_rid,t,p_sc::smallint[]) on conflict do nothing;
 select min(total) into mejor from golf.evt where sem=p_sem and player=i;
 select 1+count(*) filter (where m<mejor), 1+count(*) into pos,tot from (select c.player,min(c.total) m from golf.evt c join golf.players p on p.id=c.player and p.world and not p.hidden where c.sem=p_sem and c.player<>i group by c.player) q;
 return jsonb_build_object('total',t,'best',mejor,'pos',pos,'of',tot); end $function$;

create function public.golf_evt_board(p_code text default null, p_sem integer default null) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid; w int := coalesce(p_sem, floor(extract(epoch from now()-'2026-12-21 00:00:00+01'::timestamptz)/604800)::int); begin perform golf.hit('board',900);
 if p_code is not null then select id into i from golf.players where token=golf.tok(p_code); end if;
 return (with b as(select distinct on(c.player) c.player,c.total v,c.at,p.name,p.hcp,p.tag from golf.evt c join golf.players p on p.id=c.player where c.sem=w and ((p.world and not p.hidden) or p.id=i) order by c.player,c.total,c.at),
  c as(select b.*,rank() over(order by v) r,row_number() over(order by v,at) o from b)
  select jsonb_build_object('sem',w,'total',(select count(*) from c),
   'rows',coalesce((select jsonb_agg(jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'me',coalesce(player=i,false),'at',at) order by o) from c where o<=50),'[]'::jsonb),
   'me',(select jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'me',true) from c where player=i and o>50))); end $function$;

-- ---------- 3. Torneos de varios días entre colegas ----------
-- Un torneo son entre 2 y 7 jornadas en un grupo. Cada día se abre una (a las 00:00 de Madrid) y se puede jugar cualquiera de las abiertas
-- hasta un día después de la última. Cada jornada es una partida normal del grupo, así que se juega y se ve como las de siempre.
create table golf.cups (
  id uuid primary key default gen_random_uuid(),
  code text not null unique default golf.short(8),
  group_id uuid not null references golf.groups(id) on delete cascade,
  autor uuid references golf.players(id) on delete set null,
  name text not null check (char_length(name) between 2 and 24),
  courses text[] not null check (cardinality(courses) between 2 and 7),
  tee text not null,
  swing text not null,
  wind smallint check (wind between 1 and 3),
  starts date not null,
  created_at timestamptz not null default now()
);
create index cups_group on golf.cups(group_id, created_at desc);
create index cups_autor on golf.cups(autor);
create table golf.cup_days (
  cup uuid not null references golf.cups(id) on delete cascade,
  n smallint not null,
  match_id uuid not null references golf.matches(id) on delete cascade,
  primary key (cup, n)
);
create index cup_days_match on golf.cup_days(match_id);
alter table golf.cups enable row level security;
alter table golf.cup_days enable row level security;
revoke all on golf.cups, golf.cup_days from public, anon, authenticated;

create function golf.cup_fin(c golf.cups) returns timestamptz language sql immutable set search_path to '' as $function$
 select ((c.starts+cardinality(c.courses)+1)::timestamp at time zone 'Europe/Madrid') $function$;

-- crea las partidas de las jornadas que ya toca abrir
create function golf.cup_abre(c golf.cups) returns void language plpgsql security definer set search_path to '' as $function$
declare d int := (now() at time zone 'Europe/Madrid')::date-c.starts+1; k int; m uuid; begin
 if now()>=golf.cup_fin(c) or (select count(*) from golf.cup_days where cup=c.id)>=least(d,cardinality(c.courses)) then return; end if;
 perform pg_advisory_xact_lock(hashtext('cup'||c.id::text));
 for k in 1..least(d,cardinality(c.courses)) loop
  if not exists(select 1 from golf.cup_days where cup=c.id and n=k) then
   insert into golf.matches(code,group_id,seed,hole,tee,by,course,fmt,pairs,wind,swing,hcp) values(golf.short(8),c.group_id,floor(random()*2147483646)::int,null,c.tee,c.autor,c.courses[k],'stroke',false,c.wind,c.swing,false) returning id into m;
   insert into golf.cup_days(cup,n,match_id) values(c.id,k,m); end if; end loop; end $function$;

create function golf.cup_j(c golf.cups, me uuid) returns jsonb language sql stable security definer set search_path to '' as $function$
 with d as(select k n,c.courses[k] course,x.match_id,m.code,((c.starts+k-1)::timestamp at time zone 'Europe/Madrid') abre,
   (select sum(h.par) from golf.hole_info h where case c.courses[k] when 'a' then h.hole between 1 and 9 when 'b' then h.hole between 10 and 18 when 'c' then h.hole between 1 and 18 when 'p' then h.hole between 101 and 109 when 'q' then h.hole between 110 and 118 else h.hole between 101 and 118 end) par
   from generate_series(1,cardinality(c.courses)) k left join golf.cup_days x on x.cup=c.id and x.n=k left join golf.matches m on m.id=x.match_id),
 e as(select d.n,d.par,q.player,q.total,cardinality(q.sc) k from d join golf.entries q on q.match_id=d.match_id where q.total is null or q.at<golf.cup_fin(c)),
 t as(select player,count(total) hechas,sum(total) tot,sum(total-par) filter(where total is not null) dif,jsonb_object_agg(n,total) filter(where total is not null) dias from e group by player)
 select jsonb_build_object('code',c.code,'name',c.name,'by',(select name from golf.players where id=c.autor),'mio',c.autor=me,'tee',c.tee,'swing',c.swing,'wind',c.wind,'fin',golf.cup_fin(c),'acabado',now()>=golf.cup_fin(c),
  'dias',(select jsonb_agg(jsonb_build_object('n',n,'course',course,'par',par,'abre',abre,'code',code,'total',(select total from e where e.n=d.n and e.player=me),'hoyos',(select k from e where e.n=d.n and e.player=me)) order by n) from d),
  'tabla',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hi',p.hcp,'me',p.id=me,'n',hechas,'tot',tot,'dif',dif,'dias',coalesce(dias,'{}'::jsonb)) order by hechas desc,dif,tot,p.name) from t join golf.players p on p.id=t.player),'[]'::jsonb)) $function$;

create function public.golf_cup_new(p_code text, p_group text, p_name text, p_courses text[], p_tee text, p_swing text, p_wind integer default null) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid := golf.who(p_code); g uuid; c golf.cups; begin perform golf.okt(p_tee,p_swing); perform golf.hit('match',60);
 select x.id into g from golf.groups x join golf.members y on y.group_id=x.id and y.player=i where x.code=upper(btrim(p_group)); if g is null then raise exception 'No estás en ese grupo.'; end if;
 if p_courses is null or array_ndims(p_courses) is distinct from 1 or cardinality(p_courses) not between 2 and 7 or exists(select 1 from unnest(p_courses) x where x is null or x not in ('a','b','c','p','q','r')) or p_wind not between 1 and 3 then raise exception 'Datos no válidos.'; end if;
 if (select count(*) from golf.cups q where q.group_id=g and now()<golf.cup_fin(q))>=3 then raise exception 'Este grupo ya tiene tres torneos en marcha.'; end if;
 insert into golf.cups(group_id,autor,name,courses,tee,swing,wind,starts) values(g,i,golf.clean(p_name,2,24),p_courses,p_tee,p_swing,p_wind,(now() at time zone 'Europe/Madrid')::date) returning * into c;
 perform golf.cup_abre(c); return golf.cup_j(c,i); end $function$;

create function public.golf_cups(p_code text, p_group text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid := golf.who(p_code); g uuid; c golf.cups; r jsonb := '[]'::jsonb; begin
 select x.id into g from golf.groups x join golf.members y on y.group_id=x.id and y.player=i where x.code=upper(btrim(p_group)); if g is null then raise exception 'No estás en ese grupo.'; end if;
 for c in select * from golf.cups q where q.group_id=g and now()<golf.cup_fin(q)+interval '7 days' order by q.created_at desc limit 4 loop perform golf.cup_abre(c); r := r||jsonb_build_array(golf.cup_j(c,i)); end loop;
 return r; end $function$;

-- quien lo crea puede quitarlo. Las partidas ya jugadas se quedan en el grupo como partidas normales
create function public.golf_cup_del(p_code text, p_cup text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid := golf.who(p_code); begin delete from golf.cups where code=upper(btrim(p_cup)) and autor=i; if not found then raise exception 'Solo puede quitarlo quien lo creó.'; end if; return '{"ok":true}'::jsonb; end $function$;

-- ---------- 4. Métricas de cada publicación en redes, para el panel ----------
-- Solo se lee con la contraseña del panel. altas: jugadores nuevos en las 24 horas siguientes; antes: media de altas al día de la semana anterior.
create table golf.social (
  red text not null check (red in ('ig','tt')),
  id text not null,
  url text,
  tipo text,
  texto text,
  at timestamptz not null,
  v jsonb not null default '{}'::jsonb,
  upd timestamptz not null default now(),
  primary key (red, id)
);
alter table golf.social enable row level security;
revoke all on golf.social from public, anon, authenticated;

create function public.golf_admin_social(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw);
 return jsonb_build_object('upd',(select max(upd) from golf.social),'posts',coalesce((select jsonb_agg(jsonb_build_object('red',s.red,'id',s.id,'url',s.url,'tipo',s.tipo,'texto',s.texto,'at',s.at,'v',s.v,
  'altas',(select count(*) from golf.players p where p.created_at>=s.at and p.created_at<s.at+interval '24 hours'),
  'antes',(select round(count(*)/7.0,1) from golf.players p where p.created_at>=s.at-interval '7 days' and p.created_at<s.at)) order by s.at desc) from golf.social s),'[]'::jsonb)); end $function$;

-- ---------- permisos ----------
revoke all on function golf.amk(uuid), golf.cup_fin(golf.cups), golf.cup_abre(golf.cups), golf.cup_j(golf.cups,uuid) from public;
revoke all on function public.golf_friend_ask(text,text,text), public.golf_friend_answer(text,text,boolean), public.golf_friends(text), public.golf_evt(text,integer,uuid,integer[]), public.golf_evt_board(text,integer), public.golf_cup_new(text,text,text,text[],text,text,integer), public.golf_cups(text,text), public.golf_cup_del(text,text), public.golf_admin_social(text) from public;
grant execute on function public.golf_friend_ask(text,text,text), public.golf_friend_answer(text,text,boolean), public.golf_friends(text), public.golf_evt(text,integer,uuid,integer[]), public.golf_evt_board(text,integer), public.golf_cup_new(text,text,text,text[],text,text,integer), public.golf_cups(text,text), public.golf_cup_del(text,text), public.golf_admin_social(text) to anon, authenticated, service_role;
notify pgrst, 'reload schema';
