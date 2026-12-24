-- Golfinger · estructura de la base de datos (esquema `golf` + funciones públicas `golf_*`)
-- Exportada del proyecto Supabase `drift-rush` el 2026-12-17. Sin datos de usuarios.
-- Para crear un entorno de pruebas propio: proyecto Supabase nuevo → SQL editor → ejecutar este archivo entero → ejecutar seed.sql.
-- Después: seed.sql ya crea la fila `salt` de golf.conf y apuntar el juego a tu URL y clave publicable.

set check_function_bodies = off;
create schema if not exists golf;

-- (va antes que las tablas: golf.players la usa en su valor por defecto)
CREATE OR REPLACE FUNCTION golf.short(n integer)
 RETURNS text
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a text := '23456789ABCDEFGHJKMNPQRSTUVWXYZ'; b bytea := uuid_send(gen_random_uuid())||uuid_send(gen_random_uuid()); o text := ''; i int; begin
 for i in 0..n-1 loop o := o||substr(a, 1+(get_byte(b, (case when i<6 then i else i+10 end)) % 31), 1); end loop; return o; end $function$;

create table golf.conf (
  k text not null,
  v text not null
);

create table golf.groups (
  id uuid not null default gen_random_uuid(),
  code text not null,
  name text not null,
  owner uuid,
  created_at timestamp with time zone not null default now()
);

create table golf.members (
  group_id uuid not null,
  player uuid not null,
  joined_at timestamp with time zone not null default now()
);

create table golf.players (
  id uuid not null default gen_random_uuid(),
  name text not null,
  token bytea not null,
  world boolean not null default true,
  hidden boolean not null default false,
  created_at timestamp with time zone not null default now(),
  seen_at timestamp with time zone not null default now(),
  tag text default golf.short(6),
  hcp numeric
);

create table golf.shots (
  match_id uuid not null,
  player uuid not null,
  hole smallint not null,
  shots jsonb not null,
  st jsonb,
  done boolean not null default false,
  at timestamp with time zone not null default now()
);

create table golf.hits (
  who bytea not null,
  kind text not null,
  at timestamp with time zone not null default now()
);

create table golf.scores (
  id bigint generated always as identity not null,
  player uuid not null,
  rid uuid not null,
  hole smallint not null,
  n smallint not null,
  tee text not null,
  assist text not null,
  at timestamp with time zone not null default now()
);

create table golf.entries (
  match_id uuid not null,
  player uuid not null,
  rid uuid not null,
  sc smallint[] not null default '{}'::smallint[],
  total smallint,
  assist text not null default 'mid'::text,
  at timestamp with time zone not null default now(),
  side smallint,
  slot smallint,
  joined timestamp with time zone not null default now()
);

create table golf.matches (
  id uuid not null default gen_random_uuid(),
  code text not null,
  group_id uuid,
  seed integer not null,
  hole smallint,
  tee text not null,
  by uuid,
  created_at timestamp with time zone not null default now(),
  course text not null default 'b'::text,
  fmt text not null default 'stroke'::text,
  pairs boolean not null default false,
  wind smallint,
  swing text,
  hcp boolean not null default false
);

create table golf.rounds (
  player uuid not null,
  rid uuid not null,
  total smallint not null,
  sc smallint[] not null,
  tee text not null,
  assist text not null,
  at timestamp with time zone not null default now(),
  course text not null default 'b'::text
);

create table golf.tees (
  course text not null,
  tee text not null,
  cr numeric(4,1) not null,
  slope smallint not null,
  est boolean not null default true
);

create table golf.hstats (
  player uuid not null,
  rid uuid not null,
  hole smallint not null,
  putts smallint,
  gir smallint,
  drive smallint,
  chip smallint,
  chipd smallint,
  plong smallint,
  fw smallint
);

create table golf.hole_info (
  hole smallint not null,
  par smallint not null,
  hcp smallint not null
);

create table golf.friends (
  player uuid not null,
  friend uuid not null,
  at timestamp with time zone not null default now()
);

create table golf.freq (
  fr uuid not null,
  too uuid not null,
  at timestamp with time zone not null default now()
);

alter table golf.shots add PRIMARY KEY (match_id, player, hole);
alter table golf.entries add PRIMARY KEY (match_id, player);
alter table golf.conf add PRIMARY KEY (k);
alter table golf.players add PRIMARY KEY (id);
alter table golf.groups add PRIMARY KEY (id);
alter table golf.members add PRIMARY KEY (group_id, player);
alter table golf.matches add PRIMARY KEY (id);
alter table golf.scores add PRIMARY KEY (id);
alter table golf.rounds add PRIMARY KEY (player, rid, course);
alter table golf.tees add PRIMARY KEY (course, tee);
alter table golf.hstats add PRIMARY KEY (player, rid, hole);
alter table golf.hole_info add PRIMARY KEY (hole);
alter table golf.friends add PRIMARY KEY (player, friend);
alter table golf.freq add PRIMARY KEY (fr, too);
alter table golf.players add UNIQUE (token);
alter table golf.groups add UNIQUE (code);
alter table golf.matches add UNIQUE (code);
alter table golf.scores add UNIQUE (player, rid, hole);
alter table golf.entries add FOREIGN KEY (player) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.shots add FOREIGN KEY (match_id) REFERENCES golf.matches(id) ON DELETE CASCADE;
alter table golf.shots add FOREIGN KEY (player) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.matches add FOREIGN KEY (by) REFERENCES golf.players(id) ON DELETE SET NULL;
alter table golf.entries add FOREIGN KEY (match_id) REFERENCES golf.matches(id) ON DELETE CASCADE;
alter table golf.groups add FOREIGN KEY (owner) REFERENCES golf.players(id) ON DELETE SET NULL;
alter table golf.members add FOREIGN KEY (group_id) REFERENCES golf.groups(id) ON DELETE CASCADE;
alter table golf.members add FOREIGN KEY (player) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.matches add FOREIGN KEY (group_id) REFERENCES golf.groups(id) ON DELETE CASCADE;
alter table golf.scores add FOREIGN KEY (player) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.rounds add FOREIGN KEY (player) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.friends add FOREIGN KEY (player) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.friends add FOREIGN KEY (friend) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.freq add FOREIGN KEY (fr) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.freq add FOREIGN KEY (too) REFERENCES golf.players(id) ON DELETE CASCADE;
alter table golf.players add CHECK (((char_length(name) >= 2) AND (char_length(name) <= 16)));
alter table golf.groups add CHECK (((char_length(name) >= 2) AND (char_length(name) <= 24)));
alter table golf.scores add CHECK (((n >= 1) AND (n <= 40)));
alter table golf.matches add CHECK ((fmt = ANY (ARRAY['stroke'::text, 'match'::text, 'ryder'::text])));
alter table golf.matches add CHECK (((wind >= 1) AND (wind <= 3)));
alter table golf.matches add CHECK ((swing = ANY (ARRAY['easy'::text, 'mid'::text, 'real'::text])));
alter table golf.scores add CHECK ((((hole >= 1) AND (hole <= 18)) OR ((hole >= 101) AND (hole <= 118))));
alter table golf.hstats add CHECK ((((hole >= 1) AND (hole <= 18)) OR ((hole >= 101) AND (hole <= 118))));
alter table golf.hole_info add CHECK ((((hole >= 1) AND (hole <= 18)) OR ((hole >= 101) AND (hole <= 118))));
alter table golf.matches add CHECK ((((hole >= 1) AND (hole <= 18)) OR ((hole >= 101) AND (hole <= 118))));
alter table golf.matches add CHECK ((course = ANY (ARRAY['a'::text, 'b'::text, 'c'::text, 'p'::text, 'q'::text, 'r'::text])));
alter table golf.rounds add CHECK ((course = ANY (ARRAY['a'::text, 'b'::text, 'c'::text, 'p'::text, 'q'::text, 'r'::text])));

CREATE INDEX groups_owner_idx ON golf.groups USING btree (owner);
CREATE INDEX members_player_idx ON golf.members USING btree (player);
CREATE INDEX shots_player_idx ON golf.shots USING btree (player);
CREATE INDEX hits_who_kind_at_idx ON golf.hits USING btree (who, kind, at);
CREATE INDEX scores_hole_tee_n_at_idx ON golf.scores USING btree (hole, tee, n, at);
CREATE INDEX scores_player_at_idx ON golf.scores USING btree (player, at DESC);
CREATE INDEX entries_player_at_idx ON golf.entries USING btree (player, at DESC);
CREATE UNIQUE INDEX entries_slot ON golf.entries USING btree (match_id, side, slot) WHERE (side IS NOT NULL);
CREATE INDEX matches_group_id_created_at_idx ON golf.matches USING btree (group_id, created_at DESC);
CREATE INDEX matches_by_idx ON golf.matches USING btree (by);
CREATE INDEX rounds_tee_total_at_idx ON golf.rounds USING btree (tee, total, at);

alter table golf.conf enable row level security;
alter table golf.groups enable row level security;
alter table golf.members enable row level security;
alter table golf.players enable row level security;
alter table golf.shots enable row level security;
alter table golf.hits enable row level security;
alter table golf.scores enable row level security;
alter table golf.entries enable row level security;
alter table golf.matches enable row level security;
alter table golf.rounds enable row level security;
alter table golf.tees enable row level security;
alter table golf.hstats enable row level security;
alter table golf.hole_info enable row level security;
alter table golf.friends enable row level security;
alter table golf.freq enable row level security;
-- (sin políticas a propósito: solo se accede con las funciones SECURITY DEFINER)

CREATE OR REPLACE FUNCTION public.golf_edit(p_code text, p_name text, p_world boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); s text := golf.clean(p_name,2,16); begin update golf.players set name=s, world=coalesce(p_world,true) where id=i; return jsonb_build_object('name',s,'world',coalesce(p_world,true)); end $function$;

CREATE OR REPLACE FUNCTION public.golf_forget(p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); begin delete from golf.players where id=i; delete from golf.groups g where not exists(select 1 from golf.members m where m.group_id=g.id); delete from golf.matches m where m.group_id is null and not exists(select 1 from golf.entries e where e.match_id=m.id) and m.created_at<now()-interval '1 hour'; return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_group(p_code text, p_group text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); g golf.groups; begin select x.* into g from golf.groups x join golf.members m on m.group_id=x.id and m.player=i where x.code=upper(btrim(p_group)); if g.id is null then raise exception 'No estás en ese grupo.'; end if;
 return jsonb_build_object('code',g.code,'name',g.name,
  'members',(with w as(select q.player,count(*) v from golf.matches m cross join lateral golf.won(m.id) q(player) where m.group_id=g.id group by 1), t as(select e.player,count(*) j from golf.entries e join golf.matches m on m.id=e.match_id where m.group_id=g.id and e.total is not null group by 1)
   select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hi',p.hcp,'me',p.id=i,'played',coalesce(t.j,0),'wins',coalesce(w.v,0)) order by coalesce(w.v,0) desc, coalesce(t.j,0) desc, m.joined_at) from golf.members m join golf.players p on p.id=m.player left join t on t.player=p.id left join w on w.player=p.id where m.group_id=g.id),
  'matches',coalesce((select jsonb_agg(golf.mj(q::golf.matches,i) order by q.created_at desc) from (select * from golf.matches where group_id=g.id order by created_at desc limit 10) q),'[]'::jsonb)); end $function$;

CREATE OR REPLACE FUNCTION golf.who(p_code text)
 RETURNS uuid
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid; begin update golf.players set seen_at=now() where token=golf.tok(p_code) returning id into i; if i is null then raise exception 'Ese código no es de ningún jugador.' using errcode='P0002'; end if; return i; end $function$;

CREATE OR REPLACE FUNCTION golf.clean(p text, lo integer, hi integer)
 RETURNS text
 LANGUAGE plpgsql
 IMMUTABLE
 SET search_path TO ''
AS $function$
declare s text := btrim(regexp_replace(regexp_replace(coalesce(p,''),'[^0-9A-Za-zÀ-ÖØ-öø-ÿŸñÑ ._''-]','','g'),'\s+',' ','g')); begin
 if char_length(s)<lo or char_length(s)>hi then raise exception 'El nombre tiene que tener entre % y % letras.', lo, hi; end if; return s; end $function$;

CREATE OR REPLACE FUNCTION golf.okt(p_tee text, p_assist text)
 RETURNS void
 LANGUAGE plpgsql
 IMMUTABLE
 SET search_path TO ''
AS $function$ begin
 if p_tee not in ('rojas','amarillas','blancas','negras') or p_assist not in ('easy','mid','real') then raise exception 'Datos no válidos.'; end if; end $function$;

CREATE OR REPLACE FUNCTION golf.mj(m golf.matches, me uuid)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
AS $function$
 select jsonb_build_object('code',m.code,'hole',m.hole,'course',m.course,'fmt',m.fmt,'pairs',m.pairs,'wind',m.wind,'swing',m.swing,'tee',m.tee,'seed',m.seed,'at',m.created_at,'hcp',coalesce(m.hcp,false),'by',(select name from golf.players where id=m.by),'group',(select jsonb_build_object('code',code,'name',name) from golf.groups where id=m.group_id),
 'entries',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hi',p.hcp,'me',coalesce(e.player=me,false),'sc',golf.net_sc(m,e.player,e.sc),'total',case when m.hcp then (select sum(x) from unnest(golf.net_sc(m,e.player,e.sc)) x) else e.total end,'assist',e.assist,'side',e.side,'slot',e.slot) order by (e.total is null), case when m.hcp then (select sum(x) from unnest(golf.net_sc(m,e.player,e.sc)) x) else e.total end, cardinality(e.sc) desc, e.joined) from golf.entries e join golf.players p on p.id=e.player where e.match_id=m.id),'[]'::jsonb)) $function$;

CREATE OR REPLACE FUNCTION golf.tok(p_code text)
 RETURNS bytea
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$ select sha256(convert_to(upper(regexp_replace(coalesce(p_code,''),'[^0-9A-Za-z]','','g')),'UTF8')) $function$;

CREATE OR REPLACE FUNCTION golf.hit(p_kind text, p_max integer)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare w bytea; h json; begin
 h := nullif(current_setting('request.headers', true),'')::json;
 w := sha256(convert_to((select v from golf.conf where k='salt')||coalesce(split_part(h->>'x-forwarded-for',',',1),'-'),'UTF8'));
 delete from golf.hits where at < now()-interval '1 day';
 if (select count(*) from golf.hits where who=w and kind=p_kind and at>now()-interval '1 hour') >= p_max then raise exception 'Demasiados intentos. Prueba dentro de un rato.'; end if;
 insert into golf.hits(who,kind) values(w,p_kind); end $function$;

CREATE OR REPLACE FUNCTION public.golf_group_join(p_code text, p_group text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); g golf.groups; begin perform golf.hit('gjoin',40); select * into g from golf.groups where code=upper(btrim(p_group)); if g.id is null then raise exception 'No hay ningún grupo con ese código.'; end if;
 if (select count(*) from golf.members where group_id=g.id)>=50 then raise exception 'El grupo está completo.'; end if;
 insert into golf.members values(g.id,i) on conflict do nothing; return jsonb_build_object('code',g.code,'name',g.name); end $function$;

CREATE OR REPLACE FUNCTION public.golf_group_leave(p_code text, p_group text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); g uuid; begin select id into g from golf.groups where code=upper(btrim(p_group)); delete from golf.members where group_id=g and player=i; delete from golf.groups where id=g and not exists(select 1 from golf.members where group_id=g); return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_group_new(p_code text, p_name text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); g golf.groups; begin perform golf.hit('group',20);
 if (select count(*) from golf.members where player=i)>=20 then raise exception 'Ya estás en 20 grupos.'; end if;
 insert into golf.groups(code,name,owner) values(golf.short(6),golf.clean(p_name,2,24),i) returning * into g; insert into golf.members values(g.id,i); return jsonb_build_object('code',g.code,'name',g.name); end $function$;

CREATE OR REPLACE FUNCTION public.golf_home(p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid; begin perform golf.hit('home',600); i := golf.who(p_code);
 return (select jsonb_build_object('name',p.name,'world',p.world,
  'groups',coalesce((select jsonb_agg(jsonb_build_object('code',g.code,'name',g.name,'n',(select count(*) from golf.members x where x.group_id=g.id)) order by m.joined_at) from golf.members m join golf.groups g on g.id=m.group_id where m.player=i),'[]'::jsonb),
  'duels',coalesce((select jsonb_agg(golf.mj(q::golf.matches,i) order by q.created_at desc) from (select m.* from golf.matches m where m.group_id is null and exists(select 1 from golf.entries e where e.match_id=m.id and e.player=i) order by m.created_at desc limit 12) q),'[]'::jsonb)) from golf.players p where p.id=i); end $function$;

CREATE OR REPLACE FUNCTION public.golf_join(p_name text, p_world boolean DEFAULT true)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare c text; i uuid; s text := golf.clean(p_name,2,16); u text := replace(gen_random_uuid()::text,'-',''); w text := replace(gen_random_uuid()::text,'-',''); begin
 perform golf.hit('join',12); c := upper(substr(u,1,12)||substr(w,1,4));
 insert into golf.players(name,token,world) values(s,golf.tok(c),coalesce(p_world,true)) returning id into i;
 return jsonb_build_object('code',substr(c,1,4)||'-'||substr(c,5,4)||'-'||substr(c,9,4)||'-'||substr(c,13,4),'name',s); end $function$;

CREATE OR REPLACE FUNCTION public.golf_match(p_match text, p_code text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare m golf.matches; i uuid; begin perform golf.hit('peek',600); if p_code is not null then select id into i from golf.players where token=golf.tok(p_code); end if; select * into m from golf.matches where code=upper(btrim(p_match)); if m.id is null then raise exception 'Esa partida ya no existe.'; end if; return golf.mj(m,i); end $function$;

CREATE OR REPLACE FUNCTION public.golf_peek(p_group text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare r jsonb; begin perform golf.hit('peek',600); select jsonb_build_object('code',g.code,'name',g.name,'n',(select count(*) from golf.members x where x.group_id=g.id),'by',(select name from golf.players where id=g.owner)) into r from golf.groups g where g.code=upper(btrim(p_group)); if r is null then raise exception 'No hay ningún grupo con ese código.'; end if; return r; end $function$;

CREATE OR REPLACE FUNCTION golf.won(p uuid)
 RETURNS SETOF uuid
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare m golf.matches; s smallint; begin select * into m from golf.matches where id=p;
 if m.fmt='stroke' and not m.pairs then
  return query select e.player from golf.entries e where e.match_id=p and e.total=(select min(total) from golf.entries where match_id=p) and (select count(*) from golf.entries where match_id=p and total is not null)>1; return; end if;
 if exists(select 1 from golf.entries where match_id=p and total is null) or (select count(distinct side) from golf.entries where match_id=p)<2 then return; end if;
 if m.fmt='stroke' then
  return query with h as(select e.side sd,x.i,min(x.v) v from golf.entries e, unnest(e.sc) with ordinality x(v,i) where e.match_id=p group by 1,2), t as(select sd,sum(v) v from h group by 1)
   select e.player from golf.entries e join t on t.sd=e.side where e.match_id=p and t.v=(select min(v) from t); return; end if;
 with b as(select (case when m.fmt='ryder' then (case when m.pairs then (e.slot+1)/2 else e.slot end) else 1 end) bd,e.side sd,x.i,min(x.v) v from golf.entries e, unnest(e.sc) with ordinality x(v,i) where e.match_id=p group by 1,2,3),
  d as(select r.bd,sum(sign(z.v-r.v)) d from b r join b z on z.bd=r.bd and z.i=r.i and r.sd=1 and z.sd=2 group by 1)
 select (case when sum(sign(d))>0 then 1 when sum(sign(d))<0 then 2 end) into s from d;
 if s is not null then return query select player from golf.entries where match_id=p and side=s; end if; end $function$;

CREATE OR REPLACE FUNCTION public.golf_watch(p_code text, p_match text, p_hole integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); m golf.matches; me golf.entries; begin select * into m from golf.matches where code=upper(btrim(p_match)); select * into me from golf.entries where match_id=m.id and player=i; if me.rid is null then return '[]'::jsonb; end if;
 return coalesce((select jsonb_agg(jsonb_build_object('name',q.name,'shots',q.shots,'done',q.done,'side',q.side) order by q.o, q.joined) from (select p.name,s.shots,s.done,e.side,e.joined,(case when m.fmt='ryder' and (case when m.pairs then (e.slot+1)/2 else e.slot end)<>(case when m.pairs then (me.slot+1)/2 else me.slot end) then 1 else 0 end) o from golf.shots s join golf.players p on p.id=s.player join golf.entries e on e.match_id=m.id and e.player=s.player where s.match_id=m.id and s.hole=p_hole and s.player<>i order by o, e.joined limit 8) q),'[]'::jsonb); end $function$;

CREATE OR REPLACE FUNCTION public.golf_stats(p_code text)
 RETURNS jsonb
 LANGUAGE sql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
select golf.stats(golf.who(p_code)) $function$;

CREATE OR REPLACE FUNCTION golf.stats(p uuid)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
with sc as (select s.rid,s.hole,s.n,hi.par from golf.scores s join golf.hole_info hi on hi.hole=s.hole where s.player=p),
rr as (select r.rid,r.course,r.total::int tot,r.at,(select sum(hi.par) from golf.hole_info hi where hi.hole = any(case r.course when 'a' then array[1,2,3,4,5,6,7,8,9] when 'b' then array[10,11,12,13,14,15,16,17,18] when 'p' then array[101,102,103,104,105,106,107,108,109] when 'q' then array[110,111,112,113,114,115,116,117,118] when 'r' then array[101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118] else array[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] end)) par from golf.rounds r where r.player=p and r.total is not null),
hs as (select * from golf.hstats where player=p)
select jsonb_build_object(
 'holes',(select count(*) from sc),
 'rounds',(select count(distinct rid) from rr),
 'r18',(select count(*) from rr where course in ('c','r')),
 'avg18',(select round(avg(tot),1) from rr where course in ('c','r')),
 'best18',(select min(tot) from rr where course in ('c','r')),
 'avg9',(select round(avg(tot),1) from rr where course in ('a','b','p','q')),
 'best9',(select min(tot) from rr where course in ('a','b','p','q')),
 'vspar18',(select round(avg(tot-par),1) from rr where course in ('c','r')),
 'vspar_hole',(select round(avg(n-par),2) from sc),
 'gir',(select round(100.0*sum(gir)/nullif(count(gir),0)) from hs),
 'fw',(select round(100.0*sum(fw)/nullif(count(fw),0)) from hs),
 'putts18',(select round(18.0*avg(putts),1) from hs where putts is not null),
 'putts_hole',(select round(avg(putts),2) from hs where putts is not null),
 'stat_holes',(select count(*) from hs),
 'drive_max',(select max(drive) from hs),
 'drive_avg',(select round(avg(drive)) from hs where drive>0),
 'chip_ins',(select coalesce(sum(chip),0) from hs),
 'chip_max',(select max(chipd) from hs where chip=1),
 'putt_max',(select max(plong) from hs),
 'aces',(select count(*) from sc where n=1),
 'albatros',(select count(*) from sc where n<=par-3 and n>1),
 'eagles',(select count(*) from sc where n=par-2 and n>1),
 'birdies',(select count(*) from sc where n=par-1),
 'pares',(select count(*) from sc where n=par),
 'bogeys',(select count(*) from sc where n=par+1),
 'mas_bogeys',(select count(*) from sc where n>=par+2),
 'par3',(select round(avg(n-par),2) from sc where par=3),
 'par4',(select round(avg(n-par),2) from sc where par=4),
 'par5',(select round(avg(n-par),2) from sc where par=5),
 'recent',coalesce((select jsonb_agg(jsonb_build_object('c',course,'t',tot,'d',tot-par,'at',at) order by at desc) from (select * from (select distinct on (rid) * from rr order by rid, (course in ('c','r')) desc) z order by at desc limit 10) q),'[]'::jsonb)
) $function$;

CREATE OR REPLACE FUNCTION public.golf_friends(p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); begin
 return jsonb_build_object('tag',(select tag from golf.players where id=me),'hcp',(select hcp from golf.players where id=me),
  'requests',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hcp',p.hcp) order by q.at desc) from golf.freq q join golf.players p on p.id=q.fr where q.too=me),'[]'::jsonb),
  'friends',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hcp',p.hcp,
   'rounds',(select count(distinct rid) from golf.rounds r where r.player=p.id),'best18',(select min(total) from golf.rounds r where r.player=p.id and course='c'),
   'last',(select max(at) from golf.scores s where s.player=p.id)) order by p.name) from golf.friends f join golf.players p on p.id=f.friend where f.player=me),'[]'::jsonb));
end $function$;

CREATE OR REPLACE FUNCTION public.golf_match_join(p_code text, p_match text, p_rid uuid, p_assist text, p_side integer DEFAULT NULL::integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); m golf.matches; e golf.entries; z golf.shots; cap int; sl int; free boolean; begin select * into m from golf.matches where code=upper(btrim(p_match)) for update; if m.id is null then raise exception 'Esa partida ya no existe.'; end if; perform golf.okt(m.tee,p_assist);
 select * into e from golf.entries where match_id=m.id and player=i;
 if m.fmt='stroke' and not m.pairs then
  if e.rid is null then insert into golf.entries(match_id,player,rid,assist) values(m.id,i,p_rid,coalesce(m.swing,p_assist)); end if;
 elsif e.rid is null or (p_side is not null and p_side<>e.side) then
  if p_side is null then raise exception 'Elige primero tu equipo.'; end if;
  if p_side not between 1 and (case when m.fmt='stroke' then 12 else 2 end) then raise exception 'Datos no válidos.'; end if;
  free := e.rid is null or (cardinality(e.sc)=0 and not exists(select 1 from golf.shots s where s.match_id=m.id and s.player=i));
  if not free then raise exception 'Ya has empezado con tu equipo.'; end if;
  cap := case when m.fmt='ryder' then 12 when m.pairs then 2 else 1 end;
  select min(q) into sl from generate_series(1,cap) q where not exists(select 1 from golf.entries x where x.match_id=m.id and x.side=p_side and x.slot=q and x.player<>i);
  if sl is null then raise exception 'Ese equipo está completo.'; end if;
  if e.rid is null then insert into golf.entries(match_id,player,rid,assist,side,slot) values(m.id,i,p_rid,coalesce(m.swing,p_assist),p_side,sl);
  else update golf.entries set side=p_side, slot=sl where match_id=m.id and player=i; end if; end if;
 if m.group_id is not null then insert into golf.members values(m.group_id,i) on conflict do nothing; end if;
 select * into e from golf.entries where match_id=m.id and player=i;
 select * into z from golf.shots s where s.match_id=m.id and s.player=i and not s.done order by hole desc limit 1;
 return golf.mj(m,i)||jsonb_build_object('rid',e.rid,'sc',e.sc,'total',e.total,'st',z.st,'sth',z.hole,'shots',z.shots); end $function$;

CREATE OR REPLACE FUNCTION public.golf_match_leave(p_code text, p_match text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); begin delete from golf.entries e using golf.matches m where m.id=e.match_id and m.code=upper(btrim(p_match)) and e.player=i and cardinality(e.sc)=0 and not exists(select 1 from golf.shots s where s.match_id=m.id and s.player=i); if not found then raise exception 'Ya has empezado esa partida.'; end if; return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_hcp(p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); begin
return jsonb_build_object('index', golf.hcp_index(me), 'rounds', coalesce((select jsonb_agg(jsonb_build_object('rid', d.rid, 'at', d.at, 'total', d.total, 'diff', d.diff) order by d.at desc) from (select * from golf.hcp_rounds(me) order by at desc limit 20) d), '[]'::jsonb));
end $function$;

CREATE OR REPLACE FUNCTION golf.hcp_rounds(p uuid)
 RETURNS TABLE(rid uuid, at timestamp with time zone, total integer, diff numeric)
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
 select (x->>'rid')::uuid,(x->>'at')::timestamptz,(x->>'total')::int,(x->>'diff')::numeric from jsonb_array_elements(golf.hcp_hist(p)->'rounds') x $function$;

CREATE OR REPLACE FUNCTION golf.hcp_index(p uuid)
 RETURNS numeric
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$ select hcp from golf.players where id=p $function$;

CREATE OR REPLACE FUNCTION public.golf_friend_del(p_code text, p_tag text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); a uuid; begin select id into a from golf.players where tag=upper(btrim(p_tag));
 delete from golf.friends where (player=me and friend=a) or (player=a and friend=me); return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_hstat(p_code text, p_rid uuid, p_hole integer, p_putts integer, p_gir integer, p_drive integer, p_chip integer, p_chipd integer, p_plong integer, p_fw integer DEFAULT NULL::integer)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); begin
insert into golf.hstats(player,rid,hole,putts,gir,drive,chip,chipd,plong,fw) values (me,p_rid,p_hole,least(p_putts,20),p_gir,least(p_drive,400),p_chip,least(p_chipd,300),least(p_plong,200),p_fw)
on conflict (player,rid,hole) do update set putts=excluded.putts,gir=excluded.gir,drive=excluded.drive,chip=excluded.chip,chipd=excluded.chipd,plong=excluded.plong,fw=excluded.fw;
end $function$;

CREATE OR REPLACE FUNCTION golf.can_see(me uuid, other uuid)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
select me=other or exists(select 1 from golf.friends where player=me and friend=other) or exists(select 1 from golf.friends where player=other and friend=me)
 or exists(select 1 from golf.members a join golf.members b on a.group_id=b.group_id where a.player=me and b.player=other) $function$;

CREATE OR REPLACE FUNCTION golf.idx_of(d numeric[])
 RETURNS numeric
 LANGUAGE plpgsql
 IMMUTABLE
AS $function$
declare n int; k int; a numeric; l numeric[]; begin
 l := d[greatest(1,cardinality(d)-19):cardinality(d)]; n := coalesce(cardinality(l),0);
 if n<3 then return null; end if;
 k := case when n<=5 then 1 when n<=8 then 2 when n<=11 then 3 when n<=14 then 4 when n<=16 then 5 when n<=18 then 6 when n=19 then 7 else 8 end;
 a := case n when 3 then -2 when 4 then -1 when 6 then -1 else 0 end;
 return round(least(54,(select avg(x) from (select x from unnest(l) x order by x limit k) q)+a),1);
end $function$;

CREATE OR REPLACE FUNCTION public.golf_profile(p_code text, p_tag text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); o uuid; pl golf.players; h jsonb; begin
 if p_tag is null then o := me; else select id into o from golf.players where tag=upper(btrim(p_tag)); end if;
 if o is null or not golf.can_see(me,o) then raise exception 'No puedes ver ese perfil.'; end if;
 select * into pl from golf.players where id=o; h := golf.hcp_hist(o);
 return jsonb_build_object('name',pl.name,'tag',pl.tag,'me',o=me,'friend',exists(select 1 from golf.friends where player=me and friend=o),'since',pl.created_at,
  'hcp',h->'index','hh',h,'stats',golf.stats(o));
end $function$;

CREATE OR REPLACE FUNCTION golf.hcp_refresh(p uuid)
 RETURNS void
 LANGUAGE sql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$ update golf.players set hcp=(golf.hcp_hist(p)->>'index')::numeric where id=p $function$;

CREATE OR REPLACE FUNCTION golf.rounds_hcp_trg()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$ begin perform golf.hcp_refresh(coalesce(new.player,old.player)); return null; end $function$;

CREATE OR REPLACE FUNCTION golf.hcp_hist(p uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare r record; hs int[]; pars int[]; hc int[]; cr numeric; sl int; par int; n int; ib numeric; ia numeric; ch int; adj int; d numeric; cap int; st int; rk int; i int;
 diffs numeric[] := '{}'; out jsonb := '[]'; pend jsonb := null; w int; sw text; ad numeric; e jsonb; best numeric[]; k int; m int;
begin
 for r in select x.* from golf.rounds x where x.player=p and x.total is not null and cardinality(x.sc)>=9
   and (x.course in ('c','r') or not exists(select 1 from golf.rounds c where c.player=p and c.rid=x.rid and c.course in ('c','r'))) order by x.at loop
  hs := case r.course when 'a' then array[1,2,3,4,5,6,7,8,9] when 'b' then array[10,11,12,13,14,15,16,17,18] when 'p' then array[101,102,103,104,105,106,107,108,109] when 'q' then array[110,111,112,113,114,115,116,117,118] when 'r' then array[101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118] else array[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] end;
  n := cardinality(hs); if cardinality(r.sc)<>n then continue; end if;
  select array_agg(hi.par order by hi.hole), array_agg(hi.hcp order by hi.hole), sum(hi.par) into pars, hc, par from golf.hole_info hi where hi.hole = any(hs);
  select t.cr, t.slope into cr, sl from golf.tees t where t.course=(case when r.course in ('p','q','r') then 'p' else 'c' end) and t.tee=r.tee;
  if cr is null then continue; end if;
  if n=9 then cr := cr/2; end if;
  ib := golf.idx_of(diffs);
  ch := case when ib is null then null else round((case when n=9 then ib/2 else ib end)*sl/113.0 + cr - par) end;
  adj := 0;
  for i in 1..n loop
   if ch is null then cap := pars[i]+5;
   else select count(*)+1 into rk from unnest(hc) z where z<hc[i]; st := greatest(0,floor(ch::numeric/n)::int + (case when rk <= ch - n*floor(ch::numeric/n)::int then 1 else 0 end)); cap := pars[i]+2+st; end if;
   adj := adj + least(r.sc[i], cap);
  end loop;
  select m2.wind, m2.swing into w, sw from golf.entries e2 join golf.matches m2 on m2.id=e2.match_id where e2.rid=r.rid and e2.player=p limit 1;
  ad := (0.5*(coalesce(w,1)-1) + case when sw='real' then .5 when sw='mid' then .25 else 0 end) * (case when n=9 then .5 else 1 end);
  d := round((adj - cr)*113.0/sl - ad, 1);
  e := jsonb_build_object('rid',r.rid,'at',r.at,'c',r.course,'tee',r.tee,'total',r.total,'adj',adj,'diff',d,'cr',cr,'slope',sl);
  if n=9 then
   if pend is null then pend := e; continue; end if;
   d := round((pend->>'diff')::numeric + d,1);
   e := jsonb_build_object('rid',r.rid,'at',r.at,'c',(pend->>'c')||'+'||r.course,'tee',r.tee,'total',(pend->>'total')::int+r.total,'adj',(pend->>'adj')::int+adj,'diff',d,'parts',jsonb_build_array(pend,e));
   pend := null;
  end if;
  diffs := diffs||d; ia := golf.idx_of(diffs);
  out := out || jsonb_build_array(e || jsonb_build_object('before',ib,'after',ia,'n',cardinality(diffs)));
 end loop;
 -- cuáles cuentan en el hándicap de ahora
 m := cardinality(diffs);
 if m>=3 then
  k := case when least(m,20)<=5 then 1 when least(m,20)<=8 then 2 when least(m,20)<=11 then 3 when least(m,20)<=14 then 4 when least(m,20)<=16 then 5 when least(m,20)<=18 then 6 when least(m,20)=19 then 7 else 8 end;
  select array_agg(o) into best from (select o from (select o, (out->(o-1)->>'diff')::numeric dd from generate_series(greatest(1,m-19),m) o) z order by dd, o desc limit k) q;
 end if;
 select coalesce(jsonb_agg(x.v || jsonb_build_object('uses',coalesce(x.o=any(best),false),'window',x.o>m-20) order by x.o),'[]') into out from jsonb_array_elements(out) with ordinality x(v,o);
 return jsonb_build_object('rounds',out,'pending',pend,'index',golf.idx_of(diffs),'k',k,'m',least(m,20));
end $function$;

CREATE OR REPLACE FUNCTION public.golf_friend_ask(p_code text, p_tag text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); a golf.players; begin perform golf.hit('friend',60);
 select * into a from golf.players where tag=upper(btrim(p_tag));
 if a.id is null then raise exception 'Ese enlace de amistad ya no vale.'; end if;
 if a.id=me then return jsonb_build_object('name',a.name,'state','self'); end if;
 if exists(select 1 from golf.friends where player=me and friend=a.id) then return jsonb_build_object('name',a.name,'state','friends','hcp',a.hcp); end if;
 if not exists(select 1 from golf.freq where fr=me and too=a.id) then insert into golf.freq(fr,too) values(a.id,me) on conflict do nothing;
 else insert into golf.friends values(me,a.id),(a.id,me) on conflict do nothing; delete from golf.freq where (fr=me and too=a.id) or (fr=a.id and too=me); return jsonb_build_object('name',a.name,'state','friends','hcp',a.hcp); end if;
 return jsonb_build_object('name',a.name,'state','pending','hcp',a.hcp,'tag',a.tag);
end $function$;

CREATE OR REPLACE FUNCTION public.golf_friend_answer(p_code text, p_tag text, p_ok boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); a uuid; begin
 select id into a from golf.players where tag=upper(btrim(p_tag));
 if a is null or not exists(select 1 from golf.freq where fr=a and too=me) then raise exception 'Esa solicitud ya no está.'; end if;
 delete from golf.freq where (fr=a and too=me) or (fr=me and too=a);
 if p_ok then insert into golf.friends values(me,a),(a,me) on conflict do nothing; end if;
 return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_me(p_code text)
 RETURNS jsonb
 LANGUAGE sql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
 select jsonb_build_object('name',p.name,'tag',p.tag,'hcp',p.hcp,'req',(select count(*) from golf.freq where too=p.id)) from golf.players p where p.id=golf.who(p_code) $function$;

CREATE OR REPLACE FUNCTION public.golf_hole(p_code text, p_rid uuid, p_hole integer, p_n integer, p_tee text, p_assist text, p_match text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); m golf.matches; e golf.entries; k int; s smallint[]; t int; old int; pos int; rp int; c text; f int; l int; rt int; a text; begin perform golf.okt(p_tee,p_assist);
 if not (p_hole between 1 and 18 or p_hole between 101 and 118) or p_n not between 1 and 40 then raise exception 'Datos no válidos.'; end if;
 if (select count(*) from golf.scores where player=i and at>now()-interval '1 day')>=400 then raise exception 'Demasiados resultados por hoy.'; end if;
 if p_match is not null then select * into m from golf.matches where code=upper(btrim(p_match)); select * into e from golf.entries where match_id=m.id and player=i for update;
  f := case when m.course='b' then 10 when m.course='q' then 110 when m.course in ('p','r') then 101 else 1 end; l := case when m.course in ('c','r') then 18 else 9 end;
  if e.rid=p_rid and m.tee=p_tee and e.total is null then
   if m.hole=p_hole then update golf.entries set sc=array[p_n]::smallint[], total=p_n, assist=p_assist, at=now() where match_id=m.id and player=i;
   elsif m.hole is null and cardinality(e.sc)=p_hole-f then update golf.entries set sc=e.sc||p_n::smallint, total=(case when p_hole=f+l-1 then (select sum(x) from unnest(e.sc||p_n::smallint) x) end), assist=(case when 'easy' in (e.assist,p_assist) then 'easy' else p_assist end), at=now() where match_id=m.id and player=i; end if; end if; end if;
 -- las partidas con viento flojo no cuentan para las tablas
 if m.wind=1 then return jsonb_build_object('off',true); end if;
 select min(n) into old from golf.scores where player=i and hole=p_hole and tee=p_tee;
 insert into golf.scores(player,rid,hole,n,tee,assist) values(i,p_rid,p_hole,p_n,p_tee,p_assist) on conflict do nothing;
 foreach c in array (case when p_hole>109 then array['q','r'] when p_hole>100 then array['p','r'] when p_hole<10 then array['a','c'] else array['b','c'] end) loop
  f := case when c='b' then 10 when c='q' then 110 when c in ('p','r') then 101 else 1 end; l := case when c in ('c','r') then 18 else 9 end;
  select count(*), array_agg(n order by hole), sum(n), (case when bool_or(assist='easy') then 'easy' when bool_or(assist='mid') then 'mid' else 'real' end) into k,s,t,a from golf.scores where player=i and rid=p_rid and tee=p_tee and hole between f and f+l-1;
  if k=l then insert into golf.rounds(player,rid,course,total,sc,tee,assist) values(i,p_rid,c,t,s,p_tee,a) on conflict do nothing; rt := t;
   if c in ('c','r') and p_tee='negras' then select 1+count(*) into rp from (select r.player from golf.rounds r join golf.players p on p.id=r.player and p.world and not p.hidden where r.course=c and r.tee=p_tee and r.player<>i group by r.player having min(r.total)<t) q; end if; end if; end loop;
 pos := null; perform 1 from (select r.player from golf.scores r join golf.players p on p.id=r.player and p.world and not p.hidden where r.hole=p_hole and r.tee=p_tee and r.player<>i group by r.player having min(r.n)<least(p_n,coalesce(old,99))) q;
 return jsonb_build_object('best',(old is null or p_n<old),'pos',pos,'round',rt,'rpos',rp); end $function$;

CREATE OR REPLACE FUNCTION public.golf_live(p_code text, p_match text, p_hole integer, p_shots jsonb, p_st jsonb, p_done boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); m uuid; begin select x.id into m from golf.matches x join golf.entries e on e.match_id=x.id and e.player=i where x.code=upper(btrim(p_match)) and (case when x.hole is not null then x.hole=p_hole when x.course='a' then p_hole<10 when x.course='b' then p_hole between 10 and 18 when x.course='p' then p_hole between 101 and 118 when x.course='q' then p_hole>109 when x.course='r' then p_hole>100 else p_hole<=18 end); if m is null then raise exception 'No estás en esa partida.'; end if;
 if not (p_hole between 1 and 18 or p_hole between 101 and 118) or jsonb_typeof(p_shots)<>'array' or jsonb_array_length(p_shots)>40 or length(p_shots::text)>60000 or length(coalesce(p_st::text,''))>6000 then raise exception 'Datos no válidos.'; end if;
 insert into golf.shots(match_id,player,hole,shots,st,done) values(m,i,p_hole,p_shots,p_st,coalesce(p_done,false)) on conflict(match_id,player,hole) do update set shots=excluded.shots, st=excluded.st, done=excluded.done, at=now() where not golf.shots.done; return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_match_new(p_code text, p_group text, p_hole integer, p_tee text, p_seed integer DEFAULT NULL::integer, p_rid uuid DEFAULT NULL::uuid, p_assist text DEFAULT 'mid'::text, p_course text DEFAULT 'b'::text, p_fmt text DEFAULT 'stroke'::text, p_pairs boolean DEFAULT false, p_wind integer DEFAULT NULL::integer, p_swing text DEFAULT NULL::text, p_hcp boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); g uuid; m golf.matches; s smallint[]; need int := 1; f int; begin perform golf.okt(p_tee,p_assist); perform golf.hit('match',60);
 if p_group is not null then select x.id into g from golf.groups x join golf.members y on y.group_id=x.id and y.player=i where x.code=upper(btrim(p_group)); if g is null then raise exception 'No estás en ese grupo.'; end if; end if;
 if p_course not in ('a','b','c','p','q','r') or p_fmt not in ('stroke','match','ryder') or not (p_hole between 1 and 18 or p_hole between 101 and 118) or p_wind not between 1 and 3 or p_swing not in ('easy','mid','real') then raise exception 'Datos no válidos.'; end if;
 if p_hole is null then need := case when p_course in ('c','r') then 18 else 9 end; end if; f := case when p_course='b' then 10 when p_course='q' then 110 when p_course in ('p','r') then 101 else 1 end;
 if p_rid is not null then if p_fmt<>'stroke' or p_pairs then raise exception 'Datos no válidos.'; end if; select array_agg(n order by hole) into s from golf.scores where player=i and rid=p_rid and tee=p_tee and (case when p_hole is null then hole between f and f+need-1 else hole=p_hole end); if coalesce(cardinality(s),0)<>need then raise exception 'Esa vuelta no está guardada.'; end if; end if;
 insert into golf.matches(code,group_id,seed,hole,tee,by,course,fmt,pairs,wind,swing,hcp) values(golf.short(8),g,coalesce(p_seed,floor(random()*2147483646)::int),p_hole,p_tee,i,p_course,p_fmt,coalesce(p_pairs,false),p_wind,p_swing,coalesce(p_hcp,false)) returning * into m;
 if p_rid is not null then insert into golf.entries(match_id,player,rid,sc,total,assist) values(m.id,i,p_rid,s,(select sum(x) from unnest(s) x),p_assist); end if;
 return golf.mj(m,i); end $function$;

CREATE OR REPLACE FUNCTION golf.net_sc(m golf.matches, pl uuid, sc smallint[])
 RETURNS smallint[]
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare ph18 numeric; ph int; lo int; n int; k int; rem int; r int; hc int; st int; h int; out smallint[] := array[]::smallint[]; i int; pc text := case when m.course in ('p','q','r') or m.hole>100 then 'p' else 'c' end;
begin
 if not coalesce(m.hcp,false) or sc is null or m.tee is null then return sc; end if;
 select round(coalesce(golf.hcp_index(pl),0) * t.slope / 113.0 + (t.cr - (case when pc='p' then 70 else 72 end))) into ph18 from golf.tees t where t.course=pc and t.tee=m.tee;
 if ph18 is null then return sc; end if;
 if m.hole is not null then lo := m.hole; n := 1;
 elsif m.course='b' then lo := 10; n := 9;
 elsif m.course='p' then lo := 101; n := 9; elsif m.course='q' then lo := 110; n := 9; elsif m.course='r' then lo := 101; n := 18;
 elsif m.course='a' then lo := 1; n := 9;
 else lo := 1; n := 18; end if;
 for i in 1..cardinality(sc) loop
  h := lo + i - 1;
  select hcp into hc from golf.hole_info where hole=h;
  if n=1 then
   k := floor(ph18/18.0)::int; st := k + (case when hc <= ph18 - 18*k then 1 else 0 end);
  else
   ph := case when n=18 then ph18::int else round(ph18/2.0)::int end;
   k := floor(ph::numeric/n)::int; rem := ph - n*k;
   select count(*)+1 into r from golf.hole_info x where x.hole between lo and lo+n-1 and x.hcp < hc;
   st := k + (case when r <= rem then 1 else 0 end);
  end if;
  out := out || (sc[i] - st)::smallint;
 end loop;
 return out;
end $function$;

CREATE OR REPLACE FUNCTION public.golf_board(p_code text, p_group text, p_hole integer, p_tee text, p_days integer DEFAULT NULL::integer, p_course text DEFAULT 'b'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid; g uuid; begin perform golf.hit('board',900); if p_code is not null then select id into i from golf.players where token=golf.tok(p_code); end if;
 if p_group is not null then select id into g from golf.groups where code=upper(btrim(p_group)); if g is null then raise exception 'No hay ningún grupo con ese código.'; end if;
 else p_hole := null; p_tee := 'negras'; if p_course not in ('c','r') then p_course := 'c'; end if; end if;
 return (with a as(select c.player,c.n v,c.assist,c.at from golf.scores c where p_hole is not null and c.hole=p_hole and c.tee=p_tee and (p_days is null or c.at>now()-make_interval(days=>p_days)) union all select c.player,c.total,c.assist,c.at from golf.rounds c where p_hole is null and c.course=p_course and c.tee=p_tee and (p_days is null or c.at>now()-make_interval(days=>p_days))),
  b as(select distinct on(a.player) a.*,p.name,p.hcp,p.tag from a join golf.players p on p.id=a.player where (case when g is null then (p.world and not p.hidden) or p.id=i else exists(select 1 from golf.members m where m.group_id=g and m.player=a.player) end) order by a.player,a.v,a.at),
  c as(select b.*,rank() over(order by v) r,row_number() over(order by v,at) o from b)
  select jsonb_build_object('total',(select count(*) from c),'rows',coalesce((select jsonb_agg(jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'assist',assist,'me',coalesce(player=i,false),'at',at) order by o) from c where o<=50),'[]'::jsonb),'me',(select jsonb_build_object('r',r,'name',name,'hi',hcp,'v',v,'assist',assist,'me',true) from c where player=i and o>50))); end $function$;

CREATE TRIGGER rounds_hcp AFTER INSERT OR DELETE ON golf.rounds FOR EACH ROW EXECUTE FUNCTION golf.rounds_hcp_trg();

-- permisos: el juego llama a las funciones públicas golf_* con la clave publicable (rol anon)
do $$ declare f record; begin for f in select p.oid::regprocedure as sig from pg_proc p where p.pronamespace='public'::regnamespace and p.proname like 'golf\_%' loop execute format('grant execute on function %s to anon, authenticated', f.sig); end loop; end $$;

-- tabla mundial de The Challenge: 18 hoyos, negras, swing Real, rondas desde el 19-dic-2026 (solo lectura)
-- (definición aplicada como migración golf_board_challenge_semanas: p_week null = histórico, 0 = esta semana, -1 = la pasada; lunes a domingo, hora de Madrid)

-- jugadores ahora mismo, para el mini green de la home (solo lectura; migración golf_online)
create or replace function public.golf_online() returns jsonb language sql stable security definer set search_path to '' as $$
 select jsonb_build_object(
  'now',(select count(distinct sid) from golf.perf where at > now() - interval '4 minutes'),
  'today',(select count(distinct sid) from golf.perf where at > now() - interval '24 hours')) $$;
grant execute on function public.golf_online() to anon, authenticated, service_role;
