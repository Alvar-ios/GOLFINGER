// Lo que la app hace y la web no puede: vibración de verdad, hoja de compartir de iOS con el vídeo,
// copia de seguridad de tu jugador, enlaces de reto que abren la app y aviso de versión nueva.
import { registerPlugin } from '@capacitor/core';
import { App } from '@capacitor/app';
import { Haptics, ImpactStyle, NotificationType } from '@capacitor/haptics';
import { Share } from '@capacitor/share';
import { Filesystem, Directory } from '@capacitor/filesystem';
import { Preferences } from '@capacitor/preferences';
import { SplashScreen } from '@capacitor/splash-screen';

const G = window.GAPP || (window.GAPP = {});
const nada = () => {};

/* ---- vibración: el juego llama a navigator.vibrate, que en iPhone no existe ---- */
let ult = 0;
const toque = ms => Haptics.impact({ style: ms <= 9 ? ImpactStyle.Light : ms <= 20 ? ImpactStyle.Medium : ImpactStyle.Heavy }).catch(nada);
const vibra = p => {
  const t = performance.now(); if (t - ult < 28) return true; ult = t;
  if (Array.isArray(p)) { if (p.length >= 5) Haptics.notification({ type: NotificationType.Success }).catch(nada); else { let d = 0; p.forEach((v, i) => { if (i % 2 === 0) setTimeout(() => toque(v), d); d += v; }); } }
  else if (p) toque(p);
  return true;
};
try { Object.defineProperty(navigator, 'vibrate', { value: vibra, configurable: true }); } catch (e) { navigator.vibrate = vibra; }

/* ---- compartir: imagen, vídeo o enlace por la hoja de iOS («Guardar vídeo» sale ahí) ---- */
const b64 = f => new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(String(r.result).split(',')[1]); r.onerror = no; r.readAsDataURL(f); });
const aborta = () => new DOMException('Cancelado', 'AbortError');
async function comparte(d = {}) {
  const o = { title: d.title, text: d.text, url: d.url, dialogTitle: d.title };
  if (d.files && d.files.length) {
    o.files = [];
    for (const f of d.files) {
      const n = (f.name || 'golfinger').replace(/[^\w.-]+/g, '_');
      await Filesystem.writeFile({ path: n, data: await b64(f), directory: Directory.Cache });
      o.files.push((await Filesystem.getUri({ path: n, directory: Directory.Cache })).uri);
    }
    delete o.url;
  }
  try { await Share.share(o); } catch (e) { if (/cancel/i.test(String(e && e.message))) throw aborta(); throw e; }
}
try {
  Object.defineProperty(navigator, 'share', { value: comparte, configurable: true, writable: true });
  Object.defineProperty(navigator, 'canShare', { value: d => !!d && !!(d.files || d.url || d.text || d.title), configurable: true, writable: true });
} catch (e) { navigator.share = comparte; navigator.canShare = () => true; }

/* ---- copia de seguridad: el jugador, el equipo y los trofeos viven en localStorage; iOS puede vaciarlo si falta sitio ---- */
const CL = ['golpeo'];
async function guarda() { for (const k of CL) { const v = localStorage.getItem(k); if (v) await Preferences.set({ key: k, value: v }).catch(nada); } }
(async () => {
  let r = 0;
  for (const k of CL) if (!localStorage.getItem(k)) { const { value } = await Preferences.get({ key: k }).catch(() => ({})); if (value) { localStorage.setItem(k, value); r = 1; } }
  if (r) location.reload();
})();
document.addEventListener('visibilitychange', () => { if (document.hidden) guarda(); });
App.addListener('pause', guarda);
setInterval(guarda, 60000);

/* ---- enlaces: golfinger://?d=… y https://golfinger.vercel.app/?d=… entran por la misma puerta que en la web ---- */
const abre = u => { try { const q = new URL(u).search; if (/[?&]((d|g|f|h|c)=|reto\b)/.test(q)) location.replace('index.html' + q); } catch (e) {} };
App.addListener('appUrlOpen', e => abre(e.url));
if (!sessionStorage.getItem('gIni')) { sessionStorage.setItem('gIni', '1'); App.getLaunchUrl().then(r => r && r.url && abre(r.url)).catch(nada); }

/* ---- Game Center (SceneDelegate.swift): entra callado al abrir; su ventana de acceso solo sale si se toca el botón ---- */
const GC = registerPlugin('GameCenter');
G.gc = {
  dentro: false, alEntrar: null,
  marca: (valor, tablas) => GC.marca({ valor, tablas }).catch(nada),
  logros: lista => GC.logros({ lista }).catch(nada),
  abre: async () => { try { const r = await GC.abre(); if (!r.ok) alert(JSON.parse(localStorage.getItem('golpeo') || '{}').lang === 'es' ? 'Para usarlo, entra en Game Center en los Ajustes del iPhone.' : 'To use it, sign in to Game Center in your device Settings.'); } catch (e) {} }
};
GC.addListener('estado', e => { const antes = G.gc.dentro; G.gc.dentro = !!e.dentro; if (e.dentro && !antes && G.gc.alEntrar) G.gc.alEntrar(); }).catch(nada);
setTimeout(() => GC.entra().catch(nada), 1500);

/* ---- pantalla de carga: se quita cuando la del juego ya está pintada ---- */
const quita = () => requestAnimationFrame(() => requestAnimationFrame(() => SplashScreen.hide({ fadeOutDuration: 180 }).catch(nada)));
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', quita); else quita();
setTimeout(quita, 4000);

/* ---- versión nueva: app.json de la web dice cuál es la mínima; el juego enseña el aviso ---- */
const num = v => String(v).split('.').reduce((s, n, i) => s + (+n || 0) * [1e6, 1e3, 1][i], 0);
G.vieja = async () => { try { const r = await fetch('https://golfinger.vercel.app/app.json', { cache: 'no-store' }), j = await r.json(); return num(G.v) < num(j.minima) ? j : null; } catch (e) { return null; } };

/* ---- chuleta para las pruebas en el simulador: una línea en la consola con lo que tiene este iPhone ---- */
addEventListener('load', () => setTimeout(() => {
  let gl = ''; try { const c = document.createElement('canvas').getContext('webgl2') || document.createElement('canvas').getContext('webgl'), x = c.getExtension('WEBGL_debug_renderer_info'); gl = x ? c.getParameter(x.UNMASKED_RENDERER_WEBGL) : 'sí'; } catch (e) { gl = 'no: ' + e.message; }
  const d = document.createElement('div'); d.style.cssText = 'position:fixed;padding:env(safe-area-inset-top) 0 env(safe-area-inset-bottom)'; document.body.appendChild(d); const z = getComputedStyle(d), m = [z.paddingTop, z.paddingBottom].join('/'); d.remove();
  console.log('gapp ' + JSON.stringify({ v: G.v, url: location.href, seguro: isSecureContext, video: 'VideoEncoder' in window, gl, juego: !!window.lab, margenes: m, pantalla: innerWidth + 'x' + innerHeight + '@' + devicePixelRatio }));
}, 9000));
