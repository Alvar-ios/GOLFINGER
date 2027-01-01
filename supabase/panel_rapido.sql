-- Panel (aplicado el 1 ene 2027, migración golf_panel_rapido, con el OK de Álvaro): 1) las consultas de Journey y Sistema tardaban más de 3 s, el máximo de la base de datos, y se cortaban; dan lo mismo de una pasada.
-- 2) las vueltas del Reto de Reyes (golf.banff) cuentan, como ya contaban las del Navideño. Solo cambia una vista y cuatro funciones de lectura: no toca tablas ni datos. Para volver atrás: las de panel_v2.sql.
create or replace view golf.vueltas_v as
 select q.player,q.rid,case when q.curso in ('p','q','r') then 'pe' when q.curso in ('j','k','l') then 'cc' else 'cn' end campo,q.curso,q.curso in ('c','r','l') es18,q.total,
  q.total-(select sum(i.par) from golf.hole_info i where i.hole between (case q.curso when 'b' then 10 when 'p' then 101 when 'q' then 110 when 'r' then 101 when 'j' then 301 when 'k' then 310 when 'l' then 301 else 1 end) and (case q.curso when 'a' then 9 when 'b' then 18 when 'c' then 18 when 'p' then 109 when 'q' then 118 when 'r' then 118 when 'j' then 309 else 318 end)) dif,q.tee,q.assist,q.at
  from (select distinct on (r.player,r.rid) r.player,r.rid,coalesce(r.course,'b') curso,r.total,r.tee,r.assist,r.at from golf.rounds r where r.total is not null order by r.player,r.rid,(r.course in ('c','r','l')) desc nulls last,r.at desc) q
 union all
 select x.player,x.rid,'xm','xm',true,x.total,x.total-72,'amarillas','mid',x.at from golf.xmas x where not x.test and x.total is not null
 union all
 select b.player,b.rid,'bf','bf',true,b.total,b.total-71,'blancas','mid',b.at from golf.banff b where not b.test;

create or replace function golf.panel() returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin return (
/*q1*/
with ho as materialized (select * from golf.hoyos_v), vu as materialized (select * from golf.vueltas_v),
  ac as materialized (select player,at from ho union all select player,at from vu where campo in ('xm','bf')),
  pe as materialized (select sid,at,secs,fps_avg from golf.perf where kind='perf'),
  hoy as (select (now() at time zone 'Europe/Madrid')::date h),
  ds as (select g::date d from hoy, generate_series(greatest(date '2026-12-16',h-59),h,interval '1 day') g),
  a1 as (select (at at time zone 'Europe/Madrid')::date d,count(distinct player) n from ac group by 1),
  a2 as (select (at at time zone 'Europe/Madrid')::date d,count(*) n from ho group by 1),
  a3 as (select (at at time zone 'Europe/Madrid')::date d,count(*) n,count(*) filter(where campo='xm') x,count(*) filter(where campo='bf') bf,count(*) filter(where campo='cn') cn,count(*) filter(where campo='pe') pe,count(*) filter(where campo='cc') cc from vu group by 1),
  a4 as (select (at at time zone 'Europe/Madrid')::date d,count(distinct sid) n,sum(secs) s from pe group by 1),
  a5 as (select (p.created_at at time zone 'Europe/Madrid')::date d,count(*) n,count(*) filter(where exists(select 1 from ac where ac.player=p.id)) j from golf.players p group by 1),
  a6 as (select (created_at at time zone 'Europe/Madrid')::date d,count(*) n from golf.matches group by 1),
  ve as (select v.k,v.a,v.b from (values('h24',now()-interval '24 hours',now()),('h24p',now()-interval '48 hours',now()-interval '24 hours'),('d7',now()-interval '7 days',now()),('d7p',now()-interval '14 days',now()-interval '7 days')) v(k,a,b)),
  en as materialized (select e.match_id,e.player,cardinality(e.sc) c,e.total,e.side,e.joined from golf.entries e)
 select jsonb_build_object('now',now(),
  'tot',jsonb_build_object('nombres',(select count(*) from golf.players),'distintos',(select count(distinct lower(name)) from golf.players),'jugado',(select count(distinct player) from ac),
   'mundial',(select count(*) from golf.players where world and not hidden),'ocultos',(select count(*) from golf.players where hidden),'amigos',(select count(distinct player) from golf.friends),
   'hoyos',(select count(*) from ho)+(select coalesce(sum(cardinality(sc)),0) from golf.xmas where not test)+(select 18*count(*) from golf.banff where not test),'v18',(select count(*) from vu where es18),'v9',(select count(*) from vu where not es18),'partidas',(select count(*) from golf.matches),'grupos',(select count(*) from golf.groups),'horas',(select round(sum(secs)/3600.0) from pe)),
  'vivo',jsonb_build_object('ses',(select count(distinct sid) from pe where at>now()-interval '4 minutes'),'jug',(select count(*) from golf.players where seen_at>now()-interval '10 minutes'),'quien',(select coalesce(jsonb_agg(name),'[]'::jsonb) from (select name from golf.players where seen_at>now()-interval '10 minutes' order by seen_at desc limit 20) q),'hoyo',(select max(at) from ho),'dato',(select max(at) from pe)),
  'ven',(select jsonb_object_agg(ve.k,jsonb_build_object('jug',(select count(distinct player) from ac where at>ve.a and at<=ve.b),'ses',(select count(distinct sid) from pe where at>ve.a and at<=ve.b),'seg',(select coalesce(sum(secs),0) from pe where at>ve.a and at<=ve.b),
    'hoyos',(select count(*) from ho where at>ve.a and at<=ve.b),'vueltas',(select count(*) from vu where at>ve.a and at<=ve.b),'altas',(select count(*) from golf.players where created_at>ve.a and created_at<=ve.b),'partidas',(select count(*) from golf.matches where created_at>ve.a and created_at<=ve.b))) from ve),
  'dias',(select jsonb_agg(jsonb_build_object('d',ds.d,'jug',coalesce(a1.n,0),'hoyos',coalesce(a2.n,0),'vueltas',coalesce(a3.n,0),'xm',coalesce(a3.x,0),'bf',coalesce(a3.bf,0),'cn',coalesce(a3.cn,0),'pe',coalesce(a3.pe,0),'cc',coalesce(a3.cc,0),'ses',a4.n,'horas',round(a4.s/3600.0,1),'altas',coalesce(a5.n,0),'altasj',coalesce(a5.j,0),'partidas',coalesce(a6.n,0)) order by ds.d)
    from ds left join a1 using(d) left join a2 using(d) left join a3 using(d) left join a4 using(d) left join a5 using(d) left join a6 using(d)),
  'semana',(select coalesce(jsonb_agg(jsonb_build_array(w,h,n)),'[]'::jsonb) from (select extract(isodow from at at time zone 'Europe/Madrid')::int w,extract(hour from at at time zone 'Europe/Madrid')::int h,count(*) n from ho where at>now()-interval '14 days' group by 1,2) q),
  'campos',(select jsonb_agg(jsonb_build_object('k',c.k,'hoyos',case when c.k='xm' then (select coalesce(sum(cardinality(sc)),0) from golf.xmas where not test) when c.k='bf' then (select 18*count(*) from golf.banff where not test) else (select count(*) from ho where hole between c.a and c.b) end,'hoyos7',case when c.k='xm' then (select coalesce(sum(cardinality(sc)),0) from golf.xmas where not test and at>now()-interval '7 days') when c.k='bf' then (select 18*count(*) from golf.banff where not test and at>now()-interval '7 days') else (select count(*) from ho where hole between c.a and c.b and at>now()-interval '7 days') end,
     'jug',(select count(distinct player) from (select player from ho where hole between c.a and c.b union all select player from vu where campo=c.k) z),'v18',(select count(*) from vu where campo=c.k and es18),'v9',(select count(*) from vu where campo=c.k and not es18),'vueltas7',(select count(*) from vu where campo=c.k and at>now()-interval '7 days'),
     'dif18',(select round(avg(dif),1) from vu where campo=c.k and es18),'mejor',(select min(dif) from vu where campo=c.k and es18),'ult',(select max(at) from (select at from ho where hole between c.a and c.b union all select at from vu where campo=c.k) z)) order by c.a)
    from (values('cn',1,18),('pe',101,118),('cc',301,318),('xm',900,900),('bf',950,950)) c(k,a,b)),
  'salidas',(select jsonb_agg(jsonb_build_object('k',k,'n',n) order by n desc) from (select coalesce(tee,'?') k,count(*) n from vu where campo not in ('xm','bf') group by 1) q),
  'swing',(select jsonb_agg(jsonb_build_object('k',k,'n',n) order by n desc) from (select coalesce(assist,'?') k,count(*) n from vu where campo not in ('xm','bf') group by 1) q),
  'hoyos',(select jsonb_agg(jsonb_build_object('h',q.hole,'par',i.par,'n',q.n,'med',q.med,'seg',q.seg,'uno',q.uno) order by q.hole) from (select hole,count(*) n,round(avg(z.n),2) med,round((percentile_cont(.5) within group(order by d))::numeric) seg,count(*) filter(where z.n=1) uno from (select s.hole,s.n,case when extract(epoch from s.at-lag(s.at) over w)<900 then extract(epoch from s.at-lag(s.at) over w) end d from golf.scores s window w as (partition by s.player,s.rid order by s.at)) z group by hole) q join golf.hole_info i on i.hole=q.hole),
  'ultimas',(select coalesce(jsonb_agg(jsonb_build_object('n',p.name,'t',p.tag,'c',q.curso,'k',q.campo,'tee',q.tee,'sw',q.assist,'tot',q.total,'dif',q.dif,'at',q.at) order by q.at desc),'[]'::jsonb) from (select * from vu order by at desc limit 60) q join golf.players p on p.id=q.player),
  'partidas',(select coalesce(jsonb_agg(jsonb_build_object('at',m.created_at,'por',(select name from golf.players where id=m.by),'grupo',(select name from golf.groups where id=m.group_id),'fmt',m.fmt,'c',m.course,'h',m.hole,'tee',m.tee,'sw',m.swing,'pares',m.pairs,'j',(select coalesce(jsonb_agg(jsonb_build_object('n',p.name,'t',p.tag,'c',en.c,'tot',en.total,'l',en.side) order by en.total nulls last,en.joined),'[]'::jsonb) from en join golf.players p on p.id=en.player where en.match_id=m.id)) order by m.created_at desc),'[]'::jsonb) from (select * from golf.matches order by created_at desc limit 60) m),
  'pares',(select jsonb_build_object('n',count(*),'con2',count(*) filter(where j>=2),'fin',count(*) filter(where f>=2),'solo',count(*) filter(where j=1),'nadie',count(*) filter(where j=0),'duelos',count(*) filter(where g is null)) from (select m.id,m.group_id g,(select count(*) from en where en.match_id=m.id) j,(select count(*) from en where en.match_id=m.id and en.total is not null) f from golf.matches m) q),
  'formatos',(select jsonb_agg(jsonb_build_object('k',fmt,'n',n) order by n desc) from (select coalesce(fmt,'stroke') fmt,count(*) n from golf.matches group by 1) q),
  'grupos',(select coalesce(jsonb_agg(jsonb_build_object('n',g.name,'due',(select name from golf.players where id=g.owner),'at',g.created_at,'par',(select count(*) from golf.matches m where m.group_id=g.id),'ult',(select max(created_at) from golf.matches m where m.group_id=g.id),
     'm',(select coalesce(jsonb_agg(jsonb_build_object('n',p.name,'t',p.tag,'h',(select count(*) from ho where ho.player=p.id),'s',p.seen_at,'en',mm.joined_at,'due',p.id=g.owner,'par',(select count(*) from en join golf.matches m on m.id=en.match_id where en.player=p.id and m.group_id=g.id)) order by p.seen_at desc),'[]'::jsonb) from golf.members mm join golf.players p on p.id=mm.player where mm.group_id=g.id)) order by g.created_at desc),'[]'::jsonb) from golf.groups g))
/*q1*/
 ); end $function$;

create or replace function golf.panel_ux(p_d integer) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare v_d integer := least(60,greatest(1,coalesce(p_d,7)));
begin return (
/*q2*/
with ho as materialized (select * from golf.hoyos_v), vu as materialized (select * from golf.vueltas_v),
  ac as materialized (select player,at from ho union all select player,at from vu where campo in ('xm','bf')),
  dj as materialized (select distinct player,(at at time zone 'Europe/Madrid')::date d from ac),
  hp as materialized (select player,count(*) n,min(at) p1 from ho group by 1),
  vp as materialized (select player,count(*) v,count(*) filter(where es18) v18,count(*) filter(where campo in ('xm','bf')) x from vu group by 1),
  dp as materialized (select player,count(*) n from dj group by 1),
  gp as materialized (select distinct on (player) player,disp from golf.geo order by player,last desc),
  hm as materialized (select hole,count(*) n from ho where not partida and at>now()-make_interval(days=>v_d) group by 1),
  pj as materialized (select p.id,p.name,p.created_at,(p.created_at at time zone 'Europe/Madrid')::date c,p.created_at>now()-make_interval(days=>v_d) dentro,
    coalesce(hp.n,0)+18*coalesce(vp.x,0) h,coalesce(vp.v,0) v,coalesce(vp.v18,0) v18,hp.p1,coalesce(dp.n,0) dias,gp.disp,
    exists(select 1 from golf.entries e where e.player=p.id) par,exists(select 1 from golf.friends f where f.player=p.id) or exists(select 1 from golf.members m where m.player=p.id) soc
    from golf.players p left join hp on hp.player=p.id left join vp on vp.player=p.id left join dp on dp.player=p.id left join gp on gp.player=p.id),
  rs as materialized (select player,rid,count(distinct hole) n,min(hole) pri,max(at) ult,(array_agg(hole order by at desc))[1] uh from ho where not partida and rid is not null group by 1,2),
  r1 as (select * from rs where pri in (1,10,101,110,301,310) and ult<now()-interval '1 hour' and ult>now()-make_interval(days=>v_d)),
  se as materialized (select sid,sum(secs) s,min(at) at from golf.perf where kind='perf' and at>now()-make_interval(days=>v_d) group by 1),
  vi as materialized (select * from golf.visitas where at>now()-make_interval(days=>v_d)),
  rp as (select lower(name) k,count(*) c,count(*) filter(where h=0) cero,min(created_at) a,max(created_at) b,max(name) n from pj group by 1 having count(*)>1)
 select jsonb_build_object('now',now(),'d',v_d,
  'alta',(select jsonb_build_object('n',count(*),'jugo',count(*) filter(where h>0),'tres',count(*) filter(where h>=3),'vuelta',count(*) filter(where v>0),'v18',count(*) filter(where v18>0),'otrodia',count(*) filter(where dias>=2),'social',count(*) filter(where soc or par)) from pj where dentro),
  'altadisp',(select coalesce(jsonb_agg(jsonb_build_object('k',disp,'n',n,'jugo',j,'vuelta',v,'otrodia',o) order by n desc),'[]'::jsonb) from (select coalesce(disp,'?') disp,count(*) n,count(*) filter(where h>0) j,count(*) filter(where v>0) v,count(*) filter(where dias>=2) o from pj where dentro group by 1) q),
  'seghoyo',(select round((percentile_cont(.5) within group(order by extract(epoch from p1-created_at)))::numeric) from pj where dentro and p1>created_at),
  'ret',(select jsonb_agg(jsonb_build_object('d',g,'base',b,'n',n) order by g) from (select t.g,count(*) b,count(dj.player) n from generate_series(1,14) t(g) join pj on pj.h>0 and pj.c+t.g<(now() at time zone 'Europe/Madrid')::date left join dj on dj.player=pj.id and dj.d=pj.c+t.g group by 1) z),
  'aguante',(select jsonb_agg(jsonb_build_object('h',t.g,'n',(select count(*) from r1 where n>=t.g)) order by t.g) from generate_series(1,9) t(g)),
  'ultimo',(select coalesce(jsonb_agg(jsonb_build_object('h',uh,'n',n,'tot',tot) order by n desc),'[]'::jsonb) from (select r1.uh,count(*) n,coalesce((select n from hm where hm.hole=r1.uh),0) tot from r1 where r1.n not in (9,18) group by 1 order by 2 desc limit 12) q),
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
create or replace function golf.panel_sis() returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin return (
/*q3*/
with pf as materialized (select p.*,(p.at at time zone 'Europe/Madrid')::date d,case when p.dev='movil' and p.os='macOS' then case when least(split_part(p.scr,'x',1)::int,split_part(split_part(p.scr,'x',2),'@',1)::int)<600 then 'iPhone' else 'iPad' end when p.os='iOS' then case when least(split_part(p.scr,'x',1)::int,split_part(split_part(p.scr,'x',2),'@',1)::int)>=600 then 'iPad' else 'iPhone' end when p.os='Android' then 'Android' when p.dev='pc' then 'Ordenador' else 'Otro' end eq from golf.perf p where p.at>now()-interval '30 days' and p.scr ~ '^[0-9]+x[0-9]+@'),
  er as materialized (select e.*,(e.at at time zone 'Europe/Madrid')::date dd,(coalesce(e.src,'') ~ '^iabjs' or e.msg ~* 'java object is gone|webkit\.messagehandlers|reading ''M_ID''|script error|resizeobserver|extension') ajeno from golf.perf e where e.kind='error' and e.at>now()-interval '30 days'),
  hoy as (select (now() at time zone 'Europe/Madrid')::date h), ds as (select g::date d from hoy, generate_series(greatest(date '2026-12-20',h-29),h,interval '1 day') g)
 select jsonb_build_object('now',now(),
  'v',(select jsonb_object_agg(t.k,(select jsonb_build_object('ses',count(distinct sid),'fps',round((sum(frames)::numeric/nullif(sum(secs),0)),1),'flu',round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1),'aho',round(100.0*sum(secs) filter(where fps_avg between 27.5 and 31 and fps_p5>=24)/nullif(sum(secs),0),1),'mal',count(distinct sid) filter(where fps_avg<24 and secs>=20),'cong',round(sum(freeze_n)*3600.0/nullif(sum(secs),0),1),'horas',round(sum(secs)/3600.0,1),'err',(select count(*) from er where not ajeno and er.at>t.a and er.at<=t.b),'errs',(select count(distinct sid) from er where not ajeno and er.at>t.a and er.at<=t.b)) from pf where kind='perf' and pf.at>t.a and pf.at<=t.b)) from (values('h24',now()-interval '24 hours',now()),('h24p',now()-interval '48 hours',now()-interval '24 hours'),('d7',now()-interval '7 days',now()),('d7p',now()-interval '14 days',now()-interval '7 days')) t(k,a,b)),
  'dias',(select jsonb_agg(jsonb_build_object('d',ds.d,'ses',q.ses,'fps',q.fps,'flu',q.flu,'err',(select count(*) from er where not ajeno and er.dd=ds.d)) order by ds.d) from ds left join (select d,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu from pf where kind='perf' group by d) q on q.d=ds.d),
  'equipos',(select coalesce(jsonb_agg(jsonb_build_object('k',eq,'ses',ses,'fps',fps,'flu',flu,'horas',h) order by ses desc),'[]'::jsonb) from (select eq,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu,round(sum(secs)/3600.0,1) h from pf where kind='perf' and at>now()-interval '7 days' group by eq) q),
  'navega',(select coalesce(jsonb_agg(jsonb_build_object('k',eq||' · '||br,'ses',ses,'fps',fps,'flu',flu,'aho',aho) order by ses desc),'[]'::jsonb) from (select eq,coalesce(nullif(br,'?'),'dentro de otra app') br,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu,round(100.0*sum(secs) filter(where fps_avg between 27.5 and 31 and fps_p5>=24)/nullif(sum(secs),0),1) aho from pf where kind='perf' and at>now()-interval '7 days' group by 1,2) q),
  'campos',(select coalesce(jsonb_agg(jsonb_build_object('k',course,'ses',ses,'fps',fps,'flu',flu) order by ses desc),'[]'::jsonb) from (select coalesce(course,'?') course,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,round(100.0*sum(secs) filter(where fps_avg>=40)/nullif(sum(secs),0),1) flu from pf where kind='perf' and at>now()-interval '7 days' group by 1) q),
  'vers',(select coalesce(jsonb_agg(jsonb_build_object('k',ver,'ses',ses,'fps',fps,'err',err) order by u desc),'[]'::jsonb) from (select coalesce(p.ver,'?') ver,count(distinct sid) ses,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,(select count(*) from er where not ajeno and coalesce(er.ver,'?')=coalesce(p.ver,'?') and er.at>now()-interval '7 days') err,max(at) u from pf p where kind='perf' and at>now()-interval '7 days' group by p.ver order by max(at) desc limit 8) q),
  'errores',(select coalesce(jsonb_agg(jsonb_build_object('msg',msg,'src',src,'n',n,'s',s,'a',a,'b',b,'dv',dv,'aj',aj,'n24',n24) order by aj,b desc),'[]'::jsonb) from (select left(msg,220) msg,left(max(src),120) src,count(*) n,count(distinct sid) s,min(at) a,max(at) b,string_agg(distinct os||' '||br,', ') dv,bool_or(ajeno) aj,count(*) filter(where at>now()-interval '24 hours') n24 from er group by left(msg,220) limit 40) q),
  'lentas',(select coalesce(jsonb_agg(jsonb_build_object('at',at,'k',eq,'br',br,'scr',scr,'c',course,'fps',fps,'seg',s) order by fps),'[]'::jsonb) from (select sid,max(at) at,max(eq) eq,max(br) br,max(scr) scr,max(course) course,round(sum(frames)::numeric/nullif(sum(secs),0),1) fps,sum(secs) s from pf where kind='perf' and at>now()-interval '7 days' group by sid having sum(secs)>=60 order by 7 limit 25) q),
  'db',jsonb_build_object('size',pg_database_size(current_database()),'golf',(select coalesce(sum(pg_total_relation_size(c.oid)),0) from pg_class c join pg_namespace n on n.oid=c.relnamespace where n.nspname='golf' and c.relkind='r'),
   'conns',(select numbackends from pg_stat_database where datname=current_database()),'max',current_setting('max_connections')::int,'hit',(select round(100.0*blks_hit/nullif(blks_hit+blks_read,0),2) from pg_stat_database where datname=current_database()),
   'tablas',(select jsonb_agg(jsonb_build_object('t',relname,'b',pg_total_relation_size(relid),'r',n_live_tup) order by pg_total_relation_size(relid) desc) from pg_stat_user_tables where schemaname='golf'),
   'clips',(select jsonb_build_object('n',count(*),'b',coalesce(sum((metadata->>'size')::bigint),0),'n24',count(*) filter(where created_at>now()-interval '24 hours')) from storage.objects where bucket_id='golf-clips'),
   'dias',(select jsonb_agg(jsonb_build_object('d',ds.d,'n',coalesce(q.n,0)) order by ds.d) from ds left join (select (at at time zone 'Europe/Madrid')::date d,count(*) n from (select at from golf.scores union all select at from golf.shots union all select at from golf.replays union all select at from golf.perf) x group by 1) q on q.d=ds.d)),
  'freno',(select coalesce(jsonb_agg(jsonb_build_object('k',kind,'n',n,'w',w) order by n desc),'[]'::jsonb) from (select kind,count(*) n,count(distinct who) w from golf.hits where at>now()-interval '24 hours' group by 1) q),
  'claves',(select count(*) from golf.admin_fail where at>now()-interval '24 hours'))
/*q3*/
 ); end $function$;

create or replace function golf.panel_jug() returns jsonb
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
  bf as (select player,count(*) n,sum(total)*9/3600.0 h from golf.banff where not test group by player),
  v as (select player,count(*) n,count(*) filter(where es18 and campo not in ('xm','bf')) v18 from vu group by player),
  ff as (select player,jsonb_object_agg(h,c) j from (select extract(hour from at at time zone 'Europe/Madrid')::int h,player,count(*) c from ho group by 1,2) f group by player),
  du as (select lower(name) k,count(*) c from golf.players group by 1)
 select jsonb_build_object('now',now(),'players',coalesce((select jsonb_agg(jsonb_build_object('tag',p.tag,'name',p.name,'hcp',p.hcp,'world',p.world,'hidden',p.hidden,'created',p.created_at,'seen',p.seen_at,
    'hoyos',coalesce(a.hoyos,0),'horas',round((coalesce(a.horas,0)+coalesce(x.h,0)+coalesce(bf.h,0))::numeric,2),'xmas',coalesce(x.n,0),'bf',coalesce(bf.n,0),'med',coalesce(a.med,0),'ritmo',round(a.ritmo::numeric,1),'var',round(a.var::numeric,2),
    'sesiones',coalesce(a.sesiones,0),'dias',coalesce(a.dias,0),'dif',round(a.dif,2),'aces',coalesce(a.aces,0),'eagles',coalesce(a.eagles,0),'hdia',coalesce(b.hdia,0),'horasdia',coalesce(b.horasdia,0),'larga',round(coalesce(l.larga,0)::numeric,1),'franja',coalesce(ff.j,'{}'::jsonb),
    'vueltas',coalesce(v.n,0),'v18',coalesce(v.v18,0),'cn',coalesce(a.cn,0),'pe',coalesce(a.pe,0),'cc',coalesce(a.cc,0),'rep',du.c,'par',(select count(*) from golf.entries e where e.player=p.id),'ami',(select count(*) from golf.friends f where f.player=p.id),
    'grupos',coalesce((select jsonb_agg(g.name order by m.joined_at) from golf.members m join golf.groups g on g.id=m.group_id where m.player=p.id),'[]'::jsonb),
    'geo',coalesce((select jsonb_agg(jsonb_build_object('p',g.pais,'d',g.disp,'at',g.last,'tz',g.tz) order by g.last desc) from golf.geo g where g.player=p.id),'[]'::jsonb)) order by p.seen_at desc nulls last)
   from golf.players p join du on du.k=lower(p.name) left join a on a.player=p.id left join b on b.player=p.id left join l on l.player=p.id left join x on x.player=p.id left join bf on bf.player=p.id left join v on v.player=p.id left join ff on ff.player=p.id),'[]'::jsonb))
 ); end $function$;

-- si algo no funciona, no se aplica nada
do $$ begin perform golf.panel(); perform golf.panel_ux(7); perform golf.panel_sis(); perform golf.panel_jug(); end $$;
