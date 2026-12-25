-- Recorrido de la bola de cada hoyo que cuenta, para los vídeos «ayer jugaron este hoyo». Se borra a los 30 días.
create table golf.replays(
  player uuid not null references golf.players(id) on delete cascade,
  rid uuid not null,
  hole smallint not null,
  shots jsonb not null,
  pin real[],
  at timestamptz not null default now(),
  primary key(player,rid,hole));
alter table golf.replays enable row level security;
create index replays_hole_at on golf.replays(hole,at);
create function public.golf_replay(p_code text, p_rid uuid, p_hole int, p_shots jsonb, p_pin real[])
 returns jsonb language plpgsql security definer set search_path to '' as $$
declare i uuid := golf.who(p_code); begin
 if not exists(select 1 from golf.scores s where s.player=i and s.rid=p_rid and s.hole=p_hole) then return '{"ok":false}'::jsonb; end if;
 if jsonb_typeof(p_shots) is distinct from 'array' or jsonb_array_length(p_shots)>40 or length(p_shots::text)>60000 or coalesce(array_length(p_pin,1),0)<>2 then raise exception 'Datos no válidos.'; end if;
 insert into golf.replays(player,rid,hole,shots,pin) values(i,p_rid,p_hole,p_shots,p_pin) on conflict do nothing;
 return '{"ok":true}'::jsonb; end $$;
revoke all on function public.golf_replay(text,uuid,int,jsonb,real[]) from public;
grant execute on function public.golf_replay(text,uuid,int,jsonb,real[]) to anon, authenticated;
select cron.schedule('golf-replays-clean','40 4 * * *',$$delete from golf.replays where at<now()-interval '30 days'$$);

-- Reto Navideño (no pasa por golf.scores): mismo viento y banderas para todos.
alter table golf.replays add column xr boolean not null default false;
create function public.golf_replay_xmas(p_code text, p_rid uuid, p_hole int, p_shots jsonb, p_pin real[])
 returns jsonb language plpgsql security definer set search_path to '' as $$
declare i uuid := golf.who(p_code); begin
 if now()>=timestamptz '2027-01-01 00:00 Europe/Madrid' then return '{"ok":false}'::jsonb; end if;
 if p_rid is null or p_hole is null or p_hole not between 1 and 18 or jsonb_typeof(p_shots) is distinct from 'array' or jsonb_array_length(p_shots) not between 1 and 40 or length(p_shots::text)>60000 or coalesce(array_length(p_pin,1),0)<>2 then raise exception 'Datos no válidos.'; end if;
 if (select count(*) from golf.replays r where r.player=i and r.xr and r.at>now()-interval '1 day')>=400 then return '{"ok":false}'::jsonb; end if;
 insert into golf.replays(player,rid,hole,shots,pin,xr) values(i,p_rid,p_hole,p_shots,p_pin,true) on conflict do nothing;
 return '{"ok":true}'::jsonb; end $$;
revoke all on function public.golf_replay_xmas(text,uuid,int,jsonb,real[]) from public;
grant execute on function public.golf_replay_xmas(text,uuid,int,jsonb,real[]) to anon, authenticated;
