-- Golfinger · redes cada hora y con historial. Aplicado el 31 de diciembre (migración golf_redes_historial). Solo añade: una tabla nueva, un disparador y la frecuencia de dos tareas.
create table golf.social_hist (red text not null, id text not null, at timestamptz not null default now(), v jsonb not null, primary key (red,id,at));
alter table golf.social_hist enable row level security; revoke all on golf.social_hist from public, anon, authenticated;
create function golf.social_apunta() returns trigger language plpgsql security definer set search_path to '' as $f$
begin if new.tipo<>'cuenta' and new.at>now()-interval '30 days' and (tg_op='INSERT' or new.v is distinct from old.v) then insert into golf.social_hist(red,id,v) values(new.red,new.id,new.v) on conflict do nothing; end if; return null; end $f$;
create trigger social_apunta after insert or update on golf.social for each row execute function golf.social_apunta();
select cron.alter_job((select jobid from cron.job where jobname='golf-redes'), schedule:='7 * * * *'), cron.alter_job((select jobid from cron.job where jobname='golf-tiktok'), schedule:='17 * * * *');
