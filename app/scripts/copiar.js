// Mete el juego dentro de la app: copia la web a app/www y le hace los cambios que pide el App Store.
//   npm run copiar        (antes: npm ci)
// La web no se toca: todo sale en app/www, que no se sube al repositorio.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const RAIZ = path.join(__dirname, '..', '..'), APP = path.join(__dirname, '..'), WWW = path.join(APP, 'www');
const cfg = JSON.parse(fs.readFileSync(path.join(APP, 'ajustes.json'), 'utf8'));
const VERSION = process.env.VERSION || require(path.join(APP, 'package.json')).version;

fs.rmSync(WWW, { recursive: true, force: true }); fs.mkdirSync(path.join(WWW, 'lib'), { recursive: true });
const copia = (de, a = de) => { const o = path.join(RAIZ, de), d = path.join(WWW, a); fs.mkdirSync(path.dirname(d), { recursive: true }); fs.cpSync(o, d, { recursive: true }); };

let h = fs.readFileSync(path.join(RAIZ, 'index.html'), 'utf8');
/* cada cambio tiene que encontrar su sitio exactamente una vez: si alguien mueve esa parte de la web, esto avisa en vez de publicar mal */
const cambia = (de, a, que) => { const n = h.split(de).length - 1; if (n !== 1) { console.error(`✗ ${que}: esperaba 1 y hay ${n}`); process.exit(1); } h = h.replace(de, () => a); };

// 1) three.js dentro de la app: Apple no deja bajar código de fuera y así funciona sin conexión
cambia('https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js', 'lib/three.min.js', 'three.js');
fs.copyFileSync(path.join(APP, 'node_modules', 'three', 'build', 'three.min.js'), path.join(WWW, 'lib', 'three.min.js'));
// 2) avisa al juego de que va dentro de la app, antes que cualquier otra cosa
cambia('<head>', `<head><script>window.GAPP=${JSON.stringify({ v: VERSION, nombres: cfg.nombres })}</script><script src="nativo.js"></script>`, 'cabecera');
// 3) nombres: «Ryder» es una marca; en la app se llama Team Cup. Los campos pueden ir con su nombre o con uno neutro (ajustes.json: "reales" o "neutros")
const todo = (re, a, que) => { const n = (h.match(re) || []).length; if (!n) { console.error(`✗ ${que}: no aparece`); process.exit(1); } h = h.replace(re, a); };
todo(/\bRyder\b/g, 'Team Cup', 'Ryder');
if (cfg.nombres === 'neutros') {
  todo(/Centro Nacional( de Golf)?/g, 'Centro Español', 'Centro Nacional'); todo(/Real Golf de Pedreña/g, 'Pedreña', 'Real Golf de Pedreña'); todo(/Club de Campo Villa de Madrid/g, 'Club de Campo', 'Club de Campo');
  const queda = h.match(/Centro Nacional|Real Golf|Villa de Madrid/); if (queda) { console.error('✗ queda un nombre real:', queda[0]); process.exit(1); }
}
// 4) lo que no se puede usar en la app no viaja en ella: el campo escondido (Apple no admite funciones ocultas) y la voz de elBokeron
todo(/(<script type="text\/plain" id="bokD">)[\s\S]*?(<\/script>)/g, '$1$2', 'voz de elBokeron');
// (solo para el simulador de GitHub, que no tiene tarjeta gráfica: SIM=1) poca resolución y pocos fotogramas
if (process.env.SIM) { cambia('let maxPR=2,', 'let maxPR=.4,', 'resolución'); cambia('okN=slowN=0}}requestAnimationFrame(loop)}', 'okN=slowN=0}}setTimeout(()=>requestAnimationFrame(loop),400)}', 'fotogramas'); }
fs.writeFileSync(path.join(WWW, 'index.html'), h);

// 5) solo los archivos que usa el juego (ni panel de administración, ni herramientas, ni documentación)
for (const f of ['lib/mp4-muxer.min.js', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'campos', 'musica', 'sonidos', 'navidad', 'brand/boot.webp', 'brand/svg/golfinger-logo.svg', 'brand/traced-logo.png']) if (fs.existsSync(path.join(RAIZ, f))) copia(f);
for (const f of fs.readdirSync(path.join(RAIZ, 'reto'))) if (/\.m4a$/.test(f)) copia('reto/' + f);

for (const f of ['va', 'pb', 'mu', 'pebble.jpg', 'pares3.jpg', 'valderrama.jpg', 'valderrama-nieve.jpg']) fs.rmSync(path.join(WWW, 'campos', f), { recursive: true, force: true });   // los campos en pruebas no viajan en la app
fs.rmSync(path.join(WWW, 'campos', 'bf', 'NG2.json'), { force: true });   // ni el hoyo 3 de Banff que se está probando

// 6) la parte nativa (vibración, compartir, copia de seguridad del jugador, enlaces)
execFileSync(path.join(APP, 'node_modules', '.bin', 'esbuild'), [path.join(APP, 'nativo-src.js'), '--bundle', '--minify', '--format=iife', '--target=safari16', '--outfile=' + path.join(WWW, 'nativo.js')], { stdio: 'inherit' });

const peso = d => fs.readdirSync(d, { withFileTypes: true }).reduce((s, e) => s + (e.isDirectory() ? peso(path.join(d, e.name)) : fs.statSync(path.join(d, e.name)).size), 0);
// 7) comprobación: nada del juego puede cargar código de fuera
const fuera = [...h.matchAll(/<script[^>]+src="(https?:[^"]+)"/g)].map(m => m[1]); if (fuera.length) { console.error('✗ código de fuera:', fuera); process.exit(1); }
console.log(`✓ app/www lista: versión ${VERSION}, ${(peso(WWW) / 1e6).toFixed(1)} MB, nombres de campos «${cfg.nombres}»`);
