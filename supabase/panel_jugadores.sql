-- Golfinger · panel: jugadores a fondo, país y CSV de redes compartidos. APLICADO el 25 de diciembre de 2026.
-- Todo es nuevo: no cambia ninguna tabla ni función que ya exista, ni toca datos de nadie.
-- Para deshacerlo:
--   drop trigger golf_geo on golf.players; drop function golf.geo_apunta(), public.golf_admin_players(text), public.golf_admin_social_put(text,jsonb); drop table golf.geo; select cron.unschedule('golf-geo-clean');

-- ---------- 1. País y tipo de dispositivo ----------
-- Se guarda el país (lo da la red a partir de la IP; la IP no se guarda) y si es iPhone, Android, ordenador, la app o un programa. Se borra a los 180 días sin volver.
create table golf.geo (
  player uuid not null references golf.players(id) on delete cascade,
  pais text not null,
  disp text not null,
  first timestamptz not null default now(),
  last timestamptz not null default now(),
  primary key (player, pais, disp)
);
alter table golf.geo enable row level security;
revoke all on golf.geo from public, anon, authenticated;

create function golf.geo_apunta() returns trigger language plpgsql security definer set search_path to '' as $function$
declare h json; p text; d text; u text; begin
 h := nullif(current_setting('request.headers', true),'')::json; if h is null then return null; end if;
 p := upper(coalesce(h->>'cf-ipcountry','')); if p !~ '^[A-Z][A-Z0-9]$' then p := '??'; end if;
 u := lower(coalesce(h->>'user-agent',''));
 d := case when coalesce(h->>'origin','') like 'capacitor:%' then 'app'
  when u='' or u ~ 'headless|python|curl|wget|node|axios|go-http|java/|okhttp|phantom|selenium|playwright|puppeteer' then 'programa'
  when u ~ 'iphone' then 'iphone' when u ~ 'ipad' then 'ipad' when u ~ 'android' then 'android' when u ~ 'windows' then 'windows' when u ~ 'macintosh' then 'mac' when u ~ 'linux|cros' then 'linux' else 'otro' end;
 -- una escritura al día como mucho por jugador, país y dispositivo
 insert into golf.geo as g(player,pais,disp) values(new.id,p,d) on conflict (player,pais,disp) do update set last=now() where g.last<now()-interval '1 day';
 return null;
exception when others then return null; end $function$;  -- pase lo que pase, nunca estropea la jugada

create trigger golf_geo after insert or update of seen_at on golf.players for each row execute function golf.geo_apunta();

-- ---------- 2. Jugadores a fondo, para el panel ----------
-- Horas: tiempo entre hoyos seguidos (pausas de más de 15 minutos fuera). Los hoyos que se suben de golpe, al ponerse nombre, cuentan 9 segundos por golpe y no entran en el ritmo.
create function public.golf_admin_players(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw);
 return (with s as materialized (select player,rid,n,hole,at,extract(epoch from at-lag(at) over w)::float8 d,lag(rid) over w pr from golf.scores window w as (partition by player order by at,id)),
  t as materialized (select s.*,(d>=3 and d<900) ok,sum(case when d is null or d>=900 then 1 else 0 end) over (partition by player order by at,hole rows unbounded preceding) ses from s),
  a as (select t.player,count(*) hoyos,sum(case when ok then d else least(t.n,12)*9 end)/3600 horas,
    count(*) filter(where ok and pr=rid) med,
    percentile_cont(.5) within group(order by case when ok and pr=rid then d/t.n end) ritmo,
    stddev_samp(case when ok and pr=rid then d/t.n end)/nullif(avg(case when ok and pr=rid then d/t.n end),0) var,
    count(distinct ses) sesiones,count(distinct (at at time zone 'Europe/Madrid')::date) dias,avg(t.n-i.par) dif,count(*) filter(where t.n=1) aces,
    count(*) filter(where t.n<=i.par-2) eagles from t left join golf.hole_info i on i.hole=t.hole group by t.player),
  b as (select player,max(c) hdia,max(hh) horasdia from (select player,count(*) c,count(distinct extract(hour from at)) hh from golf.scores group by player,(at at time zone 'Europe/Madrid')::date) q group by player),
  l as (select player,max(m) larga from (select player,extract(epoch from max(at)-min(at))/3600 m from t group by player,ses) q group by player),
  x as (select player,count(*) n,sum(total)*9/3600.0 h from golf.xmas where not test group by player),
  f as (select extract(hour from at at time zone 'Europe/Madrid')::int h,player,count(*) c from golf.scores group by 1,2),
  ff as (select player,jsonb_object_agg(h,c) j from f group by player)
  select jsonb_build_object('now',now(),'players',coalesce((select jsonb_agg(jsonb_build_object('tag',p.tag,'name',p.name,'hcp',p.hcp,'world',p.world,'hidden',p.hidden,'created',p.created_at,'seen',p.seen_at,
    'hoyos',coalesce(a.hoyos,0),'horas',round((coalesce(a.horas,0)+coalesce(x.h,0))::numeric,2),'xmas',coalesce(x.n,0),'med',coalesce(a.med,0),'ritmo',round(a.ritmo::numeric,1),'var',round(a.var::numeric,2),
    'sesiones',coalesce(a.sesiones,0),'dias',coalesce(a.dias,0),'dif',round(a.dif,2),'aces',coalesce(a.aces,0),'eagles',coalesce(a.eagles,0),'hdia',coalesce(b.hdia,0),'horasdia',coalesce(b.horasdia,0),'larga',round(coalesce(l.larga,0)::numeric,1),'franja',coalesce(ff.j,'{}'::jsonb),
    'geo',coalesce((select jsonb_agg(jsonb_build_object('p',g.pais,'d',g.disp,'at',g.last) order by g.last desc) from golf.geo g where g.player=p.id),'[]'::jsonb)))
   from golf.players p left join a on a.player=p.id left join b on b.player=p.id left join l on l.player=p.id left join x on x.player=p.id left join ff on ff.player=p.id),'[]'::jsonb))); end $function$;

-- ---------- 3. CSV de redes guardado para los dos ----------
-- Solo escribe en golf.social y solo con la contraseña del panel. Un dato que no venga en el CSV no borra el que ya había.
create function public.golf_admin_social_put(p_pw text, p_posts jsonb) returns integer
language plpgsql security definer set search_path to '' as $function$
declare k int; begin perform golf.admin_check(p_pw);
 if jsonb_typeof(p_posts) is distinct from 'array' or jsonb_array_length(p_posts)>1000 then raise exception 'Datos no válidos.'; end if;
 insert into golf.social as s(red,id,url,tipo,texto,at,v) select distinct on (q->>'red',q->>'id') q->>'red',left(q->>'id',60),case when q->>'url' ~ '^https://' then left(q->>'url',300) end,left(q->>'tipo',40),left(q->>'texto',600),to_timestamp((q->>'at')::float8/1000),jsonb_strip_nulls(coalesce(q->'v','{}'::jsonb))
  from jsonb_array_elements(p_posts) q where q->>'red' in ('ig','tt') and length(q->>'id')>0
 on conflict (red,id) do update set url=coalesce(excluded.url,s.url),tipo=coalesce(nullif(excluded.tipo,''),s.tipo),texto=coalesce(nullif(excluded.texto,''),s.texto),at=excluded.at,v=s.v||excluded.v,upd=now();
 get diagnostics k = row_count; return k; end $function$;

-- ---------- permisos y limpieza ----------
revoke all on function golf.geo_apunta(), public.golf_admin_players(text), public.golf_admin_social_put(text,jsonb) from public, anon, authenticated;
grant execute on function public.golf_admin_players(text), public.golf_admin_social_put(text,jsonb) to anon, authenticated, service_role;
select cron.schedule('golf-geo-clean','50 4 * * *',$$delete from golf.geo where last<now()-interval '180 days'$$);
notify pgrst, 'reload schema';
