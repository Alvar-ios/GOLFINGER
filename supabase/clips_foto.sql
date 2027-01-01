-- Foto del golpe (1200 × 630) junto a cada vídeo compartido, para la vista previa del enlace. Aplicado el 1 ene 2027 (migración golf_clips_foto).
-- Mismo nombre que el vídeo, mismo tope por hora (golf.clip_ok) y se borra con él a los 7 días (golf-clips-clean).
update storage.buckets set allowed_mime_types=array['video/mp4','image/jpeg'] where id='golf-clips';
create policy "golf_clips_foto" on storage.objects for insert to anon, authenticated
with check (bucket_id = 'golf-clips' and name ~ '^c/[0-9a-z]{12,24}\.jpg$' and golf.clip_ok());
