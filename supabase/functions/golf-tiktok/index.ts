// Golfinger · lee los vídeos de TikTok y los guarda para el panel. La llama un cron cada 6 horas, o el panel con su contraseña (y con «code» al volver de autorizar).
const URL_ = Deno.env.get('SUPABASE_URL')!, SRV = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, T = 'https://open.tiktokapis.com/v2/', VUELTA = 'https://golfinger.vercel.app/admin/';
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
  let pw = '', code = '';
  try { const b = await req.json(); pw = String(b?.pw || ''); code = String(b?.code || ''); } catch { /* sin cuerpo */ }
  try {
    if (code && !pw) return out({ ok: false, msg: 'Falta la contraseña' }, 400);
    if (pw) await rpc('golf_tiktok_estado', { p_pw: pw }); // si la contraseña no vale, corta aquí
    const c = await rpc('golf_tiktok_lee', {});
    if (!c?.key || !(code || c.refresh)) return out({ ok: false, msg: 'TikTok no está conectado' });
    const hace = c.leido ? Date.now() - +new Date(c.leido) : 1e12;
    if (!code && hace < (pw ? 60e3 : 5 * 3600e3)) return out({ ok: true, msg: 'Ya estaba leído hace un momento' });
    const limpio = (s: string) => [c.secret, c.token, c.refresh].filter(Boolean).reduce((a: string, x: string) => a.replaceAll(x, '…'), s);
    // deno-lint-ignore no-explicit-any
    const sal: any = {};
    try {
      let tok = c.token as string;
      if (code || !tok || !c.vence || Date.now() > +new Date(c.vence) - 5 * 60e3) {
        const b = new URLSearchParams({ client_key: c.key, client_secret: c.secret, ...(code ? { grant_type: 'authorization_code', code, redirect_uri: VUELTA } : { grant_type: 'refresh_token', refresh_token: c.refresh }) });
        const r = await fetch(T + 'oauth/token/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: b }), j = await r.json().catch(() => null);
        if (!r.ok || !j?.access_token || !j?.refresh_token) throw new Error(j?.error_description || j?.error || 'TikTok ' + r.status);
        tok = j.access_token;
        // la llave de renovar cambia en cada uso: se guarda antes de nada
        await rpc('golf_tiktok_guarda', { p: { token: tok, refresh: j.refresh_token, vence: new Date(Date.now() + (j.expires_in || 7200) * 1000).toISOString(), nueva: !!code } });
      }
      // deno-lint-ignore no-explicit-any
      const tt = async (p: string, body?: unknown): Promise<any> => {
        const r = await fetch(T + p, { method: body ? 'POST' : 'GET', headers: { Authorization: `Bearer ${tok}`, 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined }), j = await r.json().catch(() => null);
        if (!r.ok || (j?.error?.code && j.error.code !== 'ok')) throw new Error((j?.error?.code || 'TikTok ' + r.status) + (j?.error?.message ? ': ' + j.error.message : ''));
        return j?.data;
      };
      const posts = [], yo = (await tt('user/info/?fields=open_id,display_name,follower_count,likes_count,video_count'))?.user || {};
      let cur: number | undefined, mas = true;
      for (let i = 0; mas && i < 6; i++) {
        const d = await tt('video/list/?fields=id,title,video_description,create_time,share_url,view_count,like_count,comment_count,share_count', { max_count: 20, ...(cur ? { cursor: cur } : {}) });
        for (const v of d?.videos || []) posts.push({ id: String(v.id), url: String(v.share_url || '').split('?')[0] || null, tipo: 'Vídeo', texto: v.title || v.video_description || '', at: new Date(v.create_time * 1000).toISOString(), v: { views: v.view_count ?? null, likes: v.like_count ?? null, com: v.comment_count ?? null, sh: v.share_count ?? null } });
        mas = !!d?.has_more; cur = d?.cursor;
      }
      const dia = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Madrid' }).format(new Date());
      posts.push({ id: 'cuenta-' + dia, tipo: 'cuenta', texto: yo.display_name || '', at: new Date().toISOString(), v: { fo: yo.follower_count ?? null, n: yo.video_count ?? null, likes: yo.likes_count ?? null } });
      sal.posts = posts;
    } catch (e) { sal.error = limpio((e as Error).message); }
    const n = await rpc('golf_tiktok_guarda', { p: sal });
    return out({ ok: !sal.error, n, msg: sal.error || undefined });
  } catch (e) { return out({ ok: false, msg: (e as Error).message }, 400); }
});
