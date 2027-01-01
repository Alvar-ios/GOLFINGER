-- Nombres sin repetir (pedido por Álvaro, 1 ene 2027). Aplicado el 1 ene 2027 (migración golf_nombres_unicos).
-- Al darse de alta o cambiarse de nombre no se puede coger uno que ya tenga otro. Da igual mayúsculas, tildes, espacios o puntos: «Álvaro G.» y «alvarog» son el mismo.
-- No toca a nadie: quien ya tiene un nombre repetido lo conserva. Dos funciones nuevas y dos cambiadas (golf_join y golf_edit); sin tablas ni datos.
create function golf.nk(s text) returns text language sql immutable set search_path to '' as
$$ select coalesce(nullif(regexp_replace(lower(regexp_replace(normalize(s,NFD),'[\u0300-\u036f]','','g')),'[ ._''-]','','g'),''),lower(s)) $$;
-- si está cogido, lo dice y propone dos libres (viajan en hint)
create function golf.nombre_libre(s text, yo uuid) returns void language plpgsql set search_path to '' as $$
declare h text; begin
 perform pg_advisory_xact_lock(hashtext('golf_nombre'));
 if exists(select 1 from golf.players where golf.nk(name)=golf.nk(s) and id is distinct from yo) then
  select string_agg(c,'|') into h from (select btrim(left(s,13))||' '||n c from generate_series(2,99) n where not exists(select 1 from golf.players where golf.nk(name)=golf.nk(btrim(left(s,13))||n)) order by n limit 2) q;
  raise exception 'Ese nombre ya lo tiene otro jugador.' using errcode='P0001',hint=h; end if; end $$;
revoke all on function golf.nk(text),golf.nombre_libre(text,uuid) from public;

create or replace function public.golf_join(p_name text, p_world boolean default true) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare c text; i uuid; s text := golf.clean(p_name,2,16); u text := replace(gen_random_uuid()::text,'-',''); w text := replace(gen_random_uuid()::text,'-',''); begin
 perform golf.hit('join',12); perform golf.nombre_libre(s,null); c := upper(substr(u,1,12)||substr(w,1,4));
 insert into golf.players(name,token,world) values(s,golf.tok(c),coalesce(p_world,true)) returning id into i;
 return jsonb_build_object('code',substr(c,1,4)||'-'||substr(c,5,4)||'-'||substr(c,9,4)||'-'||substr(c,13,4),'name',s); end $function$;

-- al guardar el perfil solo se mira si el nombre cambia: así, quien lo tenía repetido puede seguir tocando lo demás
create or replace function public.golf_edit(p_code text, p_name text, p_world boolean) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid := golf.who(p_code); s text := golf.clean(p_name,2,16); begin
 if (select golf.nk(name) from golf.players where id=i) is distinct from golf.nk(s) then perform golf.nombre_libre(s,i); end if;
 update golf.players set name=s, world=coalesce(p_world,true) where id=i; return jsonb_build_object('name',s,'world',coalesce(p_world,true)); end $function$;
