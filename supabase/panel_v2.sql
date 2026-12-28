-- Golfinger · panel nuevo: cifras corregidas, journey, grupos con sus miembros y estado del sistema.
-- APLICADO el 28 de diciembre de 2026.
-- Todo es nuevo salvo golf.geo_apunta() (solo aprende a distinguir iPad de Mac). No borra ni cambia ningún dato de jugadores.
-- Las funciones viejas del panel (golf_admin, golf_admin_perf) se quedan como están, por si hubiera que volver atrás.
-- Para deshacerlo:
--   drop function public.golf_panel(text), public.golf_panel_ux(text,int), public.golf_panel_sis(text), public.golf_panel_jug(text), public.golf_visita(jsonb), golf.panel(), golf.panel_jug(), golf.panel_ux(int), golf.panel_sis();
--   drop view golf.vueltas_v, golf.hoyos_v; drop table golf.visitas; alter table golf.geo drop column tz; select cron.unschedule('golf-visitas-clean');
--   y volver a crear golf.geo_apunta() como está en panel_jugadores.sql

-- ---------- 1. Qué es un hoyo y qué es una vuelta ----------
-- Hoyos: los sueltos y de vuelta (golf.scores) y los de partida que no estaban ahí (golf.shots). Sin esto, quien solo juega partidas sale como si no hubiera jugado.
create view golf.hoyos_v as
 select s.player,s.rid,s.hole,s.n,s.tee,s.assist,s.at,false partida from golf.scores s
 union all
 select h.player,e.rid,h.hole,null::smallint,m.tee,coalesce(m.swing,e.assist),h.at,true
  from golf.shots h join golf.entries e on e.match_id=h.match_id and e.player=h.player join golf.matches m on m.id=h.match_id
  where h.done and not exists(select 1 from golf.scores s where s.player=h.player and s.rid=e.rid and s.hole=h.hole);

-- Vueltas: una vuelta de 18 se guarda en tres filas (ida, vuelta y total). Aquí es una sola.
create view golf.vueltas_v as
 select q.player,q.rid,case when q.curso in ('p','q','r') then 'pe' when q.curso in ('j','k','l') then 'cc' else 'cn' end campo,q.curso,q.curso in ('c','r','l') es18,q.total,
  q.total-(select sum(i.par) from golf.hole_info i where i.hole between (case q.curso when 'b' then 10 when 'p' then 101 when 'q' then 110 when 'r' then 101 when 'j' then 301 when 'k' then 310 when 'l' then 301 else 1 end) and (case q.curso when 'a' then 9 when 'b' then 18 when 'c' then 18 when 'p' then 109 when 'q' then 118 when 'r' then 118 when 'j' then 309 else 318 end)) dif,q.tee,q.assist,q.at
  from (select distinct on (r.player,r.rid) r.player,r.rid,coalesce(r.course,'b') curso,r.total,r.tee,r.assist,r.at from golf.rounds r where r.total is not null order by r.player,r.rid,(r.course in ('c','r','l')) desc nulls last,r.at desc) q
 union all
 select x.player,x.rid,'xm','xm',true,x.total,x.total-72,'amarillas','mid',x.at from golf.xmas x where not x.test and x.total is not null;

revoke all on golf.hoyos_v, golf.vueltas_v from public, anon, authenticated;

-- ---------- 2. Visitas: el recorrido de cada sesión, sin nombre ----------
-- Una fila por sesión del juego. No lleva jugador ni IP: «vd» es una huella de un solo día (cambia cada día y no se puede deshacer) para contar personas distintas. Se borra a los 90 días.
create table golf.visitas (
  sid text primary key,
  at timestamptz not null default now(),
  last timestamptz not null default now(),
  vd text,
  pais text,
  disp text,
  br text,
  src text,
  nuevo boolean,
  nombre boolean,
  ver text,
  carga integer,
  pasos jsonb not null default '{}'::jsonb,
  hoyos smallint not null default 0,
  golpes integer not null default 0,
  fin text,
  segs integer not null default 0
);
create index visitas_at on golf.visitas(at);
alter table golf.visitas enable row level security;
revoke all on golf.visitas from public, anon, authenticated;

create function public.golf_visita(p jsonb) returns void
language plpgsql security definer set search_path to '' as $function$
declare h json; s text; w text; c text; q jsonb; begin
 if p is null or jsonb_typeof(p)<>'object' or length(p::text)>3000 then return; end if;
 s := left(coalesce(p->>'sid',''),40); if s !~ '^[a-z0-9]{10,40}$' then return; end if;
 h := nullif(current_setting('request.headers', true),'')::json;
 c := upper(coalesce(h->>'cf-ipcountry','')); if c !~ '^[A-Z][A-Z0-9]$' then c := '??'; end if;
 w := left(encode(sha256(convert_to((select v from golf.conf where k='salt')||current_date::text||coalesce(split_part(h->>'x-forwarded-for',',',1),'-')||coalesce(h->>'user-agent',''),'UTF8')),'hex'),16);
 if not exists(select 1 from golf.visitas where sid=s) and (select count(*) from golf.visitas where at>now()-interval '1 minute')>200 then return; end if;
 q := coalesce((select jsonb_object_agg(k,least(86400000,greatest(0,v::numeric))::int) from (select k,v from jsonb_each_text(case when jsonb_typeof(p->'pasos')='object' then p->'pasos' else '{}'::jsonb end) t(k,v) where k ~ '^[a-z0-9]{2,12}$' and v ~ '^[0-9]{1,9}$' limit 30) z),'{}'::jsonb);
 insert into golf.visitas as g(sid,vd,pais,disp,br,src,nuevo,nombre,ver,carga,pasos,hoyos,golpes,fin,segs)
  values(s,w,c,left(p->>'disp',12),left(p->>'br',14),left(p->>'src',20),(p->>'nuevo')::boolean,(p->>'nombre')::boolean,left(p->>'ver',16),least(300000,greatest(0,(p->>'carga')::int)),q,
   least(500,greatest(0,coalesce((p->>'hoyos')::int,0))),least(9999,greatest(0,coalesce((p->>'golpes')::int,0))),left(p->>'fin',24),least(86400,greatest(0,coalesce((p->>'segs')::int,0))))
  on conflict (sid) do update set last=now(),nombre=coalesce(excluded.nombre,g.nombre),carga=coalesce(g.carga,excluded.carga),pasos=excluded.pasos||g.pasos,hoyos=greatest(g.hoyos,excluded.hoyos),golpes=greatest(g.golpes,excluded.golpes),fin=excluded.fin,segs=greatest(g.segs,excluded.segs)
   where g.at>now()-interval '1 day';
exception when others then return; end $function$;

-- ---------- 3. iPad y zona horaria ----------
-- Un iPad se presenta como si fuera un Mac. El juego lo sabe y lo manda en x-client-info («gf;ipad;Europe/Madrid»). La zona horaria sirve para comprobar el país.
alter table golf.geo add column tz text;
create or replace function golf.geo_apunta() returns trigger language plpgsql security definer set search_path to '' as $function$
declare h json; p text; d text; u text; i text; z text; begin
 h := nullif(current_setting('request.headers', true),'')::json; if h is null then return null; end if;
 p := upper(coalesce(h->>'cf-ipcountry','')); if p !~ '^[A-Z][A-Z0-9]$' then p := '??'; end if;
 u := lower(coalesce(h->>'user-agent','')); i := coalesce(h->>'x-client-info','');
 d := case when coalesce(h->>'origin','') like 'capacitor:%' then 'app'
  when u='' or u ~ 'headless|python|curl|wget|node|axios|go-http|java/|okhttp|phantom|selenium|playwright|puppeteer' then 'programa'
  when i ~ '^gf;(iphone|ipad);' then split_part(i,';',2)
  when u ~ 'iphone' then 'iphone' when u ~ 'ipad' then 'ipad' when u ~ 'android' then 'android' when u ~ 'windows' then 'windows' when u ~ 'macintosh' then 'mac' when u ~ 'linux|cros' then 'linux' else 'otro' end;
 z := case when i ~ '^gf;[a-z]*;[A-Za-z_/+-]{3,40}$' then split_part(i,';',3) end;
 -- una escritura al día como mucho por jugador, país y dispositivo
 insert into golf.geo as g(player,pais,disp,tz) values(new.id,p,d,z) on conflict (player,pais,disp) do update set last=now(),tz=coalesce(excluded.tz,g.tz) where g.last<now()-interval '1 day' or (g.tz is null and excluded.tz is not null);
 return null;
exception when others then return null; end $function$;  -- pase lo que pase, nunca estropea la jugada

-- ---------- 4. Resumen, campos, partidas y grupos ----------
create function golf.panel() returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin return (
/*q1*/
with ho as materialized (select * from golf.hoyos_v), vu as materialized (select * from golf.vueltas_v),
  ac as materialized (select player,at from ho union all select player,at from vu where campo='xm'),
  pe as materialized (select sid,at,secs,fps_avg from golf.perf where kind='perf'),
  hoy as (select (now() at time zone 'Europe/Madrid')::date h),
  ds as (select g::date d from hoy, generate_series(greatest(date '2026-12-16',h-59),h,interval '1 day') g),
  a1 as (select (at at time zone 'Europe/Madrid')::date d,count(distinct player) n from ac group by 1),
  a2 as (select (at at time zone 'Europe/Madrid')::date d,count(*) n from ho group by 1),
  a3 as (select (at at time zone 'Europe/Madrid')::date d,count(*) n,count(*) filter(where campo='xm') x,count(*) filter(where campo='cn') cn,count(*) filter(where campo='pe') pe,count(*) filter(where campo='cc') cc from vu group by 1),
  a4 as (select (at at time zone 'Europe/Madrid')::date d,count(distinct sid) n,sum(secs) s from pe group by 1),
  a5 as (select (p.created_at at time zone 'Europe/Madrid')::date d,count(*) n,count(*) filter(where exists(select 1 from ac where ac.player=p.id)) j from golf.players p group by 1),
  a6 as (select (created_at at time zone 'Europe/Madrid')::date d,count(*) n from golf.matches group by 1),
  ve as (select v.k,v.a,v.b from (values('h24',now()-interval '24 hours',now()),('h24p',now()-interval '48 hours',now()-interval '24 hours'),('d7',now()-interval '7 days',now()),('d7p',now()-interval '14 days',now()-interval '7 days')) v(k,a,b)),
  en as materialized (select e.match_id,e.player,cardinality(e.sc) c,e.total,e.side,e.joined from golf.entries e)
 select jsonb_build_object('now',now(),
  'tot',jsonb_build_object('nombres',(select count(*) from golf.players),'distintos',(select count(distinct lower(name)) from golf.players),'jugado',(select count(distinct player) from ac),
   'mundial',(select count(*) from golf.players where world and not hidden),'ocultos',(select count(*) from golf.players where hidden),'amigos',(select count(distinct player) from golf.friends),
   'hoyos',(select count(*) from ho)+(select coalesce(sum(cardinality(sc)),0) from golf.xmas where not test),'v18',(select count(*) from vu where es18),'v9',(select count(*) from vu where not es18),'partidas',(select count(*) from golf.matches),'grupos',(select count(*) from golf.groups),'horas',(select round(sum(secs)/3600.0) from pe)),
  'vivo',jsonb_build_object('ses',(select count(distinct sid) from pe where at>now()-interval '4 minutes'),'jug',(select count(*) from golf.players where seen_at>now()-interval '10 minutes'),'quien',(select coalesce(jsonb_agg(name),'[]'::jsonb) from (select name from golf.players where seen_at>now()-interval '10 minutes' order by seen_at desc limit 20) q),'hoyo',(select max(at) from ho),'dato',(select max(at) from pe)),
  'ven',(select jsonb_object_agg(ve.k,jsonb_build_object('jug',(select count(distinct player) from ac where at>ve.a and at<=ve.b),'ses',(select count(distinct sid) from pe where at>ve.a and at<=ve.b),'seg',(select coalesce(sum(secs),0) from pe where at>ve.a and at<=ve.b),
    'hoyos',(select count(*) from ho where at>ve.a and at<=ve.b),'vueltas',(select count(*) from vu where at>ve.a and at<=ve.b),'altas',(select count(*) from golf.players where created_at>ve.a and created_at<=ve.b),'partidas',(select count(*) from golf.matches where created_at>ve.a and created_at<=ve.b))) from ve),
  'dias',(select jsonb_agg(jsonb_build_object('d',ds.d,'jug',coalesce(a1.n,0),'hoyos',coalesce(a2.n,0),'vueltas',coalesce(a3.n,0),'xm',coalesce(a3.x,0),'cn',coalesce(a3.cn,0),'pe',coalesce(a3.pe,0),'cc',coalesce(a3.cc,0),'ses',a4.n,'horas',round(a4.s/3600.0,1),'altas',coalesce(a5.n,0),'altasj',coalesce(a5.j,0),'partidas',coalesce(a6.n,0)) order by ds.d)
    from ds left join a1 using(d) left join a2 using(d) left join a3 using(d) left join a4 using(d) left join a5 using(d) left join a6 using(d)),
  'semana',(select coalesce(jsonb_agg(jsonb_build_array(w,h,n)),'[]'::jsonb) from (select extract(isodow from at at time zone 'Europe/Madrid')::int w,extract(hour from at at time zone 'Europe/Madrid')::int h,count(*) n from ho where at>now()-interval '14 days' group by 1,2) q),
  'campos',(select jsonb_agg(jsonb_build_object('k',c.k,'hoyos',case when c.k='xm' then (select coalesce(sum(cardinality(sc)),0) from golf.xmas where not test) else (select count(*) from ho where hole between c.a and c.b) end,'hoyos7',case when c.k='xm' then (select coalesce(sum(cardinality(sc)),0) from golf.xmas where not test and at>now()-interval '7 days') else (select count(*) from ho where hole between c.a and c.b and at>now()-interval '7 days') end,
     'jug',(select count(distinct player) from (select player from ho where hole between c.a and c.b union all select player from vu where campo=c.k) z),'v18',(select count(*) from vu where campo=c.k and es18),'v9',(select count(*) from vu where campo=c.k and not es18),'vueltas7',(select count(*) from vu where campo=c.k and at>now()-interval '7 days'),
     'dif18',(select round(avg(dif),1) from vu where campo=c.k and es18),'mejor',(select min(dif) from vu where campo=c.k and es18),'ult',(select max(at) from (select at from ho where hole between c.a and c.b union all select at from vu where campo=c.k) z)) order by c.a)
    from (values('cn',1,18),('pe',101,118),('cc',301,318),('xm',900,900)) c(k,a,b)),
  'salidas',(select jsonb_agg(jsonb_build_object('k',k,'n',n) order by n desc) from (select coalesce(tee,'?') k,count(*) n from vu where campo<>'xm' group by 1) q),
  'swing',(select jsonb_agg(jsonb_build_object('k',k,'n',n) order by n desc) from (select coalesce(assist,'?') k,count(*) n from vu where campo<>'xm' group by 1) q),
  'hoyos',(select jsonb_agg(jsonb_build_object('h',q.hole,'par',i.par,'n',q.n,'med',q.med,'seg',q.seg,'uno',q.uno) order by q.hole) from (select hole,count(*) n,round(avg(z.n),2) med,round((percentile_cont(.5) within group(order by d))::numeric) seg,count(*) filter(where z.n=1) uno from (select s.hole,s.n,case when extract(epoch from s.at-lag(s.at) over w)<900 then extract(epoch from s.at-lag(s.at) over w) end d from golf.scores s window w as (partition by s.player,s.rid order by s.at)) z group by hole) q join golf.hole_info i on i.hole=q.hole),
  'ultimas',(select coalesce(jsonb_agg(jsonb_build_object('n',p.name,'t',p.tag,'c',q.curso,'k',q.campo,'tee',q.tee,'sw',q.assist,'tot',q.total,'dif',q.dif,'at',q.at) order by q.at desc),'[]'::jsonb) from (select * from vu order by at desc limit 60) q join golf.players p on p.id=q.player),
  'partidas',(select coalesce(jsonb_agg(jsonb_build_object('at',m.created_at,'por',(select name from golf.players where id=m.by),'grupo',(select name from golf.groups where id=m.group_id),'fmt',m.fmt,'c',m.course,'h',m.hole,'tee',m.tee,'sw',m.swing,'pares',m.pairs,'j',(select coalesce(jsonb_agg(jsonb_build_object('n',p.name,'t',p.tag,'c',en.c,'tot',en.total,'l',en.side) order by en.total nulls last,en.joined),'[]'::jsonb) from en join golf.players p on p.id=en.player where en.match_id=m.id)) order by m.created_at desc),'[]'::jsonb) from (select * from golf.matches order by created_at desc limit 60) m),
  'pares',(select jsonb_build_object('n',count(*),'con2',count(*) filter(where j>=2),'fin',count(*) filter(where f>=2),'solo',count(*) filter(where j=1),'nadie',count(*) filter(where j=0),'duelos',count(*) filter(where g is null)) from (select m.id,m.group_id g,(select count(*) from en where en.match_id=m.id) j,(select count(*) from en where en.match_id=m.id and en.total is not null) f from golf.matches m) q),
  'formatos',(select jsonb_agg(jsonb_build_object('k',fmt,'n',n) order by n desc) from (select coalesce(fmt,'stroke') fmt,count(*) n from golf.matches group by 1) q),
  'grupos',(select coalesce(jsonb_agg(jsonb_build_object('n',g.name,'due',(select name from golf.players where id=g.owner),'at',g.created_at,'par',(select count(*) from golf.matches m where m.group_id=g.id),'ult',(select max(created_at) from golf.matches m where m.group_id=g.id),
     'm',(select coalesce(jsonb_agg(jsonb_build_object('n',p.name,'t',p.tag,'h',(select count(*) from ho where ho.player=p.id),'s',p.seen_at,'en',mm.joined_at,'due',p.id=g.owner,'par',(select count(*) from en join golf.matches m on m.id=en.match_id where en.player=p.id and m.group_id=g.id)) order by p.seen_at desc),'[]'::jsonb) from golf.members mm join golf.players p on p.id=mm.player where mm.group_id=g.id)) order by g.created_at desc),'[]'::jsonb) from golf.groups g))
/*q1*/
 ); end $function$;
create function public.golf_panel(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw); return golf.panel(); end $function$;

-- ---------- 5. Journey ----------
create function golf.panel_ux(p_d integer) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare v_d integer := least(60,greatest(1,coalesce(p_d,7)));
begin return (
/*q2*/
with ho as materialized (select * from golf.hoyos_v), vu as materialized (select * from golf.vueltas_v),
  ac as materialized (select player,at from ho union all select player,at from vu where campo='xm'),
  pj as materialized (select p.id,p.name,p.created_at,(p.created_at at time zone 'Europe/Madrid')::date c,p.created_at>now()-make_interval(days=>v_d) dentro,
    (select count(*) from ho where ho.player=p.id)+(select 18*count(*) from vu where vu.player=p.id and campo='xm') h,(select count(*) from vu where vu.player=p.id) v,(select count(*) from vu where vu.player=p.id and es18) v18,
    (select min(at) from ho where ho.player=p.id) p1,(select count(distinct (at at time zone 'Europe/Madrid')::date) from ac where ac.player=p.id) dias,
    (select g.disp from golf.geo g where g.player=p.id order by g.last desc limit 1) disp,exists(select 1 from golf.entries e where e.player=p.id) par,exists(select 1 from golf.friends f where f.player=p.id) or exists(select 1 from golf.members m where m.player=p.id) soc from golf.players p),
  rs as materialized (select player,rid,count(distinct hole) n,min(hole) pri,max(at) ult,(array_agg(hole order by at desc))[1] uh from ho where not partida and rid is not null group by 1,2),
  r1 as (select * from rs where pri in (1,10,101,110,301,310) and ult<now()-interval '1 hour' and ult>now()-make_interval(days=>v_d)),
  se as materialized (select sid,sum(secs) s,min(at) at from golf.perf where kind='perf' and at>now()-make_interval(days=>v_d) group by 1),
  vi as materialized (select * from golf.visitas where at>now()-make_interval(days=>v_d)),
  rp as (select lower(name) k,count(*) c,count(*) filter(where h=0) cero,min(created_at) a,max(created_at) b,max(name) n from pj group by 1 having count(*)>1)
 select jsonb_build_object('now',now(),'d',v_d,
  'alta',(select jsonb_build_object('n',count(*),'jugo',count(*) filter(where h>0),'tres',count(*) filter(where h>=3),'vuelta',count(*) filter(where v>0),'v18',count(*) filter(where v18>0),'otrodia',count(*) filter(where dias>=2),'social',count(*) filter(where soc or par)) from pj where dentro),
  'altadisp',(select coalesce(jsonb_agg(jsonb_build_object('k',disp,'n',n,'jugo',j,'vuelta',v,'otrodia',o) order by n desc),'[]'::jsonb) from (select coalesce(disp,'?') disp,count(*) n,count(*) filter(where h>0) j,count(*) filter(where v>0) v,count(*) filter(where dias>=2) o from pj where dentro group by 1) q),
  'seghoyo',(select round((percentile_cont(.5) within group(order by extract(epoch from p1-created_at)))::numeric) from pj where dentro and p1>created_at),
  'ret',(select jsonb_agg(jsonb_build_object('d',t.g,'base',b,'n',n) order by t.g) from generate_series(1,14) t(g), lateral (select count(*) b,count(*) filter(where exists(select 1 from ac where ac.player=pj.id and (ac.at at time zone 'Europe/Madrid')::date=pj.c+t.g)) n from pj where h>0 and c+t.g<(now() at time zone 'Europe/Madrid')::date) z where b>0),
  'aguante',(select jsonb_agg(jsonb_build_object('h',t.g,'n',(select count(*) from r1 where n>=t.g)) order by t.g) from generate_series(1,9) t(g)),
  'ultimo',(select coalesce(jsonb_agg(jsonb_build_object('h',uh,'n',n,'tot',tot) order by n desc),'[]'::jsonb) from (select r1.uh,count(*) n,(select count(*) from ho where ho.hole=r1.uh and not partida and at>now()-make_interval(days=>v_d)) tot from r1 where r1.n not in (9,18) group by 1 order by 2 desc limit 12) q),
  'dura',(select jsonb_build_object('n',count(*),'med',round((percentile_cont(.5) within group(order by s))::numeric),'t',jsonb_build_array(count(*) filter(where s<60),count(*) filter(where s>=60 and s<180),count(*) filter(where s>=180 and s<600),count(*) filter(where s>=600 and s<1800),count(*) filter(where s>=1800))) from se),
  'repes',jsonb_build_object('nombres',(select count(*) from rp),'cuentas',(select coalesce(sum(c-1),0) from rp),'l',(select coalesce(jsonb_agg(jsonb_build_object('n',n,'c',c,'cero',cero,'a',a,'b',b) order by c desc,b desc),'[]'::jsonb) from (select * from rp order by c desc,b desc limit 30) q)),
  'nojuega',(select coalesce(jsonb_agg(jsonb_build_object('n',name,'at',created_at,'d',disp) order by created_at desc),'[]'::jsonb) from (select * from pj where h=0 order by created_at desc limit 60) q),
  'vis',case when exists(select 1 from vi) then jsonb_build_object('n',(select count(*) from vi),'desde',(select min(at) from golf.visitas),'personas',(select count(*) from (select distinct vd,(at at time zone 'Europe/Madrid')::date from vi) q),'nuevas',(select count(*) from vi where nuevo),
    'dias',(select jsonb_agg(jsonb_build_object('d',d,'n',n,'p',p,'j',j) order by d) from (select (at at time zone 'Europe/Madrid')::date d,count(*) n,count(distinct vd) p,count(*) filter(where pasos ? 'golpe') j from vi group by 1) q),
    'pasos',(select coalesce(jsonb_object_agg(k,jsonb_build_object('n',n,'med',m)),'{}'::jsonb) from (select k,count(*) n,round((percentile_cont(.5) within group(order by v::numeric))::numeric) m from vi, jsonb_each_text(vi.pasos) e(k,v) group by 1) q),
    'pasosn',(select coalesce(jsonb_object_agg(k,n),'{}'::jsonb) from (select k,count(*) n from vi, jsonb_object_keys(vi.pasos) e(k) where vi.nuevo group by 1) q),
    'carga',(select jsonb_build_object('med',round((percentile_cont(.5) within group(order by carga))::numeric),'p90',round((percentile_cont(.9) within group(order by carga))::numeric),'lentas',count(*) filter(where carga>8000),'n',count(carga)) from vi),
    'src',(select coalesce(jsonb_agg(jsonb_build_object('k',k,'n',n,'j',j,'a',a) order by n desc),'[]'::jsonb) from (select coalesce(src,'directo') k,count(*) n,count(*) filter(where pasos ? 'golpe') j,count(*) filter(where pasos ? 'alta') a from vi group by 1 order by 2 desc limit 12) q),
    'disp',(select coalesce(jsonb_agg(jsonb_build_object('k',k,'n',n,'j',j,'c',c) order by n desc),'[]'::jsonb) from (select coalesce(disp,'?')||case when br in ('Instagram','TikTok','Facebook') then ' en '||br else '' end k,count(*) n,count(*) filter(where pasos ? 'golpe') j,round((percentile_cont(.5) within group(order by carga))::numeric) c from vi group by 1 order by 2 desc limit 12) q),
    'fin',(select coalesce(jsonb_agg(jsonb_build_object('k',k,'n',n) order by n desc),'[]'::jsonb) from (select coalesce(fin,'?') k,count(*) n from vi where not pasos ? 'hoyo' and last<now()-interval '10 minutes' group by 1 order by 2 desc limit 12) q)) end)
/*q2*/
 ); end $function$;
create function public.golf_panel_ux(p_pw text, p_d integer default 7) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw); return golf.panel_ux(p_d); end $function$;

-- ---------- 6. Rendimiento y sistema ----------
create function golf.panel_sis() returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin return (
/*q3*/
with pf as materialized (select p.*,(p.at at time zone 'Europe/Madrid')::date d,case when p.dev='movil' and p.os='macOS' then case when least(split_part(p.scr,'x',1)::int,split_part(split_part(p.scr,'x',2),'@',1)::int)<600 then 'iPhone' else 'iPad' end when p.os='iOS' then case when least(split_part(p.scr,'x',1)::int,split_part(split_part(p.scr,'x',2),'@',1)::int)>=600 then 'iPad' else 'iPhone' end when p.os='Android' then 'Android' when p.dev='pc' then 'Ordenador' else 'Otro' end eq from golf.perf p where p.at>now()-interval '30 days' and p.scr ~ '^[0-9]+x[0-9]+@'),
  er as materialized (select e.*,(coalesce(e.src,'') ~ '^iabjs' or e.msg ~* 'java object is gone|webkit\.messagehandlers|reading ''M_ID''|script error|resizeobserver|extension') ajeno from golf.perf e where e.kind='error' and e.at>now()-interval '30 days'),
  hoy as (select (now() at time zone 'Europe/Madrid')::date h), ds as (select g::date d from hoy, generate_series(greatest(date '2026-12-20',h-29),h,interval '1 day') g)
 select jsonb_build_object('now',now(),
  'v',(select jsonb_object_agg(t.k,(select jsonb_build_object('ses',count(distinct sid),'fps',round((sum(frames)::numeric/nullif(sum(secs),0)),1),'flu',round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1),'mal',count(distinct sid) filter(where fps_avg<24 and secs>=20),'cong',round(sum(freeze_n)*3600.0/nullif(sum(secs),0),1),'horas',round(sum(secs)/3600.0,1),'err',(select count(*) from er where not ajeno and er.at>t.a and er.at<=t.b),'errs',(select count(distinct sid) from er where not ajeno and er.at>t.a and er.at<=t.b)) from pf where kind='perf' and pf.at>t.a and pf.at<=t.b)) from (values('h24',now()-interval '24 hours',now()),('h24p',now()-interval '48 hours',now()-interval '24 hours'),('d7',now()-interval '7 days',now()),('d7p',now()-interval '14 days',now()-interval '7 days')) t(k,a,b)),
  'dias',(select jsonb_agg(jsonb_build_object('d',ds.d,'ses',q.ses,'fps',q.fps,'flu',q.flu,'err',(select count(*) from er where not ajeno and (er.at at time zone 'Europe/Madrid')::date=ds.d)) order by ds.d) from ds left join (select d,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu from pf where kind='perf' group by d) q on q.d=ds.d),
  'equipos',(select coalesce(jsonb_agg(jsonb_build_object('k',eq,'ses',ses,'fps',fps,'flu',flu,'horas',h) order by ses desc),'[]'::jsonb) from (select eq,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu,round(sum(secs)/3600.0,1) h from pf where kind='perf' and at>now()-interval '7 days' group by eq) q),
  'navega',(select coalesce(jsonb_agg(jsonb_build_object('k',eq||' · '||br,'ses',ses,'fps',fps,'flu',flu) order by ses desc),'[]'::jsonb) from (select eq,coalesce(nullif(br,'?'),'dentro de otra app') br,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu from pf where kind='perf' and at>now()-interval '7 days' group by 1,2) q),
  'campos',(select coalesce(jsonb_agg(jsonb_build_object('k',course,'ses',ses,'fps',fps,'flu',flu) order by ses desc),'[]'::jsonb) from (select coalesce(course,'?') course,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu from pf where kind='perf' and at>now()-interval '7 days' group by 1) q),
  'vers',(select coalesce(jsonb_agg(jsonb_build_object('k',ver,'ses',ses,'fps',fps,'err',err) order by u desc),'[]'::jsonb) from (select coalesce(p.ver,'?') ver,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,(select count(*) from er where not ajeno and coalesce(er.ver,'?')=coalesce(p.ver,'?') and er.at>now()-interval '7 days') err,max(at) u from pf p where kind='perf' and at>now()-interval '7 days' group by p.ver order by max(at) desc limit 8) q),
  'errores',(select coalesce(jsonb_agg(jsonb_build_object('msg',msg,'src',src,'n',n,'s',s,'a',a,'b',b,'dv',dv,'aj',aj,'n24',n24) order by aj,b desc),'[]'::jsonb) from (select left(msg,220) msg,left(max(src),120) src,count(*) n,count(distinct sid) s,min(at) a,max(at) b,string_agg(distinct os||' '||br,', ') dv,bool_or(ajeno) aj,count(*) filter(where at>now()-interval '24 hours') n24 from er group by left(msg,220) limit 40) q),
  'lentas',(select coalesce(jsonb_agg(jsonb_build_object('at',at,'k',eq,'br',br,'scr',scr,'c',course,'fps',fps,'seg',s) order by fps),'[]'::jsonb) from (select sid,max(at) at,max(eq) eq,max(br) br,max(scr) scr,max(course) course,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,sum(secs) s from pf where kind='perf' and at>now()-interval '7 days' group by sid having sum(secs)>=60 order by 7 limit 25) q),
  'db',jsonb_build_object('size',pg_database_size(current_database()),'golf',(select coalesce(sum(pg_total_relation_size(c.oid)),0) from pg_class c join pg_namespace n on n.oid=c.relnamespace where n.nspname='golf' and c.relkind='r'),
   'conns',(select numbackends from pg_stat_database where datname=current_database()),'max',current_setting('max_connections')::int,'hit',(select round(100.0*blks_hit/nullif(blks_hit+blks_read,0),2) from pg_stat_database where datname=current_database()),
   'tablas',(select jsonb_agg(jsonb_build_object('t',relname,'b',pg_total_relation_size(relid),'r',n_live_tup) order by pg_total_relation_size(relid) desc) from pg_stat_user_tables where schemaname='golf'),
   'clips',(select jsonb_build_object('n',count(*),'b',coalesce(sum((metadata->>'size')::bigint),0),'n24',count(*) filter(where created_at>now()-interval '24 hours')) from storage.objects where bucket_id='golf-clips'),
   'dias',(select jsonb_agg(jsonb_build_object('d',ds.d,'n',(select count(*) from golf.scores x where (x.at at time zone 'Europe/Madrid')::date=ds.d)+(select count(*) from golf.shots x where (x.at at time zone 'Europe/Madrid')::date=ds.d)+(select count(*) from golf.replays x where (x.at at time zone 'Europe/Madrid')::date=ds.d)+(select count(*) from golf.perf x where (x.at at time zone 'Europe/Madrid')::date=ds.d)) order by ds.d) from ds)),
  'freno',(select coalesce(jsonb_agg(jsonb_build_object('k',kind,'n',n,'w',w) order by n desc),'[]'::jsonb) from (select kind,count(*) n,count(distinct who) w from golf.hits where at>now()-interval '24 hours' group by 1) q),
  'claves',(select count(*) from golf.admin_fail where at>now()-interval '24 hours'))
/*q3*/
 ); end $function$;
create function public.golf_panel_sis(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw); return golf.panel_sis(); end $function$;

-- ---------- 7. Jugadores ----------
-- Como golf_admin_players, pero contando también los hoyos de partida, y con campos, grupos, partidas, zona horaria y si el nombre está repetido.
create function golf.panel_jug() returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin return (
with ho as materialized (select * from golf.hoyos_v), vu as materialized (select * from golf.vueltas_v),
  s as materialized (select player,rid,n,hole,at,extract(epoch from at-lag(at) over w)::float8 d,lag(rid) over w pr from ho window w as (partition by player order by at,hole)),
  t as materialized (select s.*,(d>=3 and d<900) ok,sum(case when d is null or d>=900 then 1 else 0 end) over (partition by player order by at,hole rows unbounded preceding) ses from s),
  a as (select t.player,count(*) hoyos,sum(case when ok then d else least(coalesce(t.n,4),12)*9 end)/3600 horas,count(*) filter(where ok and pr=rid and t.n>0) med,
    percentile_cont(.5) within group(order by case when ok and pr=rid and t.n>0 then d/t.n end) ritmo,
    stddev_samp(case when ok and pr=rid and t.n>0 then d/t.n end)/nullif(avg(case when ok and pr=rid and t.n>0 then d/t.n end),0) var,
    count(distinct ses) sesiones,count(distinct (at at time zone 'Europe/Madrid')::date) dias,avg(t.n-i.par) dif,count(*) filter(where t.n=1) aces,count(*) filter(where t.n<=i.par-2) eagles,
    count(*) filter(where t.hole between 1 and 18) cn,count(*) filter(where t.hole between 101 and 118) pe,count(*) filter(where t.hole between 301 and 318) cc,max(at) ult from t left join golf.hole_info i on i.hole=t.hole group by t.player),
  b as (select player,max(c) hdia,max(hh) horasdia from (select player,count(*) c,count(distinct extract(hour from at)) hh from ho group by player,(at at time zone 'Europe/Madrid')::date) q group by player),
  l as (select player,max(m) larga from (select player,extract(epoch from max(at)-min(at))/3600 m from t group by player,ses) q group by player),
  x as (select player,count(*) n,sum(total)*9/3600.0 h from golf.xmas where not test group by player),
  v as (select player,count(*) n,count(*) filter(where es18 and campo<>'xm') v18 from vu group by player),
  ff as (select player,jsonb_object_agg(h,c) j from (select extract(hour from at at time zone 'Europe/Madrid')::int h,player,count(*) c from ho group by 1,2) f group by player),
  du as (select lower(name) k,count(*) c from golf.players group by 1)
 select jsonb_build_object('now',now(),'players',coalesce((select jsonb_agg(jsonb_build_object('tag',p.tag,'name',p.name,'hcp',p.hcp,'world',p.world,'hidden',p.hidden,'created',p.created_at,'seen',p.seen_at,
    'hoyos',coalesce(a.hoyos,0),'horas',round((coalesce(a.horas,0)+coalesce(x.h,0))::numeric,2),'xmas',coalesce(x.n,0),'med',coalesce(a.med,0),'ritmo',round(a.ritmo::numeric,1),'var',round(a.var::numeric,2),
    'sesiones',coalesce(a.sesiones,0),'dias',coalesce(a.dias,0),'dif',round(a.dif,2),'aces',coalesce(a.aces,0),'eagles',coalesce(a.eagles,0),'hdia',coalesce(b.hdia,0),'horasdia',coalesce(b.horasdia,0),'larga',round(coalesce(l.larga,0)::numeric,1),'franja',coalesce(ff.j,'{}'::jsonb),
    'vueltas',coalesce(v.n,0),'v18',coalesce(v.v18,0),'cn',coalesce(a.cn,0),'pe',coalesce(a.pe,0),'cc',coalesce(a.cc,0),'rep',du.c,'par',(select count(*) from golf.entries e where e.player=p.id),'ami',(select count(*) from golf.friends f where f.player=p.id),
    'grupos',coalesce((select jsonb_agg(g.name order by m.joined_at) from golf.members m join golf.groups g on g.id=m.group_id where m.player=p.id),'[]'::jsonb),
    'geo',coalesce((select jsonb_agg(jsonb_build_object('p',g.pais,'d',g.disp,'at',g.last,'tz',g.tz) order by g.last desc) from golf.geo g where g.player=p.id),'[]'::jsonb)) order by p.seen_at desc nulls last)
   from golf.players p join du on du.k=lower(p.name) left join a on a.player=p.id left join b on b.player=p.id left join l on l.player=p.id left join x on x.player=p.id left join v on v.player=p.id left join ff on ff.player=p.id),'[]'::jsonb))
 ); end $function$;
create function public.golf_panel_jug(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw); return golf.panel_jug(); end $function$;

-- ---------- permisos y limpieza ----------
revoke all on function golf.panel(), golf.panel_ux(integer), golf.panel_sis(), golf.panel_jug(), golf.geo_apunta(), public.golf_visita(jsonb), public.golf_panel(text), public.golf_panel_ux(text,integer), public.golf_panel_sis(text), public.golf_panel_jug(text) from public, anon, authenticated;
grant execute on function public.golf_visita(jsonb), public.golf_panel(text), public.golf_panel_ux(text,integer), public.golf_panel_sis(text), public.golf_panel_jug(text) to anon, authenticated, service_role;
select cron.schedule('golf-visitas-clean','55 4 * * *',$$delete from golf.visitas where at<now()-interval '90 days'$$);
notify pgrst, 'reload schema';
