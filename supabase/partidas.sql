-- Partidas entre colegas (29 dic, con el parche 135). Solo cambia funciones: no toca tablas ni datos.
-- 1. Con hándicap, «acabado» es haber jugado todos los hoyos (antes daba un total desde el primero).
-- 2. Victorias: con hándicap gana quien gana en neto, que es lo que se ve en pantalla. Un match o una Ryder cuentan en cuanto están decididos (3&2), sin esperar a que todos terminen.
-- 3. «Jugadas» solo cuenta partidas con resultado: acabar solo una partida que nadie más jugó ya no suma.
-- 4. En el grupo salen las 20 últimas partidas (antes 10) y, además, las tuyas que estén a medias, para poder seguirlas.

CREATE OR REPLACE FUNCTION golf.mj(m golf.matches, me uuid)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
AS $function$
 select jsonb_build_object('code',m.code,'hole',m.hole,'course',m.course,'fmt',m.fmt,'pairs',m.pairs,'wind',m.wind,'swing',m.swing,'tee',m.tee,'seed',m.seed,'at',m.created_at,'hcp',coalesce(m.hcp,false),'by',(select name from golf.players where id=m.by),'group',(select jsonb_build_object('code',code,'name',name) from golf.groups where id=m.group_id),
 'entries',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hi',p.hcp,'me',coalesce(e.player=me,false),'sc',golf.net_sc(m,e.player,e.sc),'total',case when e.total is null then null when m.hcp then (select sum(x) from unnest(golf.net_sc(m,e.player,e.sc)) x) else e.total end,'assist',e.assist,'side',e.side,'slot',e.slot) order by (e.total is null), case when e.total is null then null when m.hcp then (select sum(x) from unnest(golf.net_sc(m,e.player,e.sc)) x) else e.total end, cardinality(e.sc) desc, e.joined) from golf.entries e join golf.players p on p.id=e.player where e.match_id=m.id),'[]'::jsonb)) $function$;

create or replace function golf.won(p uuid) returns setof uuid language plpgsql stable security definer set search_path to '' as $function$
declare m golf.matches; s smallint; l int; begin select * into m from golf.matches where id=p; l := case when m.hole is not null then 1 when m.course in ('c','l','r','x') then 18 else 9 end;
 if m.fmt='stroke' and not m.pairs then
  return query with t as(select e.player pl,(select sum(x) from unnest(case when m.hcp then golf.net_sc(m,e.player,e.sc) else e.sc end) x) v from golf.entries e where e.match_id=p and e.total is not null)
   select pl from t where v=(select min(v) from t) and (select count(*) from t)>1; return; end if;
 if (select count(distinct side) from golf.entries where match_id=p)<2 then return; end if;
 if m.fmt='stroke' then
  if exists(select 1 from golf.entries where match_id=p and total is null) then return; end if;
  return query with h as(select e.side sd,x.i,min(x.v) v from golf.entries e, unnest(case when m.hcp then golf.net_sc(m,e.player,e.sc) else e.sc end) with ordinality x(v,i) where e.match_id=p group by 1,2), t as(select sd,sum(v) v from h group by 1)
   select e.player from golf.entries e join t on t.sd=e.side where e.match_id=p and t.v=(select min(v) from t); return; end if;
 -- match y Ryder: por cruce, los hoyos que ya han jugado los dos lados enteros; decidido si no quedan hoyos para remontar
 with n as(select (case when m.fmt='ryder' then (case when m.pairs then (e.slot+1)/2 else e.slot end) else 1 end) bd,e.side sd,count(*) c from golf.entries e where e.match_id=p group by 1,2),
  b as(select (case when m.fmt='ryder' then (case when m.pairs then (e.slot+1)/2 else e.slot end) else 1 end) bd,e.side sd,x.i,min(x.v) v,count(*) c from golf.entries e, unnest(case when m.hcp then golf.net_sc(m,e.player,e.sc) else e.sc end) with ordinality x(v,i) where e.match_id=p group by 1,2,3),
  z as(select b.* from b join n using(bd,sd) where b.c=n.c), cr as(select bd from n group by bd having count(*)=2),
  d as(select cr.bd,coalesce(sum(sign(a.v-r.v)),0) d,count(r.i) h from cr left join (z r join z a on a.bd=r.bd and a.i=r.i and r.sd=1 and a.sd=2) on r.bd=cr.bd group by 1),
  q as(select sum(case when abs(d)>l-h and d>0 then 1 when h=l and d=0 then .5 else 0 end) x1,sum(case when abs(d)>l-h and d<0 then 1 when h=l and d=0 then .5 else 0 end) x2,count(*) t from d)
 select (case when x1>t/2.0 then 1 when x2>t/2.0 then 2 end) into s from q;
 if s is not null then return query select player from golf.entries where match_id=p and side=s; end if; end $function$;

-- ¿tiene ya resultado? (dos o más han acabado, o el match está decidido)
create or replace function golf.hecha(p uuid) returns boolean language sql stable security definer set search_path to '' as $function$
 select case when m.fmt='stroke' and not m.pairs then (select count(*) from golf.entries e where e.match_id=p and e.total is not null)>1
  else (select count(distinct side) from golf.entries e where e.match_id=p)>1 and (not exists(select 1 from golf.entries e where e.match_id=p and e.total is null) or exists(select 1 from golf.won(p))) end from golf.matches m where m.id=p $function$;
revoke all on function golf.hecha(uuid) from public;

CREATE OR REPLACE FUNCTION public.golf_group(p_code text, p_group text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); g golf.groups; begin select x.* into g from golf.groups x join golf.members m on m.group_id=x.id and m.player=i where x.code=upper(btrim(p_group)); if g.id is null then raise exception 'No estás en ese grupo.'; end if;
 return jsonb_build_object('code',g.code,'name',g.name,
  'members',(with w as(select q.player,count(*) v from golf.matches m cross join lateral golf.won(m.id) q(player) where m.group_id=g.id group by 1), t as(select e.player,count(*) j from golf.entries e join golf.matches m on m.id=e.match_id where m.group_id=g.id and (e.total is not null or m.fmt<>'stroke' and cardinality(e.sc)>0) and golf.hecha(m.id) group by 1)
   select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hi',p.hcp,'me',p.id=i,'played',coalesce(t.j,0),'wins',coalesce(w.v,0)) order by coalesce(w.v,0) desc, coalesce(t.j,0) desc, m.joined_at) from golf.members m join golf.players p on p.id=m.player left join t on t.player=p.id left join w on w.player=p.id where m.group_id=g.id),
  'matches',coalesce((select jsonb_agg(golf.mj(q::golf.matches,i) order by q.created_at desc) from (select * from golf.matches x where x.group_id=g.id and (x.id in (select y.id from golf.matches y where y.group_id=g.id order by y.created_at desc limit 20) or exists(select 1 from golf.entries e where e.match_id=x.id and e.player=i and e.total is null and cardinality(e.sc)>0))) q),'[]'::jsonb)); end $function$;
