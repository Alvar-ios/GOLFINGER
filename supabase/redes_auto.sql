-- Golfinger · lectura automática de Instagram. APLICADO el 28 de diciembre de 2026. La clave se pega en el panel (nunca en el repo ni en un chat) y se queda en golf.conf, que nadie puede leer desde fuera.
-- Lee la función golf-redes (supabase/functions/golf-redes) cada 6 horas. Para deshacerlo:
--   drop function public.golf_redes_conecta(text,text), public.golf_redes_estado(text), public.golf_redes_lee(), public.golf_redes_guarda(jsonb); delete from golf.conf where k like 'ig\_%'; select cron.unschedule('golf-redes');
create function public.golf_redes_conecta(p_pw text, p_token text) returns boolean
language plpgsql security definer set search_path to '' as $function$
declare t text := regexp_replace(coalesce(p_token,''),'\s','','g'); begin perform golf.admin_check(p_pw);
 if t<>'' and (t !~ '^(IG|EAA)[A-Za-z0-9_-]+$' or length(t) not between 60 and 600) then raise exception 'Eso no parece una clave de Instagram: empieza por EAA o por IG y es muy larga.'; end if;
 delete from golf.conf where k in ('ig_token','ig_desde','ig_leido','ig_error');
 if t<>'' then insert into golf.conf(k,v) values('ig_token',t),('ig_desde',now()::text); end if; return t<>''; end $function$;

create function public.golf_redes_estado(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw);
 return jsonb_build_object('on',exists(select 1 from golf.conf where k='ig_token'),'desde',(select v from golf.conf where k='ig_desde'),'leido',(select v from golf.conf where k='ig_leido'),'error',(select v from golf.conf where k='ig_error')); end $function$;

-- Solo para la función golf-redes (service_role)
create function public.golf_redes_lee() returns jsonb
language sql security definer set search_path to '' as $function$
 select jsonb_build_object('token',(select v from golf.conf where k='ig_token'),'desde',(select v from golf.conf where k='ig_desde'),'leido',(select v from golf.conf where k='ig_leido')) $function$;

create function public.golf_redes_guarda(p jsonb) returns integer
language plpgsql security definer set search_path to '' as $function$
declare n int := 0; begin
 if p ? 'token' then update golf.conf set v=p->>'token' where k='ig_token'; update golf.conf set v=now()::text where k='ig_desde'; end if;
 delete from golf.conf where k in ('ig_leido','ig_error'); insert into golf.conf(k,v) values('ig_leido',now()::text); if coalesce(p->>'error','')<>'' then insert into golf.conf(k,v) values('ig_error',left(p->>'error',300)); end if;
 insert into golf.social as s(red,id,url,tipo,texto,at,v) select distinct on (q->>'id') 'ig',left(q->>'id',60),case when q->>'url' ~ '^https://' then left(q->>'url',300) end,left(q->>'tipo',40),left(q->>'texto',600),(q->>'at')::timestamptz,jsonb_strip_nulls(coalesce(q->'v','{}'::jsonb))
  from jsonb_array_elements(coalesce(p->'posts','[]'::jsonb)) q where length(q->>'id')>0 and q->>'at' is not null
 on conflict (red,id) do update set url=coalesce(excluded.url,s.url),tipo=coalesce(nullif(excluded.tipo,''),s.tipo),texto=coalesce(nullif(excluded.texto,''),s.texto),at=excluded.at,v=s.v||excluded.v,upd=now();
 get diagnostics n = row_count; return n; end $function$;

revoke all on function public.golf_redes_conecta(text,text), public.golf_redes_estado(text), public.golf_redes_lee(), public.golf_redes_guarda(jsonb) from public, anon, authenticated;
grant execute on function public.golf_redes_conecta(text,text), public.golf_redes_estado(text) to anon, authenticated, service_role;
grant execute on function public.golf_redes_lee(), public.golf_redes_guarda(jsonb) to service_role;
select cron.schedule('golf-redes','7 */6 * * *',$$select net.http_post(url:='https://ejneuibfdtawgaykxbko.supabase.co/functions/v1/golf-redes', headers:='{"Content-Type":"application/json"}'::jsonb, body:='{}'::jsonb)$$);
notify pgrst, 'reload schema';
