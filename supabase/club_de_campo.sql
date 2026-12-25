-- Club de Campo Villa de Madrid (Recorrido Negro) en tablas, estadísticas, hándicap y Competir.
-- Hoyos 301-318; vueltas j (1-9), k (10-18) y l (18). No modifica datos de jugadores.
-- Valor de campo y slope de blancas (6.412 m) y amarillas (6.053 m): ccvm.es; negras y rojas, estimados.
alter table golf.hole_info drop constraint hole_info_hole_check, add constraint hole_info_hole_check check (hole between 1 and 18 or hole between 101 and 118 or hole between 301 and 318);
alter table golf.hstats drop constraint hstats_hole_check, add constraint hstats_hole_check check (hole between 1 and 18 or hole between 101 and 118 or hole between 301 and 318);
alter table golf.matches drop constraint matches_hole_check, add constraint matches_hole_check check (hole between 1 and 18 or hole between 101 and 118 or hole between 301 and 318);
alter table golf.scores drop constraint scores_hole_check, add constraint scores_hole_check check (hole between 1 and 18 or hole between 101 and 118 or hole between 301 and 318);
alter table golf.matches drop constraint matches_course_check, add constraint matches_course_check check (course in ('a','b','c','p','q','r','j','k','l'));
alter table golf.rounds drop constraint rounds_course_check, add constraint rounds_course_check check (course in ('a','b','c','p','q','r','j','k','l'));
insert into golf.hole_info(hole,par,hcp) values (301,4,7),(302,4,5),(303,3,15),(304,5,3),(305,4,11),(306,4,1),(307,5,13),(308,4,9),(309,3,17),(310,4,8),(311,3,10),(312,4,2),(313,4,6),(314,5,4),(315,4,14),(316,4,16),(317,3,18),(318,4,12) on conflict do nothing;
insert into golf.tees(course,tee,cr,slope,est) values ('k','negras',75.5,146,true),('k','blancas',74.6,144,false),('k','amarillas',72.9,140,false),('k','rojas',68.3,128,true) on conflict do nothing;

CREATE OR REPLACE FUNCTION golf.net_sc(m golf.matches, pl uuid, sc smallint[])
 RETURNS smallint[]
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare ph18 numeric; ph int; lo int; n int; k int; rem int; r int; hc int; st int; h int; out smallint[] := array[]::smallint[]; i int; pc text := case when m.course in ('j','k','l') or m.hole>300 then 'k' when m.course in ('p','q','r') or m.hole>100 then 'p' else 'c' end;
begin
 if not coalesce(m.hcp,false) or sc is null or m.tee is null then return sc; end if;
 select round(coalesce(golf.hcp_index(pl),0) * t.slope / 113.0 + (t.cr - (case when pc='k' then 71 when pc='p' then 70 else 72 end))) into ph18 from golf.tees t where t.course=pc and t.tee=m.tee;
 if ph18 is null then return sc; end if;
 if m.hole is not null then lo := m.hole; n := 1;
 elsif m.course='b' then lo := 10; n := 9;
 elsif m.course='p' then lo := 101; n := 9; elsif m.course='q' then lo := 110; n := 9; elsif m.course='r' then lo := 101; n := 18;
 elsif m.course='j' then lo := 301; n := 9; elsif m.course='k' then lo := 310; n := 9; elsif m.course='l' then lo := 301; n := 18;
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
   and (x.course in ('c','r','l') or not exists(select 1 from golf.rounds c where c.player=p and c.rid=x.rid and c.course in ('c','r','l'))) order by x.at loop
  hs := case r.course when 'a' then array[1,2,3,4,5,6,7,8,9] when 'j' then array[301,302,303,304,305,306,307,308,309] when 'k' then array[310,311,312,313,314,315,316,317,318] when 'l' then array[301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318] when 'b' then array[10,11,12,13,14,15,16,17,18] when 'p' then array[101,102,103,104,105,106,107,108,109] when 'q' then array[110,111,112,113,114,115,116,117,118] when 'r' then array[101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118] else array[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] end;
  n := cardinality(hs); if cardinality(r.sc)<>n then continue; end if;
  select array_agg(hi.par order by hi.hole), array_agg(hi.hcp order by hi.hole), sum(hi.par) into pars, hc, par from golf.hole_info hi where hi.hole = any(hs);
  select t.cr, t.slope into cr, sl from golf.tees t where t.course=(case when r.course in ('j','k','l') then 'k' when r.course in ('p','q','r') then 'p' else 'c' end) and t.tee=r.tee;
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

CREATE OR REPLACE FUNCTION golf.stats(p uuid)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
with sc as (select s.rid,s.hole,s.n,hi.par from golf.scores s join golf.hole_info hi on hi.hole=s.hole where s.player=p),
rr as (select r.rid,r.course,r.total::int tot,r.at,(select sum(hi.par) from golf.hole_info hi where hi.hole = any(case r.course when 'a' then array[1,2,3,4,5,6,7,8,9] when 'j' then array[301,302,303,304,305,306,307,308,309] when 'k' then array[310,311,312,313,314,315,316,317,318] when 'l' then array[301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318] when 'b' then array[10,11,12,13,14,15,16,17,18] when 'p' then array[101,102,103,104,105,106,107,108,109] when 'q' then array[110,111,112,113,114,115,116,117,118] when 'r' then array[101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118] else array[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] end)) par from golf.rounds r where r.player=p and r.total is not null),
hs as (select * from golf.hstats where player=p)
select jsonb_build_object(
 'holes',(select count(*) from sc),
 'rounds',(select count(distinct rid) from rr),
 'r18',(select count(*) from rr where course in ('c','r','l')),
 'avg18',(select round(avg(tot),1) from rr where course in ('c','r','l')),
 'best18',(select min(tot) from rr where course in ('c','r','l')),
 'avg9',(select round(avg(tot),1) from rr where course in ('a','b','p','q','j','k')),
 'best9',(select min(tot) from rr where course in ('a','b','p','q','j','k')),
 'vspar18',(select round(avg(tot-par),1) from rr where course in ('c','r','l')),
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
 'recent',coalesce((select jsonb_agg(jsonb_build_object('c',course,'t',tot,'d',tot-par,'at',at) order by at desc) from (select * from (select distinct on (rid) * from rr order by rid, (course in ('c','r','l')) desc) z order by at desc limit 10) q),'[]'::jsonb)
) $function$;

CREATE OR REPLACE FUNCTION public.golf_hole(p_code text, p_rid uuid, p_hole integer, p_n integer, p_tee text, p_assist text, p_match text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); m golf.matches; e golf.entries; k int; s smallint[]; t int; old int; pos int; rp int; c text; f int; l int; rt int; a text; begin perform golf.okt(p_tee,p_assist);
 if not (p_hole between 1 and 18 or p_hole between 101 and 118 or p_hole between 301 and 318) or p_n not between 1 and 40 then raise exception 'Datos no válidos.'; end if;
 if (select count(*) from golf.scores where player=i and at>now()-interval '1 day')>=400 then raise exception 'Demasiados resultados por hoy.'; end if;
 if p_match is not null then select * into m from golf.matches where code=upper(btrim(p_match)); select * into e from golf.entries where match_id=m.id and player=i for update;
  f := case when m.course='k' then 310 when m.course in ('j','l') then 301 when m.course='b' then 10 when m.course='q' then 110 when m.course in ('p','r') then 101 else 1 end; l := case when m.course in ('c','r','l') then 18 else 9 end;
  if e.rid=p_rid and m.tee=p_tee and e.total is null then
   if m.hole=p_hole then update golf.entries set sc=array[p_n]::smallint[], total=p_n, assist=p_assist, at=now() where match_id=m.id and player=i;
   elsif m.hole is null and cardinality(e.sc)=p_hole-f then update golf.entries set sc=e.sc||p_n::smallint, total=(case when p_hole=f+l-1 then (select sum(x) from unnest(e.sc||p_n::smallint) x) end), assist=(case when 'easy' in (e.assist,p_assist) then 'easy' else p_assist end), at=now() where match_id=m.id and player=i; end if; end if; end if;
 -- las partidas con viento flojo no cuentan para las tablas
 if m.wind=1 then return jsonb_build_object('off',true); end if;
 select min(n) into old from golf.scores where player=i and hole=p_hole and tee=p_tee;
 insert into golf.scores(player,rid,hole,n,tee,assist) values(i,p_rid,p_hole,p_n,p_tee,p_assist) on conflict do nothing;
 foreach c in array (case when p_hole>309 then array['k','l'] when p_hole>300 then array['j','l'] when p_hole>109 then array['q','r'] when p_hole>100 then array['p','r'] when p_hole<10 then array['a','c'] else array['b','c'] end) loop
  f := case when c='k' then 310 when c in ('j','l') then 301 when c='b' then 10 when c='q' then 110 when c in ('p','r') then 101 else 1 end; l := case when c in ('c','r','l') then 18 else 9 end;
  select count(*), array_agg(n order by hole), sum(n), (case when bool_or(assist='easy') then 'easy' when bool_or(assist='mid') then 'mid' else 'real' end) into k,s,t,a from golf.scores where player=i and rid=p_rid and tee=p_tee and hole between f and f+l-1;
  if k=l then insert into golf.rounds(player,rid,course,total,sc,tee,assist) values(i,p_rid,c,t,s,p_tee,a) on conflict do nothing; rt := t;
   if c in ('c','r','l') and p_tee='negras' then select 1+count(*) into rp from (select r.player from golf.rounds r join golf.players p on p.id=r.player and p.world and not p.hidden where r.course=c and r.tee=p_tee and r.player<>i group by r.player having min(r.total)<t) q; end if; end if; end loop;
 pos := null; perform 1 from (select r.player from golf.scores r join golf.players p on p.id=r.player and p.world and not p.hidden where r.hole=p_hole and r.tee=p_tee and r.player<>i group by r.player having min(r.n)<least(p_n,coalesce(old,99))) q;
 return jsonb_build_object('best',(old is null or p_n<old),'pos',pos,'round',rt,'rpos',rp); end $function$;

CREATE OR REPLACE FUNCTION public.golf_match_new(p_code text, p_group text, p_hole integer, p_tee text, p_seed integer DEFAULT NULL::integer, p_rid uuid DEFAULT NULL::uuid, p_assist text DEFAULT 'mid'::text, p_course text DEFAULT 'b'::text, p_fmt text DEFAULT 'stroke'::text, p_pairs boolean DEFAULT false, p_wind integer DEFAULT NULL::integer, p_swing text DEFAULT NULL::text, p_hcp boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); g uuid; m golf.matches; s smallint[]; need int := 1; f int; begin perform golf.okt(p_tee,p_assist); perform golf.hit('match',60);
 if p_group is not null then select x.id into g from golf.groups x join golf.members y on y.group_id=x.id and y.player=i where x.code=upper(btrim(p_group)); if g is null then raise exception 'No estás en ese grupo.'; end if; end if;
 if p_course not in ('a','b','c','p','q','r','j','k','l') or p_fmt not in ('stroke','match','ryder') or not (p_hole between 1 and 18 or p_hole between 101 and 118 or p_hole between 301 and 318) or p_wind not between 1 and 3 or p_swing not in ('easy','mid','real') then raise exception 'Datos no válidos.'; end if;
 if p_hole is null then need := case when p_course in ('c','r','l') then 18 else 9 end; end if; f := case when p_course='k' then 310 when p_course in ('j','l') then 301 when p_course='b' then 10 when p_course='q' then 110 when p_course in ('p','r') then 101 else 1 end;
 if p_rid is not null then if p_fmt<>'stroke' or p_pairs then raise exception 'Datos no válidos.'; end if; select array_agg(n order by hole) into s from golf.scores where player=i and rid=p_rid and tee=p_tee and (case when p_hole is null then hole between f and f+need-1 else hole=p_hole end); if coalesce(cardinality(s),0)<>need then raise exception 'Esa vuelta no está guardada.'; end if; end if;
 insert into golf.matches(code,group_id,seed,hole,tee,by,course,fmt,pairs,wind,swing,hcp) values(golf.short(8),g,coalesce(p_seed,floor(random()*2147483646)::int),p_hole,p_tee,i,p_course,p_fmt,coalesce(p_pairs,false),p_wind,p_swing,coalesce(p_hcp,false)) returning * into m;
 if p_rid is not null then insert into golf.entries(match_id,player,rid,sc,total,assist) values(m.id,i,p_rid,s,(select sum(x) from unnest(s) x),p_assist); end if;
 return golf.mj(m,i); end $function$;

CREATE OR REPLACE FUNCTION public.golf_live(p_code text, p_match text, p_hole integer, p_shots jsonb, p_st jsonb, p_done boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); m uuid; begin select x.id into m from golf.matches x join golf.entries e on e.match_id=x.id and e.player=i where x.code=upper(btrim(p_match)) and (case when x.hole is not null then x.hole=p_hole when x.course='a' then p_hole<10 when x.course='b' then p_hole between 10 and 18 when x.course='p' then p_hole between 101 and 118 when x.course='q' then p_hole between 110 and 118 when x.course='r' then p_hole between 101 and 118 when x.course='j' then p_hole between 301 and 309 when x.course='k' then p_hole between 310 and 318 when x.course='l' then p_hole between 301 and 318 else p_hole<=18 end); if m is null then raise exception 'No estás en esa partida.'; end if;
 if not (p_hole between 1 and 18 or p_hole between 101 and 118 or p_hole between 301 and 318) or jsonb_typeof(p_shots)<>'array' or jsonb_array_length(p_shots)>40 or length(p_shots::text)>60000 or length(coalesce(p_st::text,''))>6000 then raise exception 'Datos no válidos.'; end if;
 insert into golf.shots(match_id,player,hole,shots,st,done) values(m,i,p_hole,p_shots,p_st,coalesce(p_done,false)) on conflict(match_id,player,hole) do update set shots=excluded.shots, st=excluded.st, done=excluded.done, at=now() where not golf.shots.done; return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_board(p_code text, p_group text, p_hole integer, p_tee text, p_days integer DEFAULT NULL::integer, p_course text DEFAULT 'b'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid; g uuid; begin perform golf.hit('board',900); if p_code is not null then select id into i from golf.players where token=golf.tok(p_code); end if;
 if p_group is not null then select id into g from golf.groups where code=upper(btrim(p_group)); if g is null then raise exception 'No hay ningún grupo con ese código.'; end if;
 else p_hole := null; p_tee := 'negras'; if p_course not in ('c','r','l') then p_course := 'c'; end if; end if;
 return (with a as(select c.player,c.n v,c.assist,c.at from golf.scores c where p_hole is not null and c.hole=p_hole and c.tee=p_tee and (p_days is null or c.at>now()-make_interval(days=>p_days)) union all select c.player,c.total,c.assist,c.at from golf.rounds c where p_hole is null and c.course=p_course and c.tee=p_tee and (p_days is null or c.at>now()-make_interval(days=>p_days))),
  b as(select distinct on(a.player) a.*,p.name,p.hcp,p.tag from a join golf.players p on p.id=a.player where (case when g is null then (p.world and not p.hidden) or p.id=i else exists(select 1 from golf.members m where m.group_id=g and m.player=a.player) end) order by a.player,a.v,a.at),
  c as(select b.*,rank() over(order by v) r,row_number() over(order by v,at) o from b)
  select jsonb_build_object('total',(select count(*) from c),'rows',coalesce((select jsonb_agg(jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'assist',assist,'me',coalesce(player=i,false),'at',at) order by o) from c where o<=50),'[]'::jsonb),'me',(select jsonb_build_object('r',r,'name',name,'hi',hcp,'v',v,'assist',assist,'me',true) from c where player=i and o>50))); end $function$;

CREATE OR REPLACE FUNCTION public.golf_board_challenge(p_code text, p_course text DEFAULT 'c'::text, p_week integer DEFAULT NULL::integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid; d0 timestamptz := '2026-12-19 00:00:00+01'; d1 timestamptz := 'infinity'; m timestamp; begin perform golf.hit('board',900);
 if p_code is not null then select id into i from golf.players where token=golf.tok(p_code); end if;
 if p_course not in ('c','r','l') then p_course := 'c'; end if;
 /* semana de calendario, de lunes a domingo en hora de Madrid: 0 es esta, -1 la pasada. Sin semana, histórico */
 if p_week is not null then
  p_week := greatest(least(p_week,0),-520);
  m := date_trunc('week', now() at time zone 'Europe/Madrid') + make_interval(days => 7*p_week);
  d1 := (m + interval '7 days') at time zone 'Europe/Madrid';
  d0 := greatest(d0, m at time zone 'Europe/Madrid');
 end if;
 return (with a as(select c.player,c.total v,c.assist,c.at from golf.rounds c where c.course=p_course and c.tee='negras' and c.assist='real' and c.at>=d0 and c.at<d1),
  b as(select distinct on(a.player) a.*,p.name,p.hcp,p.tag from a join golf.players p on p.id=a.player where (p.world and not p.hidden) or p.id=i order by a.player,a.v,a.at),
  c as(select b.*,rank() over(order by v) r,row_number() over(order by v,at) o from b)
  select jsonb_build_object('week',p_week,'from',m::date,'first',m is not null and (m at time zone 'Europe/Madrid') <= '2026-12-19 00:00:00+01'::timestamptz,'total',(select count(*) from c),'rows',coalesce((select jsonb_agg(jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'assist',assist,'me',coalesce(player=i,false),'at',at) order by o) from c where o<=50),'[]'::jsonb),'me',(select jsonb_build_object('r',r,'name',name,'hi',hcp,'v',v,'assist',assist,'me',true) from c where player=i and o>50))); end $function$;
