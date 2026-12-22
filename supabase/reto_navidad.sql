-- Reto Navideño: tabla propia (no toca scores ni rounds). test = vueltas de prueba antes de publicarlo
create table golf.xmas(player uuid not null references golf.players(id) on delete cascade, rid uuid not null, total smallint not null, sc smallint[] not null, test boolean not null default false, at timestamptz not null default now(), primary key(player,rid));
create index xmas_total on golf.xmas(test,total,at);
alter table golf.xmas enable row level security;
revoke all on golf.xmas from public, anon, authenticated;

create function public.golf_xmas(p_code text, p_rid uuid, p_sc integer[], p_test boolean default false) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid := golf.who(p_code); t int; mejor int; pos int; tot int; te boolean := coalesce(p_test,false); begin
 if p_rid is null or p_sc is null or array_ndims(p_sc) is distinct from 1 or cardinality(p_sc)<>18 or exists(select 1 from unnest(p_sc) x where x is null or x not between 1 and 40) then raise exception 'Datos no válidos.'; end if;
 select sum(x) into t from unnest(p_sc) x; if t<45 then raise exception 'Datos no válidos.'; end if;
 -- se cierra el 31 de diciembre; dos horas de margen para quien esté terminando
 if not te and now() >= '2027-01-01 02:00:00+01'::timestamptz then raise exception 'El reto ha terminado.'; end if;
 if (select count(*) from golf.xmas where player=i and at>now()-interval '1 day')>=40 then raise exception 'Demasiados resultados por hoy.'; end if;
 insert into golf.xmas(player,rid,total,sc,test) values(i,p_rid,t,p_sc::smallint[],te) on conflict do nothing;
 select min(total) into mejor from golf.xmas where player=i and test=te;
 select 1+count(*) filter (where m<mejor), 1+count(*) into pos,tot from (select c.player,min(c.total) m from golf.xmas c join golf.players p on p.id=c.player and p.world and not p.hidden where c.test=te and c.player<>i group by c.player) q;
 return jsonb_build_object('total',t,'best',mejor,'pos',pos,'of',tot); end $function$;

create function public.golf_xmas_board(p_code text default null, p_test boolean default false) returns jsonb
language plpgsql security definer set search_path to '' as $function$
declare i uuid; te boolean := coalesce(p_test,false); begin perform golf.hit('board',900);
 if p_code is not null then select id into i from golf.players where token=golf.tok(p_code); end if;
 return (with b as(select distinct on(c.player) c.player,c.total v,c.at,p.name,p.hcp,p.tag from golf.xmas c join golf.players p on p.id=c.player where c.test=te and ((p.world and not p.hidden) or p.id=i) order by c.player,c.total,c.at),
  c as(select b.*,rank() over(order by v) r,row_number() over(order by v,at) o from b)
  select jsonb_build_object('total',(select count(*) from c),'top',coalesce((select jsonb_agg(tag order by o) from c where o<=10),'[]'::jsonb),
   'rows',coalesce((select jsonb_agg(jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'me',coalesce(player=i,false),'at',at) order by o) from c where o<=50),'[]'::jsonb),
   'me',(select jsonb_build_object('r',r,'name',name,'hi',hcp,'tag',tag,'v',v,'me',true) from c where player=i and o>50))); end $function$;
revoke all on function public.golf_xmas(text,uuid,integer[],boolean), public.golf_xmas_board(text,boolean) from public;
grant execute on function public.golf_xmas(text,uuid,integer[],boolean), public.golf_xmas_board(text,boolean) to anon, authenticated, service_role;
notify pgrst, 'reload schema';
