/* Enlaces que se comparten: cada uno con su título, su texto y su imagen (WhatsApp, iMessage, Instagram… leen esto sin ejecutar el juego).
   vercel.json manda aquí /v/ID, /d/CÓDIGO, /g/CÓDIGO, /f/CÓDIGO, /h/HOYO, /putt/es, /reto/es, /reyes, /es y /en. Los enlaces viejos (?d=, ?g=, ?f=, ?h=, /v/?c=) siguen valiendo.
   Datos que viajan en el enlace (los pone `enl` en index.html) y que aquí solo se pintan: l idioma · j quién · h hoyo (1-618) · c campo · k qué vídeo es (g golpe, h hoyo, v vuelta, p partida)
   · r reto (r Reyes, x Navideño, i The Challenge) · m distancia, con su unidad · b bola dentro · f hay foto del golpe junto al vídeo · n nombre del grupo o golpes.
   No lee ni guarda nada: ni base de datos ni cookies. */
const fs = require('fs'), path = require('path');
const WEB = 'https://golfinger.vercel.app', V = 1;   // V: subirlo si cambia alguna imagen de compartir/
const CLIP = 'https://ejneuibfdtawgaykxbko.supabase.co/storage/v1/object/public/golf-clips/c/';
const reyes = () => { const t = Date.now(); return t >= Date.parse('2027-01-01T00:00:00+01:00') && t < Date.parse('2027-01-07T00:00:00+01:00'); };
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const nom = (s, n = 18) => String(s || '').normalize('NFC').replace(/[^\p{L}\p{N} _\-'’!?]/gu, '').replace(/\s+/g, ' ').trim().slice(0, n);
const campo = h => h > 600 ? 'z' : h > 500 ? 'y' : h > 400 ? 'm' : h > 300 ? 'k' : h > 200 ? 'v' : h > 100 ? 'p' : h > 0 ? 'n' : '';
const CA = { n: ['del Centro Nacional', 'Centro Nacional'], p: ['de Pedreña', 'Pedreña'], k: ['del Club de Campo', 'Club de Campo'], v: ['de Valderrama', 'Valderrama'], m: ['de Pebble Beach', 'Pebble Beach'], y: ['de los 18 pares 3', 'the 18 par 3s'], z: ['del Reto de Reyes', 'the Three Kings Challenge'] };
const RE = { r: CA.z, x: ['del Reto Navideño', 'the Christmas Challenge'], i: ['de The Challenge', 'The Challenge'] };
const BOT = 'facebookexternalhit|Facebot|Twitterbot|WhatsApp|TelegramBot|Slackbot|Discordbot|LinkedInBot|SkypeUriPreview|Googlebot|bingbot|Applebot|Pinterest|redditbot|Snapchat|bot\\b';

/* qué dice y qué enseña cada enlace */
function que(t, id, q) {
  const en = q.l === 'en' || (q.l !== 'es' && id === 'en') || (t === 'inicio' && id === 'en'), i = en ? 1 : 0, L = (a, b) => en ? b : a;
  const j = nom(q.j), h = /^\d{1,3}$/.test(q.h || '') ? +q.h : 0, hn = h % 100, c = CA[q.c] ? q.c : campo(h), ca = CA[c], re = RE[q.r] || (c === 'z' ? CA.z : null), don = (re || ca || ['', ''])[i], n = /^\d{1,3}$/.test(q.n || '') ? +q.n : 0;
  const gra = L('Se juega con un dedo, en el móvil. Gratis y sin descargar nada.', 'You play it with one finger, on your phone. Free, nothing to download.');
  const ho = hn ? L(`el hoyo ${hn} ${don}`, `hole ${hn}, ${don}`) : don.replace(/^del /, 'el ').replace(/^de los /, 'los ').replace(/^de /, '');
  const o = { en, l: en ? 'en' : 'es', j, c, re, ho, ir: '/' };
  if (t === 'v') {
    const m = /^(\d{1,3}(?:[.,]\d)?)(m|yd)$/.exec(q.m || ''), di = m ? `${m[1]} ${m[2]}` : '', en_ = ho ? L(' en ', hn ? ' on ' : ' in ') + ho : L(' en el campo de prácticas', ' on the range');
    o.t = q.k === 'v' ? (j ? L(`La vuelta de ${j}`, `${j}'s round`) : L('Una vuelta entera', 'A whole round')) + en_ : q.k === 'p' ? L('Nuestra partida', 'Our match') + en_
      : q.k === 'h' ? (j ? L(`${j} juega `, `${j} plays `) : L('Así se juega ', 'Here is ')) + (ho || L('un hoyo', 'a hole')) : q.b === '1' ? L('¡Dentro! ', 'It\'s in! ') + (j || L('Un golpe', 'A shot')) + en_
      : (j || L('Un golpe', 'A shot')) + (di ? (j ? ': ' : L(' de ', ': ')) + di : '') + en_;
    o.d = c === 'z' && reyes() ? L('Solo con tres palos y el putter. Los 3 mejores ganan corona, hasta el 6 de enero. Gratis.', 'Only three clubs and the putter. The top 3 win a crown, until 6 January. Free.') : gra;
    o.im = ['golpe', c]; o.ir = c === 'z' && reyes() ? '/reyes' : '/';
  } else if (t === 'd') {
    o.t = (j ? L(`${j} te reta`, `${j} challenges you`) : L('Te han retado', 'You have been challenged')) + (ho ? L(' en ', hn ? ' on ' : ' at ') + ho : '') + (n ? L(`: ${n} ${n === 1 ? 'golpe' : 'golpes'}`, `: ${n} ${n === 1 ? 'stroke' : 'strokes'}`) : '');
    o.d = L('Mismo viento y mismas banderas para los dos. Con un dedo y gratis.', 'Same wind and same pins for both of you. One finger, free.'); o.im = ['duelo', 'npk'.includes(c) && c ? c : 'n']; o.ir = '/?d=' + encodeURIComponent(id);
  } else if (t === 'g') {
    const g = nom(q.n, 24); o.t = g ? L(`Únete a «${g}» en Golfinger`, `Join “${g}” on Golfinger`) : L('Únete a mi grupo en Golfinger', 'Join my group on Golfinger');
    o.d = (j ? L(`${j} te invita. `, `${j} invites you. `) : '') + L('Partidas y clasificación entre colegas. Gratis y sin descargar nada.', 'Matches and a leaderboard among friends. Free, nothing to download.'); o.im = ['grupo', '']; o.ir = '/?g=' + encodeURIComponent(id);
  } else if (t === 'f') {
    o.t = j ? L(`${j} quiere ser tu amigo en Golfinger`, `${j} wants to be your friend on Golfinger`) : L('Solicitud de amistad en Golfinger', 'Friend request on Golfinger');
    o.d = L('Acepta y comparad hándicap y estadísticas.', 'Accept and compare handicaps and stats.'); o.im = ['amigo', '']; o.ir = '/?f=' + encodeURIComponent(id);
  } else if (t === 'h') {
    const x = +id || 0, w = 'npk'.includes(campo(x)) ? campo(x) : 'n'; o.t = L(`El hoyo ${x % 100} ${CA[w][0]}, ¿en cuántos lo haces?`, `Hole ${x % 100}, ${CA[w][1]}: how many shots do you need?`); o.d = gra; o.im = ['hoyo', w]; o.ir = '/?h=' + x;
  } else if (t === 'putt') {
    o.t = L('¿Lo metes tú?', 'Can you hole it?'); o.d = L('Un putt de una partida de verdad. Ábrelo y acábalo con un dedo. Gratis.', 'A putt from a real round. Open it and finish it with one finger. Free.'); o.im = ['putt', '']; o.ir = '/?putt=1';
  } else if (t === 'reto') {
    o.t = L('The Challenge: ¿firmas el contrato?', 'The Challenge: will you sign the contract?'); o.d = L('18 hoyos, barras negras, viento a tope y swing real. Cuenta para la clasificación mundial.', '18 holes, black tees, full wind and real swing. Counts for the world leaderboard.'); o.im = 'reto/preview-reto3.jpg'; o.ir = '/?reto';
  } else if (t === 'reyes') {
    const f = !reyes(); o.t = f ? L('Reto de Reyes: así ha quedado', 'Three Kings Challenge: final results') : n ? (j ? L(`${j} lleva ${n} golpes en el Reto de Reyes`, `${j} shot ${n} in the Three Kings Challenge`) : L(`${n} golpes en el Reto de Reyes`, `${n} strokes in the Three Kings Challenge`)) : L('Reto de Reyes: 18 hoyos con solo tres palos', 'Three Kings Challenge: 18 holes, only three clubs');
    o.d = f ? gra : L('Los Reyes Magos se han perdido en la nieve. Elige tres palos y sácalos de ahí. Los 3 mejores ganan corona, hasta el 6 de enero.', 'The Three Kings are lost in the snow. Pick three clubs and get them out. The top 3 win a crown, until 6 January.'); o.im = ['reyes', 'z']; o.ir = '/?reyes';
  } else { o.t = L('Golfinger: golf con un dedo', 'Golfinger: one-finger golf'); o.d = L('Centro Nacional, Pedreña y Club de Campo, desde el móvil. Gratis y sin descargar nada.', 'Real Spanish courses on your phone: Centro Nacional, Pedreña and Club de Campo. Free, nothing to download.'); o.im = ['inicio', '']; }
  const ep = reyes() || (Array.isArray(o.im) && o.im[0] === 'reyes') ? 'r' : 'n';
  o.img = WEB + '/' + (Array.isArray(o.im) ? `compartir/${[ep, ...o.im, o.l].filter(Boolean).join('-')}.jpg` : o.im) + '?v=' + V; if (t === 'v' && q.f === '1') o.img = CLIP + id + '.jpg'; o.ep = ep; return o;
}
const cab = (o, url) => `<!doctype html>
<html lang="${o.l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${esc(o.t)}</title><meta name="description" content="${esc(o.d)}"><meta name="robots" content="noindex">
<meta property="og:type" content="website"><meta property="og:site_name" content="Golfinger"><meta property="og:title" content="${esc(o.t)}"><meta property="og:description" content="${esc(o.d)}"><meta property="og:url" content="${esc(url)}">
<meta property="og:image" content="${esc(o.img)}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#8fd3ff"><link rel="icon" href="/${o.ep === 'r' ? 'navidad/reyes-icon.svg' : 'icon.svg'}">`;
/* la página de un vídeo */
const video = (o, id, url) => { const L = (a, b) => o.en ? b : a, z = o.ir === '/reyes'; return cab(o, url) + `<style>
html,body{margin:0}body{min-height:100svh;background:${z ? 'linear-gradient(#12265c,#3a5f9e 60%,#c9dcf2)' : 'linear-gradient(#8fd3ff,#c8ecaa)'};font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#16324a;display:grid;place-items:center}
main{width:min(440px,92vw);display:grid;gap:14px;justify-items:center;padding:18px 0 28px}.l{height:112px}video{width:100%;max-height:62svh;border:4px solid #16324a;border-radius:18px;background:#000;box-shadow:0 6px 0 #16324a}
h1{margin:0;font-weight:900;font-size:20px;text-align:center;line-height:1.25;text-wrap:balance;${z ? 'color:#fff' : ''}}.b{display:block;box-sizing:border-box;width:100%;text-align:center;background:#ffc93c;border:4px solid #16324a;border-radius:18px;box-shadow:0 6px 0 #16324a;padding:14px;font-weight:900;font-size:22px;color:#16324a;text-decoration:none}
.d{font-weight:800;color:#16324a;font-size:15px;padding:10px}[hidden]{display:none!important}</style></head><body><main>
<img class="l" src="/${o.ep === 'r' ? 'navidad/reyes-logo.webp' : 'brand/svg/golfinger-logo.svg'}" alt="Golfinger"><video id="v" playsinline controls loop autoplay muted src="https://ejneuibfdtawgaykxbko.supabase.co/storage/v1/object/public/golf-clips/c/${id}.mp4"></video>
<h1 id="m">${esc(o.t)}</h1><a class="b" href="${o.ir}">${z ? L('Juega el Reto de Reyes', 'Play the Three Kings Challenge') : L('Juega gratis', 'Play for free')}</a>
<a class="d" id="d" href="https://ejneuibfdtawgaykxbko.supabase.co/storage/v1/object/public/golf-clips/c/${id}.mp4?download=golfinger.mp4">${L('Descargar el vídeo', 'Download the video')}</a></main>
<script>document.getElementById('v').onerror=function(){this.hidden=true;document.getElementById('d').hidden=true;document.getElementById('m').textContent=${JSON.stringify(L('Este vídeo ya ha caducado: los vídeos duran 7 días.', 'This video has expired: videos last 7 days.'))}}</script></body></html>`; };
/* las demás: a quien lee la vista previa se le deja aquí; a las personas, derechas al juego */
const salto = (o, url) => cab(o, url) + `<script>if(!/${BOT}/i.test(navigator.userAgent))location.replace(${JSON.stringify(o.ir).replace(/</g, '\\u003c')})</script></head><body style="margin:0;background:${o.ep === 'r' ? '#12265c' : '#8fd3ff'};font-family:system-ui,sans-serif"><noscript><a href="${esc(o.ir)}">Golfinger</a></noscript></body></html>`;

module.exports = (req, res) => {
  const u = new URL(req.url, WEB), q = Object.fromEntries(u.searchParams), t = q.t || 'inicio', id = String(q.id || '');
  if (t === 'img') {   // la imagen de la portada, que cambia sola con la época
    const f = path.join(process.cwd(), 'compartir', `${reyes() ? 'r' : 'n'}-inicio-${id === 'es' ? 'es' : 'en'}.jpg`);
    res.setHeader('Content-Type', 'image/jpeg'); res.setHeader('Cache-Control', 'public, max-age=3600'); return res.status(200).send(fs.readFileSync(f));
  }
  res.setHeader('Content-Type', 'text/html; charset=utf-8'); res.setHeader('Cache-Control', 'public, max-age=300');
  const mal = t === 'v' ? !/^[0-9a-z]{12,24}$/.test(id) : 'dgf'.includes(t) ? !/^[\w-]{2,40}$/.test(id) : t === 'h' ? !((+id > 0 && +id < 19) || (+id > 100 && +id < 119) || (+id > 300 && +id < 319)) : false;
  const o = que(mal ? 'inicio' : t, mal ? '' : id, q), P = { inicio: '/' + (o.en ? 'en' : 'es'), reyes: '/reyes' }, url = WEB + (mal ? '/' : P[t] || `/${t}/${id}`);
  return res.status(200).send(t === 'v' && !mal ? video(o, id, url) : salto(o, url));
};
