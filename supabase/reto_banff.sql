-- Reto de Reyes, en Banff (2 a 6 de enero de 2027): tabla propia, no toca scores ni rounds. Aplicado el 1 de enero (migración golf_reto_banff), con el OK de Álvaro. Abierto antes de lo previsto, el 1 de enero a las 20:30 (migración golf_reto_banff_abre_ya).
create table golf.banff(player uuid not null references golf.players(id) on delete cascade, rid uuid not null, total smallint not null, sc smallint[] not null,
 test boolean not null default false, at timestamptz not null default now(), primary key(player,rid));
create index banff_total on golf.banff(test,total,at);
alter table golf.banff enable row level security; revoke all on golf.banff from anon, authenticated;

create or replace function public.golf_banff(p_code text, p_rid uuid, p_sc integer[], p_test boolean default false) returns jsonb language plpgsql security definer set search_path to '' as $$
declare i uuid := golf.who(p_code); t int; mejor int; pos int; tot int; te boolean := coalesce(p_test,false); begin
 if p_rid is null or p_sc is null or array_ndims(p_sc) is distinct from 1 or cardinality(p_sc)<>18 or exists(select 1 from unnest(p_sc) x where x is null or x not between 1 and 40) then raise exception 'Datos no válidos.'; end if;
 select sum(x) into t from unnest(p_sc) x; if t<45 then raise exception 'Datos no válidos.'; end if;
 if not te and now() < '2027-01-01 20:30:00+01'::timestamptz then raise exception 'El reto no ha empezado.'; end if;
 -- se cierra la noche del 6 de enero; dos horas de margen para quien esté terminando
 if not te and now() >= '2027-01-07 02:00:00+01'::timestamptz then raise exception 'El reto ha terminado.'; end if;
 if (select count(*) from golf.banff where player=i and at>now()-interval '1 day')>=40 then raise exception 'Demasiados resultados por hoy.'; end if;
 insert into golf.banff(player,rid,total,sc,test) values(i,p_rid,t,p_sc::smallint[],te) on conflict do nothing;
 select min(total) into mejor from golf.banff where player=i and test=te;
 select 1+count(*) filter (where m<mejor), 1+count(*) into pos,tot from (select c.player,min(c.total) m from golf.banff c join golf.players p on p.id=c.player and p.world and not p.hidden where c.test=te and c.player<>i group by c.player) q;
 return jsonb_build_object('total',t,'best',mejor,'pos',pos,'of',tot); end $$;

create or replace function public.golf_banff_board(p_code text default null, p_test boolean default false) returns jsonb language plpgsql security definer set search_path to '' as $$
declare i uuid; te boolean := coalesce(p_test,false); begin perform golf.hit('board',900);
 if p_code is not null then select id into i from golf.players where token=golf.tok(p_code); end if;
 return (with b as(select distinct on(c.player) c.player,c.total v,c.at,p.name,p.hcp,p.tag from golf.banff c join golf.players p on p.id=c.player where c.test=te and ((p.world and not p.hidden) or p.id=i) order by c.player,c.total,c.at),
  c as(select b.*,rank() over(order by v) r,row_number() over(order by v,at) o from b)
  select jsonb_build_object('total',(select count(*) from c),'top',coalesce((select jsonb_agg(tag order by o) from c where o<=3),'[]'::jsonb),
   'rows',coalesce((select jsonb_agg(jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'me',coalesce(player=i,false),'at',at) order by o) from c where o<=50),'[]'::jsonb),
   'me',(select jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'me',true) from c where player=i and o>50))); end $$;
revoke all on function public.golf_banff(text,uuid,integer[],boolean), public.golf_banff_board(text,boolean) from public;
grant execute on function public.golf_banff(text,uuid,integer[],boolean), public.golf_banff_board(text,boolean) to anon, authenticated;
