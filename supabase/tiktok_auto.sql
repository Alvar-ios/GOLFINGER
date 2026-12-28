-- Golfinger · lectura automática de TikTok (app «Golfinger panel» en modo de pruebas, solo lectura). APLICADO el 29 de diciembre de 2026.
-- Las claves se pegan en el panel (nunca en el repo ni en un chat) y se quedan en golf.conf, que nadie puede leer desde fuera.
-- La llave de entrada dura 2 horas y la de renovar 180 días y cambia en cada uso: la función golf-tiktok guarda siempre la última. Para deshacerlo:
--   drop function public.golf_tiktok_conecta(text,text,text), public.golf_tiktok_estado(text), public.golf_tiktok_lee(), public.golf_tiktok_guarda(jsonb); delete from golf.conf where k like 'tt\_%'; select cron.unschedule('golf-tiktok');
create function public.golf_tiktok_conecta(p_pw text, p_key text, p_secret text) returns boolean
language plpgsql security definer set search_path to '' as $function$
declare a text := regexp_replace(coalesce(p_key,''),'\s','','g'); b text := regexp_replace(coalesce(p_secret,''),'\s','','g'); begin perform golf.admin_check(p_pw);
 if a||b<>'' and (a !~ '^[A-Za-z0-9]{8,60}$' or b !~ '^[A-Za-z0-9]{16,120}$') then raise exception 'Esas claves no parecen de TikTok: son dos, «Client key» y «Client secret», solo con letras y números.'; end if;
 delete from golf.conf where k in ('tt_key','tt_secret','tt_token','tt_vence','tt_refresh','tt_desde','tt_leido','tt_error');
 if a<>'' then insert into golf.conf(k,v) values('tt_key',a),('tt_secret',b); end if; return a<>''; end $function$;

-- La «Client key» no es secreta: va en la dirección de autorizar de TikTok
create function public.golf_tiktok_estado(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw);
 return jsonb_build_object('key',(select v from golf.conf where k='tt_key'),'on',exists(select 1 from golf.conf where k='tt_refresh'),'desde',(select v from golf.conf where k='tt_desde'),'leido',(select v from golf.conf where k='tt_leido'),'error',(select v from golf.conf where k='tt_error')); end $function$;

-- Solo para la función golf-tiktok (service_role)
create function public.golf_tiktok_lee() returns jsonb
language sql security definer set search_path to '' as $function$
 select jsonb_build_object('key',(select v from golf.conf where k='tt_key'),'secret',(select v from golf.conf where k='tt_secret'),'token',(select v from golf.conf where k='tt_token'),'vence',(select v from golf.conf where k='tt_vence'),'refresh',(select v from golf.conf where k='tt_refresh'),'leido',(select v from golf.conf where k='tt_leido')) $function$;

create function public.golf_tiktok_guarda(p jsonb) returns integer
language plpgsql security definer set search_path to '' as $function$
declare n int := 0; begin
 if p ? 'refresh' then
  if p->>'nueva'='true' then delete from golf.conf where k='tt_desde'; insert into golf.conf(k,v) values('tt_desde',now()::text); end if;
  delete from golf.conf where k in ('tt_token','tt_vence','tt_refresh'); insert into golf.conf(k,v) values('tt_token',p->>'token'),('tt_vence',p->>'vence'),('tt_refresh',p->>'refresh'); end if;
 if p ? 'posts' or p ? 'error' then delete from golf.conf where k in ('tt_leido','tt_error'); insert into golf.conf(k,v) values('tt_leido',now()::text); if coalesce(p->>'error','')<>'' then insert into golf.conf(k,v) values('tt_error',left(p->>'error',300)); end if; end if;
 insert into golf.social as s(red,id,url,tipo,texto,at,v) select distinct on (q->>'id') 'tt',left(q->>'id',60),case when q->>'url' ~ '^https://' then left(q->>'url',300) end,left(q->>'tipo',40),left(q->>'texto',600),(q->>'at')::timestamptz,jsonb_strip_nulls(coalesce(q->'v','{}'::jsonb))
  from jsonb_array_elements(coalesce(p->'posts','[]'::jsonb)) q where length(q->>'id')>0 and q->>'at' is not null
 on conflict (red,id) do update set url=coalesce(excluded.url,s.url),tipo=coalesce(nullif(excluded.tipo,''),s.tipo),texto=coalesce(nullif(excluded.texto,''),s.texto),at=excluded.at,v=s.v||excluded.v,upd=now();
 get diagnostics n = row_count; return n; end $function$;

revoke all on function public.golf_tiktok_conecta(text,text,text), public.golf_tiktok_estado(text), public.golf_tiktok_lee(), public.golf_tiktok_guarda(jsonb) from public, anon, authenticated;
grant execute on function public.golf_tiktok_conecta(text,text,text), public.golf_tiktok_estado(text) to anon, authenticated, service_role;
grant execute on function public.golf_tiktok_lee(), public.golf_tiktok_guarda(jsonb) to service_role;
select cron.schedule('golf-tiktok','17 */6 * * *',$$select net.http_post(url:='https://ejneuibfdtawgaykxbko.supabase.co/functions/v1/golf-tiktok', headers:='{"Content-Type":"application/json"}'::jsonb, body:='{}'::jsonb)$$);
notify pgrst, 'reload schema';
