from hl import *
import re,os
R='/home/claude/golfinger/'
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#8fd8f5"/><path d="M0 352C130 290 360 290 512 340V512H0z" fill="#63c04a" stroke="#16324a" stroke-width="18"/><ellipse cx="318" cy="392" rx="54" ry="17" fill="#16324a"/><path d="M318 392V96" stroke="#16324a" stroke-width="40" stroke-linecap="round"/><path d="M318 392V96" stroke="#fffdf6" stroke-width="14" stroke-linecap="round"/><path d="M312 92 130 152 312 220z" fill="#ff5a3c" stroke="#16324a" stroke-width="18" stroke-linejoin="round"/><circle cx="168" cy="382" r="62" fill="#fffdf6" stroke="#16324a" stroke-width="18"/><g fill="#c9d8e2"><circle cx="150" cy="360" r="8"/><circle cx="184" cy="364" r="8"/><circle cx="146" cy="394" r="8"/><circle cx="180" cy="400" r="8"/></g></svg>'''
open(R+'icon.svg','w').write(svg)
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for n,z in (('icon-512.png',512),('apple-touch-icon.png',180),('icon-192.png',192)):
        pg=b.new_page(viewport=dict(width=z,height=z));pg.set_content(f'<style>body{{margin:0}}svg{{width:{z}px;height:{z}px;display:block}}</style>'+svg);pg.screenshot(path=R+n);pg.close()
    pg=mk(b,1200,630,False);adv(pg,1.2,.05);pg.add_style_tag(content='#menu .nav,#menu small,#mNow{visibility:hidden!important}');adv(pg,.1,.05);pg.wait_for_timeout(300);pg.screenshot(path='shots/og.png');Image.open('shots/og.png').convert('RGB').save(R+'preview.jpg',quality=88);b.close()
s=open('index.html').read()
m=re.search(r'<meta name="claude:search"[^>]*>\n',s);assert m
head='''<meta name="description" content="Golfinger, un juego de golf en 3D con estilo cartoon. Juega los 18 hoyos del Centro Nacional de Golf de Madrid y los nueve primeros del Real Golf de Pedreña con el dedo o el ratón.">
<meta name="theme-color" content="#8fd8f5">
<link rel="canonical" href="https://golfinger.vercel.app/">
<meta property="og:type" content="website"><meta property="og:title" content="Golfinger"><meta property="og:description" content="Golf con un dedo: el Centro Nacional y Pedreña. ¿En cuántos golpes los haces?">
<meta property="og:url" content="https://golfinger.vercel.app/"><meta property="og:image" content="https://golfinger.vercel.app/preview2.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="manifest" href="manifest.webmanifest">
'''
s=s.replace(m[0],head,1);s=s.replace('<claude-share></claude-share>','',1);assert s.count('en Golfinger. ¿Me ganas?`')==1;s=s.replace('en Golfinger. ¿Me ganas?`','en Golfinger. ¿Me ganas? https://golfinger.vercel.app`');open(R+'index.html','w').write(s)
open(R+'manifest.webmanifest','w').write('''{
  "name": "Golfinger",
  "short_name": "Golfinger",
  "lang": "es",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#8fd8f5",
  "theme_color": "#8fd8f5",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
''')
open(R+'README.md','w').write('''# Golfinger

Se juega en https://golfinger.vercel.app

Juego de golf en 3D para el navegador, con estilo cartoon. Se lleva el palo atrás y se barre a través de la bola, con el dedo o con el ratón.

- Los 18 hoyos del Centro Nacional de Golf de Madrid y los nueve primeros del Real Golf de Pedreña, sueltos o seguidos con tarjeta para compartir.
- Práctica de campo, chip y putt.
- Viento por vuelta, spin, impacto en la cara del palo, chuletas y piques.
- Equipo a elegir: 3 tipos de maderas y de hierros, 2 de wedges y 2 de putter, cada uno con su física, y ropa personalizable.
- Competir: grupos con partidas a stroke, match o Ryder, individuales o por parejas, con viento y dificultad a elegir; tabla mundial y duelos por enlace. Mismo viento y mismas banderas para todos, y los golpes de los demás después de cada golpe.

## Cómo está hecho

Todo el juego está en `index.html`: física, terreno, tipografías y música. No hay que compilar nada. Solo carga three.js desde jsDelivr.

Para probarlo en local:

```
python3 -m http.server 8000
```

y abre `http://localhost:8000`.

## Créditos

- Relieve y contornos a partir de MDT05 y PNOA, CC BY 4.0 scne.es.
- Tipografías Lilita One y Nunito, licencia SIL OFL 1.1.
- three.js, licencia MIT.
- Música: Nokie Golf Song, Tiger on the Woods (crashed), Roque Rage y Mickelson touching your Daughter.
''')
print(errs)
