-- Deshace amigos_eventos_torneos.sql: borra lo nuevo y deja las tres funciones de amigos como estaban.
-- Ojo: se pierden los torneos, las marcas del evento de la semana y las métricas guardadas. Las partidas ya jugadas no.
drop function if exists public.golf_admin_social(text), public.golf_cup_del(text,text), public.golf_cups(text,text), public.golf_cup_new(text,text,text,text[],text,text,integer), public.golf_evt_board(text,integer), public.golf_evt(text,integer,uuid,integer[]), public.golf_friend_ask(text,text,text);
drop function if exists golf.cup_j(golf.cups,uuid), golf.cup_abre(golf.cups), golf.cup_fin(golf.cups);

CREATE OR REPLACE FUNCTION public.golf_friend_ask(p_code text, p_tag text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); a golf.players; begin perform golf.hit('friend',60);
 select * into a from golf.players where tag=upper(btrim(p_tag));
 if a.id is null then raise exception 'Ese enlace de amistad ya no vale.'; end if;
 if a.id=me then return jsonb_build_object('name',a.name,'state','self'); end if;
 if exists(select 1 from golf.friends where player=me and friend=a.id) then return jsonb_build_object('name',a.name,'state','friends','hcp',a.hcp); end if;
 if not exists(select 1 from golf.freq where fr=me and too=a.id) then insert into golf.freq(fr,too) values(a.id,me) on conflict do nothing;
 else insert into golf.friends values(me,a.id),(a.id,me) on conflict do nothing; delete from golf.freq where (fr=me and too=a.id) or (fr=a.id and too=me); return jsonb_build_object('name',a.name,'state','friends','hcp',a.hcp); end if;
 return jsonb_build_object('name',a.name,'state','pending','hcp',a.hcp,'tag',a.tag);
end $function$;

CREATE OR REPLACE FUNCTION public.golf_friend_answer(p_code text, p_tag text, p_ok boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); a uuid; begin
 select id into a from golf.players where tag=upper(btrim(p_tag));
 if a is null or not exists(select 1 from golf.freq where fr=a and too=me) then raise exception 'Esa solicitud ya no está.'; end if;
 delete from golf.freq where (fr=a and too=me) or (fr=me and too=a);
 if p_ok then insert into golf.friends values(me,a),(a,me) on conflict do nothing; end if;
 return '{"ok":true}'::jsonb; end $function$;

CREATE OR REPLACE FUNCTION public.golf_friends(p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'golf', 'public'
AS $function$
declare me uuid := golf.who(p_code); begin
 return jsonb_build_object('tag',(select tag from golf.players where id=me),'hcp',(select hcp from golf.players where id=me),
  'requests',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hcp',p.hcp) order by q.at desc) from golf.freq q join golf.players p on p.id=q.fr where q.too=me),'[]'::jsonb),
  'friends',coalesce((select jsonb_agg(jsonb_build_object('name',p.name,'tag',p.tag,'hcp',p.hcp,
   'rounds',(select count(distinct rid) from golf.rounds r where r.player=p.id),'best18',(select min(total) from golf.rounds r where r.player=p.id and course='c'),
   'last',(select max(at) from golf.scores s where s.player=p.id)) order by p.name) from golf.friends f join golf.players p on p.id=f.friend where f.player=me),'[]'::jsonb));
end $function$;

drop table if exists golf.cup_days, golf.cups, golf.evt, golf.social, golf.fno;
drop function if exists golf.amk(uuid);
grant execute on function public.golf_friend_ask(text,text), public.golf_friend_answer(text,text,boolean), public.golf_friends(text) to anon, authenticated, service_role;
notify pgrst, 'reload schema';
