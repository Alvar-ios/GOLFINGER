-- Golfinger · métricas de redes para el panel. APLICADO el 25 de diciembre de 2026.
-- Solo se lee con la contraseña del panel. altas: jugadores nuevos en las 24 horas siguientes; antes: media de altas al día de la semana anterior.
create table golf.social (
  red text not null check (red in ('ig','tt')),
  id text not null,
  url text,
  tipo text,
  texto text,
  at timestamptz not null,
  v jsonb not null default '{}'::jsonb,
  upd timestamptz not null default now(),
  primary key (red, id)
);
alter table golf.social enable row level security;
revoke all on golf.social from public, anon, authenticated;

create function public.golf_admin_social(p_pw text) returns jsonb
language plpgsql security definer set search_path to '' as $function$
begin perform golf.admin_check(p_pw);
 return jsonb_build_object('upd',(select max(upd) from golf.social),'posts',coalesce((select jsonb_agg(jsonb_build_object('red',s.red,'id',s.id,'url',s.url,'tipo',s.tipo,'texto',s.texto,'at',s.at,'v',s.v,
  'altas',(select count(*) from golf.players p where p.created_at>=s.at and p.created_at<s.at+interval '24 hours'),
  'antes',(select round(count(*)/7.0,1) from golf.players p where p.created_at>=s.at-interval '7 days' and p.created_at<s.at)) order by s.at desc) from golf.social s),'[]'::jsonb)); end $function$;

revoke all on function public.golf_admin_social(text) from public;
grant execute on function public.golf_admin_social(text) to anon, authenticated, service_role;
notify pgrst, 'reload schema';
