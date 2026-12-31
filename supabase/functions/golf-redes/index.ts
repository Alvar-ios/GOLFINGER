// Golfinger · lee las métricas de Instagram y las guarda para el panel. La llama un cron cada hora, o el botón «Leer ahora» del panel con su contraseña.
// La clave vive en golf.conf. Las que empiezan por IG duran 60 días y se renuevan solas; las EAA (apps de Meta creadas desde octubre de 2026) no caducan.
const URL_ = Deno.env.get('SUPABASE_URL')!, SRV = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'apikey, content-type, authorization, x-client-info', 'Content-Type': 'application/json' };
const rpc = async (f: string, b: unknown) => {
  const r = await fetch(`${URL_}/rest/v1/rpc/${f}`, { method: 'POST', headers: { apikey: SRV, Authorization: `Bearer ${SRV}`, 'Content-Type': 'application/json' }, body: JSON.stringify(b) });
  const j = await r.json().catch(() => null);
  if (!r.ok) throw new Error(j?.message || 'Base de datos');
  return j;
};
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS });
  const out = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: CORS });
  let pw = '';
  try { pw = String((await req.json())?.pw || ''); } catch { /* sin cuerpo */ }
  try {
    if (pw) await rpc('golf_redes_estado', { p_pw: pw }); // si la contraseña no vale, corta aquí
    const c = await rpc('golf_redes_lee', {});
    if (!c?.token) return out({ ok: false, msg: 'Instagram no está conectado' });
    const hace = c.leido ? Date.now() - +new Date(c.leido) : 1e12;
    if (hace < (pw ? 60e3 : 50 * 60e3)) return out({ ok: true, msg: 'Ya estaba leído hace un momento' });
    let tok = c.token as string;
    const nueva = !tok.startsWith('IG'), G = nueva ? 'https://graph.facebook.com/v26.0/' : 'https://graph.instagram.com/v26.0/';
    // deno-lint-ignore no-explicit-any
    const ig = async (p: string, q: Record<string, string> = {}): Promise<any> => {
      const r = await fetch(G + p + '?' + new URLSearchParams({ ...q, access_token: tok }));
      const j = await r.json().catch(() => null);
      if (!r.ok) throw new Error((j?.error?.message || 'Instagram ' + r.status).replaceAll(tok, '…'));
      return j;
    };
    // deno-lint-ignore no-explicit-any
    const sal: any = { posts: [] };
    // deno-lint-ignore no-explicit-any
    const val = (d: any) => Object.fromEntries((d?.data || []).map((x: any) => [x.name, x.total_value?.value ?? x.values?.at(-1)?.value]).filter((x: any) => typeof x[1] === 'number'));
    try {
      if (!nueva && c.desde && Date.now() - +new Date(c.desde) > 7 * 864e5) {
        const r = await fetch('https://graph.instagram.com/refresh_access_token?' + new URLSearchParams({ grant_type: 'ig_refresh_token', access_token: tok })), j = await r.json().catch(() => null);
        if (r.ok && j?.access_token) { tok = j.access_token; sal.token = tok; }
      }
      let id = 'me';
      if (nueva) { // con estas claves «me» no es la cuenta: hay que preguntar cuál tiene asignada
        id = (await ig('me/assigned_instagram_accounts', { fields: 'id,username' })).data?.[0]?.id;
        if (!id) throw new Error('La clave vale, pero no tiene ninguna cuenta de Instagram asignada');
      }
      const yo = await ig(id, { fields: 'username,followers_count,media_count' });
      const L = (await ig(id + '/media', { fields: 'id,caption,media_product_type,permalink,timestamp,like_count,comments_count', limit: '50' })).data || [];
      for (const m of L) {
        const cod = String(m.permalink || '').match(/\/(?:p|reel|reels|tv)\/([\w-]+)/)?.[1] || String(m.id), reel = m.media_product_type === 'REELS';
        // deno-lint-ignore no-explicit-any
        let v: any = {}, w: any = {};
        try { v = val(await ig(m.id + '/insights', { metric: 'views,reach,saved,shares,total_interactions' })); } catch { /* las muy nuevas aún no tienen datos */ }
        if (reel) try { w = val(await ig(m.id + '/insights', { metric: 'ig_reels_avg_watch_time' })); } catch { /* igual */ }
        // de una en una: si Meta retira alguna, las demás siguen
        for (const k of reel ? ['reels_skip_rate', 'reposts'] : ['reposts']) try { Object.assign(w, val(await ig(m.id + '/insights', { metric: k }))); } catch { /* no todas las publicaciones la tienen */ }
        sal.posts.push({ id: cod, url: m.permalink, tipo: reel ? 'Reel' : 'Publicación', texto: m.caption || '', at: m.timestamp, v: { views: v.views ?? null, reach: v.reach ?? null, likes: m.like_count ?? null, com: m.comments_count ?? null, sh: v.shares ?? null, sv: v.saved ?? null, seg: w.ig_reels_avg_watch_time != null ? Math.round(w.ig_reels_avg_watch_time / 100) / 10 : null, skip: w.reels_skip_rate != null ? Math.round((w.reels_skip_rate <= 1 ? w.reels_skip_rate * 100 : w.reels_skip_rate) * 10) / 10 : null, rp: w.reposts ?? null } });
      }
      // la cuenta: foto de hoy, con lo de los últimos 7 días
      const fin = Math.floor(Date.now() / 1000), ini = fin - 7 * 86400, a: Record<string, number> = {};
      for (const k of ['views', 'reach', 'total_interactions', 'profile_views', 'website_clicks', 'profile_links_taps']) try { Object.assign(a, val(await ig(id + '/insights', { metric: k, period: 'day', metric_type: 'total_value', since: String(ini), until: String(fin) }))); } catch { /* si una no existe, siguen las demás */ }
      // quién nos ve: edad, sexo, país y ciudad, siempre en grupo. Meta lo da a partir de 100 interacciones en el periodo («e», quien interactúa) y de 100 seguidores («f»)
      // deno-lint-ignore no-explicit-any
      const aud: any = {}, corto = (r: any) => (r?.data?.[0]?.total_value?.breakdowns?.[0]?.results || []).map((x: any) => [String(x.dimension_values?.[0] ?? '').slice(0, 40), x.value]).filter((x: any) => x[0] && typeof x[1] === 'number').sort((p: any, q: any) => q[1] - p[1]).slice(0, 12);
      for (const [c, m] of [['e', 'engaged_audience_demographics'], ['f', 'follower_demographics']]) for (const b of ['country', 'city', 'age', 'gender']) for (const t of ['last_30_days', 'this_month']) try {
        const x = corto(await ig(id + '/insights', { metric: m, period: 'lifetime', timeframe: t, breakdown: b, metric_type: 'total_value' }));
        if (x.length) { (aud[c] ??= {})[b] = x; break; }
      } catch (e) { aud['no_' + c] = (e as Error).message.slice(0, 160); }
      for (const [c, k] of [['vt', 'views'], ['at', 'reach']]) try { const x = corto(await ig(id + '/insights', { metric: k, period: 'day', metric_type: 'total_value', breakdown: 'follow_type', since: String(ini), until: String(fin) })); if (x.length) aud[c] = x; } catch { /* no todas las cuentas lo tienen */ }
      const dia = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Madrid' }).format(new Date());
      sal.posts.push({ id: 'cuenta-' + dia, tipo: 'cuenta', texto: '@' + yo.username, at: new Date().toISOString(), v: { fo: yo.followers_count ?? null, n: yo.media_count ?? null, dias: 7, views: a.views ?? null, reach: a.reach ?? null, int: a.total_interactions ?? null, vis: a.profile_views ?? null, toques: a.website_clicks ?? a.profile_links_taps ?? null, aud: Object.keys(aud).length ? aud : null } });
    } catch (e) { sal.error = (e as Error).message; }
    const n = await rpc('golf_redes_guarda', { p: sal });
    return out({ ok: !sal.error, n, msg: sal.error || undefined });
  } catch (e) { return out({ ok: false, msg: (e as Error).message }, 400); }
});
