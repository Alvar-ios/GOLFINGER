-- Aspecto y nivel de cada jugador, y la partida entera para la repetición. Aplicado el 1 de enero de 2027 (migración golf_aspecto_y_partida), con el OK de Álvaro.
create table golf.looks (player uuid primary key references golf.players(id) on delete cascade, av jsonb, nv jsonb, at timestamptz not null default now());
alter table golf.looks enable row level security; revoke all on golf.looks from public, anon, authenticated;
create function public.golf_look_put(p_code text, p_av jsonb, p_nv jsonb) returns jsonb language plpgsql security definer set search_path to '' as $f$
declare i uuid := golf.who(p_code); begin
 if (p_av is not null and jsonb_typeof(p_av)<>'object') or (p_nv is not null and jsonb_typeof(p_nv)<>'object') or length(coalesce(p_av::text,''))>4000 or length(coalesce(p_nv::text,''))>9000 then raise exception 'Datos no válidos.'; end if;
 insert into golf.looks(player,av,nv) values(i,p_av,p_nv) on conflict(player) do update set av=coalesce(excluded.av,golf.looks.av), nv=coalesce(excluded.nv,golf.looks.nv), at=now();
 return '{"ok":true}'::jsonb; end $f$;
create function public.golf_look_get(p_code text) returns jsonb language plpgsql security definer set search_path to '' as $f$
declare i uuid := golf.who(p_code); begin return coalesce((select jsonb_build_object('av',l.av,'nv',l.nv,'at',l.at) from golf.looks l where l.player=i),'{}'::jsonb); end $f$;
-- los golpes de los demás en un hoyo, ahora con su código y su aspecto
create or replace function public.golf_watch(p_code text, p_match text, p_hole integer) returns jsonb language plpgsql security definer set search_path to '' as $f$
declare i uuid := golf.who(p_code); m golf.matches; me golf.entries; begin select * into m from golf.matches where code=upper(btrim(p_match)); select * into me from golf.entries where match_id=m.id and player=i; if me.rid is null then return '[]'::jsonb; end if;
 return coalesce((select jsonb_agg(jsonb_build_object('name',q.name,'tag',q.tag,'av',q.av,'shots',q.shots,'done',q.done,'side',q.side) order by q.o, q.joined) from (select p.name,p.tag,l.av,s.shots,s.done,e.side,e.joined,(case when m.fmt='ryder' and (case when m.pairs then (e.slot+1)/2 else e.slot end)<>(case when m.pairs then (me.slot+1)/2 else me.slot end) then 1 else 0 end) o from golf.shots s join golf.players p on p.id=s.player join golf.entries e on e.match_id=m.id and e.player=s.player left join golf.looks l on l.player=p.id where s.match_id=m.id and s.hole=p_hole and s.player<>i order by o, e.joined limit 8) q),'[]'::jsonb); end $f$;
-- la partida entera: solo para quien la juega y solo los hoyos que él ya ha terminado. En Ryder, los de su cruce. Hasta 8 jugadores
create function public.golf_tape(p_code text, p_match text) returns jsonb language plpgsql security definer set search_path to '' as $f$
declare i uuid := golf.who(p_code); m golf.matches; me golf.entries; begin select * into m from golf.matches where code=upper(btrim(p_match)); select * into me from golf.entries where match_id=m.id and player=i;
 if me.rid is null then raise exception 'No estás en esa partida.'; end if; perform golf.hit('tape',300);
 return (with pl as (select e.player,p.name,p.tag,e.side,l.av,row_number() over(order by (e.player=i) desc,e.joined) n from golf.entries e join golf.players p on p.id=e.player left join golf.looks l on l.player=p.id where e.match_id=m.id
    and (m.fmt<>'ryder' or (case when m.pairs then (e.slot+1)/2 else e.slot end)=(case when m.pairs then (me.slot+1)/2 else me.slot end)) order by (e.player=i) desc,e.joined limit 8),
  hs as (select s.hole from golf.shots s where s.match_id=m.id and s.player=i and s.done)
  select jsonb_build_object('players',(select jsonb_agg(jsonb_build_object('name',name,'tag',tag,'side',side,'av',av,'me',player=i) order by n) from pl),
   'holes',coalesce((select jsonb_object_agg(q.hole,q.r) from (select s.hole,jsonb_agg(jsonb_build_object('i',pl.n-1,'shots',s.shots) order by pl.n) r from golf.shots s join pl on pl.player=s.player where s.match_id=m.id and s.done and s.hole in (select hole from hs) group by s.hole) q),'{}'::jsonb))); end $f$;
revoke all on function public.golf_look_put(text,jsonb,jsonb), public.golf_look_get(text), public.golf_tape(text,text) from public, authenticated;
grant execute on function public.golf_look_put(text,jsonb,jsonb), public.golf_look_get(text), public.golf_tape(text,text) to anon, service_role;
