-- PENDIENTE DE APLICAR (falta el sí de Álvaro). Mulligan en las partidas con colegas:
-- el hoyo cuenta en la partida, pero no entra en las tablas (y sin ese hoyo la vuelta tampoco se completa para The Challenge ni el hándicap).
-- Después de aplicarlo: PRU_OK.mull=1 en index.html.
begin;
drop function public.golf_hole(text,uuid,integer,integer,text,text,text);
CREATE OR REPLACE FUNCTION public.golf_hole(p_code text, p_rid uuid, p_hole integer, p_n integer, p_tee text, p_assist text, p_match text DEFAULT NULL::text, p_mull boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare i uuid := golf.who(p_code); m golf.matches; e golf.entries; k int; s smallint[]; t int; old int; pos int; rp int; c text; f int; l int; rt int; a text; begin perform golf.okt(p_tee,p_assist);
 if not (p_hole between 1 and 18 or p_hole between 101 and 118 or p_hole between 301 and 318) or p_n not between 1 and 40 then raise exception 'Datos no válidos.'; end if;
 if (select count(*) from golf.scores where player=i and at>now()-interval '1 day')>=400 then raise exception 'Demasiados resultados por hoy.'; end if;
 if p_match is not null then select * into m from golf.matches where code=upper(btrim(p_match)); select * into e from golf.entries where match_id=m.id and player=i for update;
  f := case when m.course='k' then 310 when m.course in ('j','l') then 301 when m.course='b' then 10 when m.course='q' then 110 when m.course in ('p','r') then 101 else 1 end; l := case when m.course in ('c','r','l') then 18 else 9 end;
  if e.rid=p_rid and m.tee=p_tee and e.total is null then
   if m.hole=p_hole then update golf.entries set sc=array[p_n]::smallint[], total=p_n, assist=p_assist, at=now() where match_id=m.id and player=i;
   elsif m.hole is null and cardinality(e.sc)=p_hole-f then update golf.entries set sc=e.sc||p_n::smallint, total=(case when p_hole=f+l-1 then (select sum(x) from unnest(e.sc||p_n::smallint) x) end), assist=(case when 'easy' in (e.assist,p_assist) then 'easy' else p_assist end), at=now() where match_id=m.id and player=i; end if; end if; end if;
 -- las partidas con viento flojo no cuentan para las tablas
 if m.wind=1 or (p_match is not null and coalesce(p_mull,false)) then return jsonb_build_object('off',true); end if;
 select min(n) into old from golf.scores where player=i and hole=p_hole and tee=p_tee;
 insert into golf.scores(player,rid,hole,n,tee,assist) values(i,p_rid,p_hole,p_n,p_tee,p_assist) on conflict do nothing;
 foreach c in array (case when p_hole>309 then array['k','l'] when p_hole>300 then array['j','l'] when p_hole>109 then array['q','r'] when p_hole>100 then array['p','r'] when p_hole<10 then array['a','c'] else array['b','c'] end) loop
  f := case when c='k' then 310 when c in ('j','l') then 301 when c='b' then 10 when c='q' then 110 when c in ('p','r') then 101 else 1 end; l := case when c in ('c','r','l') then 18 else 9 end;
  select count(*), array_agg(n order by hole), sum(n), (case when bool_or(assist='easy') then 'easy' when bool_or(assist='mid') then 'mid' else 'real' end) into k,s,t,a from golf.scores where player=i and rid=p_rid and tee=p_tee and hole between f and f+l-1;
  if k=l then insert into golf.rounds(player,rid,course,total,sc,tee,assist) values(i,p_rid,c,t,s,p_tee,a) on conflict do nothing; rt := t;
   if c in ('c','r','l') and p_tee='negras' then select 1+count(*) into rp from (select r.player from golf.rounds r join golf.players p on p.id=r.player and p.world and not p.hidden where r.course=c and r.tee=p_tee and r.player<>i group by r.player having min(r.total)<t) q; end if; end if; end loop;
 pos := null; perform 1 from (select r.player from golf.scores r join golf.players p on p.id=r.player and p.world and not p.hidden where r.hole=p_hole and r.tee=p_tee and r.player<>i group by r.player having min(r.n)<least(p_n,coalesce(old,99))) q;
 return jsonb_build_object('best',(old is null or p_n<old),'pos',pos,'round',rt,'rpos',rp); end $function$;
revoke all on function public.golf_hole(text,uuid,integer,integer,text,text,text,boolean) from public, authenticated;
grant execute on function public.golf_hole(text,uuid,integer,integer,text,text,text,boolean) to anon, service_role;
commit;
