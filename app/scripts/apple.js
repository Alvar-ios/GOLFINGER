// Pone en App Store Connect lo de Game Center y el evento, con la clave de la API (secretos ASC_*). Lo lanza .github/workflows/ios.yml.
//   node scripts/apple.js gamecenter | evento | version | borrador
// Se puede repetir: lo que ya existe no se toca. NUNCA envía nada a revisión.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const APP = '6852241187', BUNDLE = 'com.golfinger.app', API = 'https://api.appstoreconnect.apple.com';
const b = o => Buffer.from(JSON.stringify(o)).toString('base64url');
function ficha() {
  const t = Math.floor(Date.now() / 1000), c = b({ alg: 'ES256', kid: process.env.ASC_KEY_ID, typ: 'JWT' }) + '.' + b({ iss: process.env.ASC_ISSUER_ID, iat: t, exp: t + 900, aud: 'appstoreconnect-v1' });
  return c + '.' + crypto.sign('sha256', Buffer.from(c), { key: process.env.ASC_KEY_P8, dsaEncoding: 'ieee-p1363' }).toString('base64url');
}
async function pide(m, u, data, callado) {
  const r = await fetch(API + u, { method: m, headers: { Authorization: 'Bearer ' + ficha(), 'Content-Type': 'application/json' }, body: data ? JSON.stringify({ data }) : undefined });
  const t = await r.text(), j = t ? JSON.parse(t) : {};
  if (!r.ok) { const e = new Error(`${m} ${u} ${r.status} ${(j.errors || []).map(x => x.detail + ' ' + JSON.stringify(x.source || '') + (x.meta ? ' ' + JSON.stringify(x.meta.associatedErrors || x.meta) : '')).join(' | ')}`); if (!callado) console.error('✗ ' + e.message); throw e; }
  return j;
}
const rel = (type, id) => ({ data: { type, id } });
const crea = (type, attributes, relationships) => pide('POST', '/v1/' + type, { type, attributes, relationships }).then(r => r.data);
async function sube(type, relN, relT, id, f, mas = {}) {
  const buf = fs.readFileSync(f), d = await crea(type, { fileSize: buf.length, fileName: path.basename(f), ...mas }, { [relN]: rel(relT, id) });
  for (const o of d.attributes.uploadOperations) {
    const r = await fetch(o.url, { method: o.method, headers: Object.fromEntries(o.requestHeaders.map(h => [h.name, h.value])), body: buf.subarray(o.offset, o.offset + o.length) });
    if (!r.ok) throw new Error('subida ' + r.status);
  }
  const at = { uploaded: true };
  await pide('PATCH', `/v1/${type}/${d.id}`, { type, id: d.id, attributes: at });
}
const IMG = path.join(__dirname, '..', 'gamecenter');

async function gamecenter() {
  // el permiso en el identificador
  const ids = (await pide('GET', '/v1/bundleIds?filter[identifier]=' + BUNDLE)).data.find(x => x.attributes.identifier === BUNDLE);
  const caps = (await pide('GET', `/v1/bundleIds/${ids.id}/bundleIdCapabilities`)).data.map(x => x.attributes.capabilityType);
  if (!caps.includes('GAME_CENTER')) await crea('bundleIdCapabilities', { capabilityType: 'GAME_CENTER' }, { bundleId: rel('bundleIds', ids.id) });
  console.log('✓ permiso de Game Center');
  let det = null; try { det = (await pide('GET', `/v1/apps/${APP}/gameCenterDetail`, null, 1)).data; } catch (e) {}
  if (!det) det = await crea('gameCenterDetails', undefined, { app: rel('apps', APP) });
  const G = { gameCenterDetail: rel('gameCenterDetails', det.id) };
  // clasificaciones
  const hayL = (await pide('GET', `/v1/gameCenterDetails/${det.id}/gameCenterLeaderboards?limit=200`)).data.map(x => x.attributes.vendorIdentifier);
  const L = [['reto.semana', 'The Challenge: this week', 'The Challenge: esta semana', 'ASC', 1], ['reto.centro', 'The Challenge: Centro Español', 'The Challenge: Centro Español', 'ASC'], ['reto.pedrena', 'The Challenge: Pedreña', 'The Challenge: Pedreña', 'ASC'], ['reto.club', 'The Challenge: Club de Campo', 'The Challenge: Club de Campo', 'ASC'], ['trofeos', 'Trophy points', 'Puntos de trofeos', 'DESC']];
  // la de la semana empieza en lunes, a las 00:00 de Madrid
  const lunes = new Date(); lunes.setUTCHours(23, 0, 0, 0); while (lunes.getUTCDay() !== 0 || lunes < Date.now() + 36e5) lunes.setUTCDate(lunes.getUTCDate() + 1);
  for (const [k, en, es, orden, sem] of L) {
    const v = 'golfinger.' + k; if (hayL.includes(v)) { console.log('· ya estaba ' + v); continue; }
    const at = { defaultFormatter: 'INTEGER', referenceName: en, vendorIdentifier: v, submissionType: 'BEST_SCORE', scoreSortType: orden, scoreRangeStart: orden === 'ASC' ? '-60' : '0', scoreRangeEnd: orden === 'ASC' ? '300' : '3000' };
    if (sem) Object.assign(at, { recurrenceStartDate: lunes.toISOString().replace('.000Z', 'Z'), recurrenceDuration: 'PT168H', recurrenceRule: 'FREQ=DAILY;INTERVAL=7' });
    const d = await crea('gameCenterLeaderboards', at, G);
    for (const [locale, name] of [['en-US', en], ['es-ES', es]]) { const l = await crea('gameCenterLeaderboardLocalizations', { locale, name }, { gameCenterLeaderboard: rel('gameCenterLeaderboards', d.id) }); await sube('gameCenterLeaderboardImages', 'gameCenterLeaderboardLocalization', 'gameCenterLeaderboardLocalizations', l.id, path.join(IMG, k + '.jpg')); }
    console.log('✓ clasificación ' + v);
  }
  // logros: los trofeos del juego, leídos de index.html
  const h = fs.readFileSync(path.join(__dirname, '..', '..', 'index.html'), 'utf8'), i = h.indexOf('const TRO=['), TRO = eval(h.slice(i + 10, h.indexOf('];', i) + 1));
  const PT = { b: 15, s: 30, o: 65 }, ORO = { eag1000: 80, chalp: 80, todo: 90 };
  const hayA = (await pide('GET', `/v1/gameCenterDetails/${det.id}/gameCenterAchievements?limit=200`)).data.map(x => x.attributes.vendorIdentifier);
  const dist = (s, u) => s.replace(/\{(\d+)\}/, (_, n) => n + (u === 'en' ? ' m' : ' m'));
  for (const t of TRO) {
    if (t[4].startsWith('ev')) continue; const v = 'golfinger.t.' + t[0]; if (hayA.includes(v)) { console.log('· ya estaba ' + v); continue; }
    const a = await crea('gameCenterAchievements', { referenceName: t[2][1], vendorIdentifier: v, points: ORO[t[0]] || PT[t[1]], showBeforeEarned: true, repeatable: false }, G);
    for (const [locale, n] of [['en-US', 1], ['es-ES', 0]]) {
      const q = dist(t[3][n], n ? 'en' : 'es'), l = await crea('gameCenterAchievementLocalizations', { locale, name: t[2][n], beforeEarnedDescription: q, afterEarnedDescription: q }, { gameCenterAchievement: rel('gameCenterAchievements', a.id) });
      await sube('gameCenterAchievementImages', 'gameCenterAchievementLocalization', 'gameCenterAchievementLocalizations', l.id, path.join(IMG, t[0] + '.jpg'));
    }
    console.log('✓ logro ' + v);
  }
}

async function evento() {
  const E = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'evento', 'evento.json'), 'utf8'));
  const hay = (await pide('GET', `/v1/apps/${APP}/appEvents?limit=50`)).data; if (hay.some(x => x.attributes.referenceName === E.referencia)) { console.log('· ya estaba el evento'); return; }
  const terr = (await pide('GET', '/v1/territories?limit=200')).data.map(x => x.id);
  const ev = await crea('appEvents', { referenceName: E.referencia, badge: E.tipo, deepLink: E.enlace, purchaseRequirement: 'NO_COST_ASSOCIATED', primaryLocale: 'en-US', priority: 'NORMAL', purpose: 'APPROPRIATE_FOR_ALL_USERS', territorySchedules: [{ territories: terr, publishStart: E.anuncio, eventStart: E.empieza, eventEnd: E.acaba }] }, { app: rel('apps', APP) });
  const ya = (await pide('GET', `/v1/appEvents/${ev.id}/localizations`)).data;
  for (const [locale, t] of Object.entries(E.textos)) {
    const at = { name: t[0], shortDescription: t[1], longDescription: t[2] }, y = ya.find(x => x.attributes.locale === locale);
    const l = y ? (await pide('PATCH', '/v1/appEventLocalizations/' + y.id, { type: 'appEventLocalizations', id: y.id, attributes: at })).data : await crea('appEventLocalizations', { locale, ...at }, { appEvent: rel('appEvents', ev.id) });
    for (const [f, appEventAssetType] of [['tarjeta.jpg', 'EVENT_CARD'], ['detalle.jpg', 'EVENT_DETAILS_PAGE']]) await sube('appEventScreenshots', 'appEventLocalization', 'appEventLocalizations', l.id, path.join(__dirname, '..', 'evento', f), { appEventAssetType });
  }
  console.log('✓ evento en borrador: ' + E.referencia);
}
// asigna a la versión la última compilación, activa Game Center en ella y enseña cómo está todo
async function version() {
  const v = (await pide('GET', `/v1/apps/${APP}/appStoreVersions?filter[platform]=IOS&limit=5`)).data.find(x => /PREPARE|REJECTED|DEVELOPER/.test(x.attributes.appVersionState || x.attributes.appStoreState)); if (!v) throw new Error('no hay versión en preparación');
  const b = (await pide('GET', `/v1/builds?filter[app]=${APP}&filter[preReleaseVersion.version]=${v.attributes.versionString}&sort=-uploadedDate&limit=5`)).data; b.forEach(x => console.log('· compilación', x.attributes.version, x.attributes.processingState));
  const u = b.find(x => x.attributes.processingState === 'VALID');
  if (u) { await pide('PATCH', `/v1/appStoreVersions/${v.id}/relationships/build`, { type: 'builds', id: u.id }); console.log('✓ versión', v.attributes.versionString, 'con la compilación', u.attributes.version); }
  try { const g = (await pide('GET', `/v1/appStoreVersions/${v.id}/gameCenterAppVersion`, null, 1)).data; if (!g) throw 0; if (!g.attributes.enabled) await pide('PATCH', '/v1/gameCenterAppVersions/' + g.id, { type: 'gameCenterAppVersions', id: g.id, attributes: { enabled: true } }); } catch (e) { await crea('gameCenterAppVersions', undefined, { appStoreVersion: rel('appStoreVersions', v.id) }); }
  console.log('✓ Game Center activado en la versión');
  for (const l of (await pide('GET', `/v1/appStoreVersions/${v.id}/appStoreVersionLocalizations`)).data) {
    for (const [r, t] of [['appScreenshotSets', 'appScreenshots'], ['appPreviewSets', 'appPreviews']]) for (const q of (await pide('GET', `/v1/appStoreVersionLocalizations/${l.id}/${r}`)).data) {
      const f = (await pide('GET', `/v1/${r}/${q.id}/${t}`)).data; console.log('·', l.attributes.locale, q.attributes.screenshotDisplayType || 'vídeo ' + q.attributes.previewType, f.length, [...new Set(f.map(x => (x.attributes.assetDeliveryState || x.attributes.videoDeliveryState || {}).state))].join(','));
    }
  }
  const det = (await pide('GET', `/v1/apps/${APP}/gameCenterDetail`)).data;
  for (const k of ['gameCenterLeaderboards', 'gameCenterAchievements']) console.log('·', k, (await pide('GET', `/v1/gameCenterDetails/${det.id}/${k}?limit=200`)).data.length);
  for (const e of (await pide('GET', `/v1/apps/${APP}/appEvents`)).data) console.log('· evento', e.attributes.referenceName, e.attributes.eventState);
  console.log('· estado de la versión:', v.attributes.appVersionState || v.attributes.appStoreState);
}
// mete en un BORRADOR de envío la versión, Game Center y el evento. No lo envía: eso es «Enviar a revisión» en App Store Connect
async function borrador() {
  const v = (await pide('GET', `/v1/apps/${APP}/appStoreVersions?filter[platform]=IOS&limit=5`)).data.find(x => /PREPARE|READY_FOR_REVIEW|REJECTED/.test(x.attributes.appVersionState || x.attributes.appStoreState)); if (!v) throw new Error('no hay versión en preparación');
  const R = (await pide('GET', `/v1/reviewSubmissions?filter[app]=${APP}&filter[platform]=IOS&limit=20`)).data; R.forEach(x => console.log('· envío', x.id, x.attributes.state));
  const r = R.find(x => x.attributes.state === 'READY_FOR_REVIEW') || await crea('reviewSubmissions', { platform: 'IOS' }, { app: rel('apps', APP) });
  const mete = async (n, k, tipo, id) => { try { await pide('POST', '/v1/reviewSubmissionItems', { type: 'reviewSubmissionItems', relationships: { reviewSubmission: rel('reviewSubmissions', r.id), [k]: rel(tipo, id) } }, 1); console.log('✓ en el borrador: ' + n); return 1; } catch (e) { console.log('✗ ' + n + ': ' + e.message.slice(0, 3000)); return 0; } };
  await mete('versión ' + v.attributes.versionString, 'appStoreVersion', 'appStoreVersions', v.id);
  const det = (await pide('GET', `/v1/apps/${APP}/gameCenterDetail`)).data;
  for (const [k, uno] of [['gameCenterLeaderboards', 'gameCenterLeaderboardVersion'], ['gameCenterAchievements', 'gameCenterAchievementVersion']])
    for (const a of (await pide('GET', `/v1/gameCenterDetails/${det.id}/${k}?limit=200`)).data) { const q = (await pide('GET', `/v2/${k}/${a.id}/versions`)).data[0]; await mete(a.attributes.referenceName, uno, uno + 's', q.id); }
  for (const e of (await pide('GET', `/v1/apps/${APP}/appEvents`)).data) if (e.attributes.eventState === 'DRAFT') await mete('evento ' + e.attributes.referenceName, 'appEvent', 'appEvents', e.id);
  const f = (await pide('GET', '/v1/reviewSubmissions/' + r.id)).data, n = (await pide('GET', `/v1/reviewSubmissions/${r.id}/items?limit=200`)).data.length;
  console.log('· borrador:', n, 'piezas, estado', f.attributes.state, '| enviado:', f.attributes.submittedDate || 'no');
}
({ gamecenter, evento, version, borrador })[process.argv[2]]().catch(e => { console.error(e.message); process.exit(1); });
