-- Audios de las partidas entre colegas: 5 segundos como máximo, por hoyo y jugador, y se borran a los 5 días.
-- Van en la base de datos (no en un bucket): solo los puede pedir quien está en la partida. Aplicado el 27 dic 2026 en drift-rush.
create table golf.audios(
  match_id uuid not null references golf.matches(id) on delete cascade,
  player uuid not null references golf.players(id) on delete cascade,
  hole smallint not null,
  mime text not null,
  data text not null check (length(data) <= 250000),
  at timestamptz not null default now(),
  primary key(match_id, player, hole));
alter table golf.audios enable row level security;
revoke all on golf.audios from anon, authenticated;

create or replace function public.golf_audio_put(p_code text, p_match text, p_hole integer, p_mime text, p_data text)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare i uuid := golf.who(p_code); m uuid; begin perform golf.hit('audio',120);
 select x.id into m from golf.matches x join golf.entries e on e.match_id=x.id and e.player=i where x.code=upper(btrim(p_match));
 if m is null then raise exception 'No estás en esa partida.'; end if;
 if p_data is null then delete from golf.audios where match_id=m and player=i and hole=p_hole; return '{"ok":true}'::jsonb; end if;
 if not (p_hole between 1 and 18 or p_hole between 101 and 118 or p_hole between 201 and 218 or p_hole between 301 and 318) or p_mime not in ('audio/webm','audio/mp4','audio/ogg') or length(p_data) > 250000 or p_data !~ '^[A-Za-z0-9+/]+=*$' then raise exception 'Datos no válidos.'; end if;
 if (select count(*) from golf.audios where player=i and at > now() - interval '1 day') >= 80 then raise exception 'Demasiados audios por hoy.'; end if;
 insert into golf.audios(match_id,player,hole,mime,data) values(m,i,p_hole,p_mime,p_data)
 on conflict(match_id,player,hole) do update set mime=excluded.mime, data=excluded.data, at=now();
 return '{"ok":true}'::jsonb; end $$;

create or replace function public.golf_audios(p_code text, p_match text, p_hole integer)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare i uuid := golf.who(p_code); m uuid; begin
 select x.id into m from golf.matches x join golf.entries e on e.match_id=x.id and e.player=i where x.code=upper(btrim(p_match));
 if m is null then raise exception 'No estás en esa partida.'; end if;
 return coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'me',a.player=i,'mime',a.mime,'data',a.data) order by a.at)
   from golf.audios a join golf.players p on p.id=a.player where a.match_id=m and a.hole=p_hole and a.at > now() - interval '5 days'),'[]'::jsonb); end $$;

revoke all on function public.golf_audio_put(text,text,integer,text,text), public.golf_audios(text,text,integer) from public, authenticated;
grant execute on function public.golf_audio_put(text,text,integer,text,text), public.golf_audios(text,text,integer) to anon, service_role;

select cron.schedule('golf-audios-clean','17 * * * *',$$delete from golf.audios where at < now() - interval '5 days'$$);
notify pgrst, 'reload schema';
