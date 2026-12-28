/* Recuerda la cuenta de este navegador en una cookie que pone el servidor.
   Por qué: Safari borra lo que guarda la página a los 7 días sin jugar, y el icono de la pantalla de inicio arranca vacío.
   Las cookies del servidor no caducan a los 7 días y el iPhone las copia al crear el icono.
   Solo guarda el código personal, en el propio navegador del jugador: aquí no se apunta nada. */
const RE = /^[0-9A-F]{4}(-[0-9A-F]{4}){3}$/;
module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const sitio = req.headers['sec-fetch-site'];
  if (sitio && sitio !== 'same-origin') return res.status(403).json({});
  const pon = (v, t) => res.setHeader('Set-Cookie', `gfyo=${v}; Max-Age=${t}; Path=/; HttpOnly; Secure; SameSite=Lax`);
  if (req.method === 'GET') {
    const m = /(?:^|;\s*)gfyo=([0-9A-F-]{19})(?:;|$)/.exec(req.headers.cookie || '');
    if (!m || !RE.test(m[1])) return res.status(200).json({});
    pon(m[1], 34560000);
    return res.status(200).json({ c: m[1] });
  }
  if (req.method === 'POST') {
    let b = req.body;
    if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = null; } }
    const c = b && typeof b.c === 'string' ? b.c.toUpperCase() : '';
    if (!RE.test(c)) return res.status(400).json({});
    pon(c, 34560000);
    return res.status(200).json({ ok: 1 });
  }
  if (req.method === 'DELETE') { pon('', 0); return res.status(200).json({ ok: 1 }); }
  return res.status(405).json({});
};
