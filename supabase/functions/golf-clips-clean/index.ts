// Golfinger: borra los vídeos de repeticiones con más de 7 días (bucket golf-clips, carpeta c/).
// Solo borra vídeos caducados, así que no necesita contraseña: lo llama cada día pg_cron (supabase/clips.sql).
import { createClient } from "jsr:@supabase/supabase-js@2";

const DIAS = 7;

Deno.serve(async () => {
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const lim = Date.now() - DIAS * 864e5;
  let borrados = 0;
  for (let vuelta = 0; vuelta < 20; vuelta++) {
    const { data, error } = await sb.storage.from("golf-clips").list("c", { limit: 1000, sortBy: { column: "created_at", order: "asc" } });
    if (error) return new Response(JSON.stringify({ error: error.message, borrados }), { status: 500 });
    const viejos = (data || []).filter((f) => f.created_at && new Date(f.created_at).getTime() < lim).map((f) => "c/" + f.name);
    if (!viejos.length) break;
    const { error: e2 } = await sb.storage.from("golf-clips").remove(viejos);
    if (e2) return new Response(JSON.stringify({ error: e2.message, borrados }), { status: 500 });
    borrados += viejos.length;
    if (viejos.length < (data || []).length) break;
  }
  return new Response(JSON.stringify({ borrados }), { headers: { "Content-Type": "application/json" } });
});
