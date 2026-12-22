-- Vídeos de repeticiones subidos para compartir con un enlace (golfinger.vercel.app/v/?c=...). Duran 7 días.
-- Aplicado el 23 dic 2026 en drift-rush.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('golf-clips','golf-clips',true,31457280,array['video/mp4'])
on conflict (id) do nothing;

-- Tope global: 300 subidas por hora entre todos.
create or replace function golf.clip_ok() returns boolean
language sql stable security definer set search_path = '' as $$
  select (select count(*) from storage.objects o
          where o.bucket_id='golf-clips' and o.created_at > now() - interval '1 hour') < 300
$$;
revoke all on function golf.clip_ok() from public;
grant execute on function golf.clip_ok() to anon, authenticated;
grant usage on schema golf to anon, authenticated;

-- Solo se puede subir (ni listar, ni sobrescribir, ni borrar), con nombre c/<letras y números>.mp4, hasta 30 MB.
create policy "golf_clips_subir" on storage.objects for insert to anon, authenticated
with check (bucket_id = 'golf-clips' and name ~ '^c/[0-9a-z]{12,24}\.mp4$' and golf.clip_ok());

-- Limpieza diaria (4:50 UTC): la función golf-clips-clean (supabase/functions/golf-clips-clean) borra los de más de 7 días.
select cron.schedule('golf-clips-clean','50 4 * * *',
$$select net.http_post(url:='https://ejneuibfdtawgaykxbko.supabase.co/functions/v1/golf-clips-clean', headers:='{"Content-Type":"application/json"}'::jsonb, body:='{}'::jsonb)$$);
