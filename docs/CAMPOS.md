# Golfinger · Cómo se crea un campo nuevo

Este es el flujo de trabajo que se siguió para Pedreña (18 hoyos), con las lecciones aprendidas. El Centro Nacional se montó antes con un procedimiento parecido (también con ortofoto y relieve del IGN), pero este documento describe solo el de Pedreña, que es el que está completo en los scripts. Los scripts mencionados viven en `ref/pd/` (Pedreña) y `ref/g19/` (utilidades de descarga heredadas del Nacional) en la carpeta de trabajo de Claude; **no están en el repo de GitHub**, que solo contiene el `index.html` final. Para codesarrollar hay que copiarlos al repo (por ejemplo a `tools/`).

## 0. Visión general

```
1. Datos de España (IGN)   → ortofoto PNOA + relieve MDT05 + LiDAR PNOA (vegetación)
2. Datos de OpenStreetMap  → recorrido de cada hoyo, greens, tees, búnkeres, calles, agua, vías…
3. Tarjeta oficial del club → par, hándicap, nombres y distancias por barras
4. Script de construcción   → fusiona todo en una «tesela» (campoX.json): rejilla de 1 m
5. Script de hoyos          → tees, línea de juego, cámara de vuelo → hoyosP.json
6. Parche en el juego       → HOLES, CO, menús, Competir, mundial, handicap
7. Base de datos Supabase   → migración con los nuevos hoyos, campos y valoración
8. Pruebas                  → render de hoyos, rondas automáticas, ronda completa por la interfaz
9. Publicación              → web.py → commit → push a main → Vercel
```

## 1. Qué es un «campo» dentro del juego

- Un campo se divide en **teselas** (tiles): zonas rectangulares del mapa con su propia rejilla. Las teselas del Nacional son `A, B, C, D, E`; las de Pedreña son `P` (hoyos 1–7), `Q` (8–9) y `R` (10–18).
- Cada tesela es un `<script type="application/json" id="campoX">` dentro de `index.html`. Se carga con `loadTile(k)` y se descomprime con `Golf.course(d, raw)`.
- **Claves de hoyo**: Centro Nacional 1–18; Pedreña 101–118 (`hn(n) = n>100 ? n-100 : n` para mostrar). Si añades un campo nuevo, reserva otro bloque (por ejemplo 201–218).
- **Códigos de recorrido**: `a` = hoyos 1–9, `b` = 10–18, `c` = los 18 (Nacional); `p`, `q`, `r` son lo mismo en Pedreña. En el cliente: mapa `CO`, `PED(c)`, `CMAP(campo, recorrido)`, `donde(c)`, `CP.cm` (campo), `CP.wm` (campo de la tabla mundial).
- Un campo nuevo pide: teselas, claves de hoyo, códigos de recorrido, entradas en `CO`, y cambios en el menú, en Competir (filas Campo / Recorrido), en la tabla mundial, en «Nueva partida» y en las restricciones de la base de datos.

## 2. Datos de partida

### 2.1 Coordenadas
Todo se trabaja en **ETRS89 / UTM 30N (EPSG:25830)**, en metros, con un **origen** fijo por campo. Para Pedreña: `E0 = 437900`, `N0 = 4809900`. En las teselas, `X` crece hacia el este y `F` hacia el norte, relativos al origen (`get2.py` y `build_p.py`).

### 2.2 Ortofoto PNOA
Se descarga por WMS del IGN a 4 píxeles por metro para cada tesela (`get2.py`, función `ortho` de `g19/get.py`). Sirve para **comprobar a ojo** todo lo que sale de OSM y para detectar lo que OSM no tiene (arena, zonas oscuras de árboles, tejados).

### 2.3 Relieve (MDT05)
Cobertura WCS del IGN `Elevacion25830_5` (rejilla de 5 m), guardada como `z.asc`. En `build_p.py` se interpola con `cv2.remap` (bicúbica) para obtener altura en cada metro.

### 2.4 LiDAR de vegetación
WMS `https://wms-mapa-lidar.idee.es/lidar`, capa `EL.GridCoverage`, a 2 px/m. Se resta el terreno para obtener el **dosel** (altura de copas), guardado como `vegP.npy`, `vegQ.npy`, `vegR.npy`. De aquí salen los árboles: es lo que hizo que los pinos de Pedreña tengan su tamaño real.

### 2.5 OpenStreetMap
`osm2.py` descarga y `feat2.json` guarda los elementos del campo con su tipo (`kind`): `hole` (recorrido de cada hoyo, con `ref` = número), `green`, `tee`, `bunker`, `fairway`, `water`, `road`, `building`, `course`. Es la fuente de formas, pero **no es fiable al 100 %**: hay calles sin mapear (la del hoyo 13 de Pedreña se dibujó a mano como una franja de 30 m), búnkeres de más y tees imprecisos.

### 2.6 Tarjeta oficial del club
De la web del club: par, hándicap, nombre de cada hoyo y distancias por barras. En `holes_p.py`/`build_p.py` están como diccionarios `PAR`, `HCP`, `NAME`, `CARD`. Si el club no tiene barras negras (Pedreña no las tiene), las **negras juegan desde las blancas** (la tabla mundial exige negras).

## 3. Construir la tesela (`build_p.py <tile>`)

Se ejecuta una vez por tesela (`python3 build_p.py P`, `Q`, `R`). Para cada una:

1. **Superficies** (capas binarias a 1 m): calle (`fairway`), green, tee, búnker, agua, camino, límite del campo (`inb`) y zona especial interna (`in16`, solo hoyo 16 del Nacional).
   - Se dibujan a partir de OSM con splines Catmull-Rom (`spl`, `fill`, `line`).
   - Se **corrigen sobre la foto**: búnkeres detectados de más se filtran por forma y área; la arena que no está en OSM se detecta por color (claro y poco saturado dentro del campo).
2. **Distancias con signo**: cada capa pasa a un mapa de distancia al borde (positivo dentro), suavizado, codificado en décimas de metro con offset 128 y **codificación diferencial**. Estas 8 capas son las que lee `Golf.course`.
3. **Relieve** (`height`, `shape`, `flat`): se parte del MDT05 y se **suaviza o aplana** donde hace falta: greens con pendiente limitada, tees planos, búnkeres hundidos, orillas del agua. Se guarda como enteros de 16 bits ×0,002 m, también diferenciales en ambos ejes.
4. **Árboles** (`blobs`): copas del LiDAR más zonas oscuras de la foto. En Pedreña se guardan como `[X, F, tamaño, 1]`; el 4.º valor marca los árboles «grandes». En el cliente, ~68 % se dibujan como **pinos** (tronco + 3 copas planas) y el resto como frondosas verdes oscuras.
5. **Casas**: tejados rojos de la foto fuera del campo.
6. **Salidas (tees)**: para cada hoyo y cada barra, se coloca el tee **sobre la línea del hoyo a la distancia de la tarjeta**. Si ese punto cae en árboles, fuera de límites, en un green o en un búnker (`ok(q)`), se empuja hacia delante hasta un sitio válido. Por eso algunas distancias del juego quedan por debajo de la tarjeta.
7. **Salidas del script**: `campoX.json` (la tesela), `qX.npz` (capas intermedias), `metaX.json` (tees, centros de green, distancias reales) y `ovX.jpg` (superposición para revisar a ojo).

### Revisión visual obligatoria
Abre `ovX.jpg` y mira **cada hoyo**: ¿el green está donde la foto muestra el green?, ¿los búnkeres son búnkeres?, ¿el agua es agua?, ¿el tee está en un tee? Se hicieron varias rondas de corrección tras esta revisión (búnkeres falsos, tees sobre árboles, hoyo 14 con terreno brusco).

## 4. Definir los hoyos (`holes_p.py`)

Genera `hoyosP.json` con una entrada por hoyo (clave 101–118):

- `tile`, `par`, `hcp`, `name`, `txt` (descripción de una o dos frases), `card` (distancias de la tarjeta), `tees` (cuatro posiciones: rojas, amarillas, blancas, negras), `gc` (centro del green).
- `CL`: puntos de la **línea de juego**: se recorre el hoyo cada 20 m (desde 40 m del tee hasta 35 m antes del green) y cada punto se recoloca sobre el tramo de calle más cercano.
- `fly`: puntos de la **cámara de presentación** (sobrevuelo) con su altura: desde detrás del tee hasta pasado el green.
- `T`: duración del sobrevuelo (8,5 s en par 3, 12 s en par 4, 13,5 s en par 5, según `T_` en `holes_p.py`).

## 5. Integrar en el juego (parche sobre `index.html`)

Se trabaja con **parches en Python que parten de una copia versionada del HTML** (`vNN.html`) y escriben `index.html`, para poder rehacer el resultado desde cero. El de Pedreña 10–18 fue `patch37.py`. Cada parche usa una función `rep(a, b)` que **falla si el texto buscado no aparece exactamente una vez**.

Un campo nuevo exige:

1. Insertar la tesela (`<script type="application/json" id="campoX">`) y añadir su clave a la lista de carga (`hl.py` y la función `loadTile`).
2. Insertar los hoyos en `HOLES` desde `hoyosP.json`, con `tile` correcto.
3. Añadir las entradas de recorrido a `CO` (`hs`, `k`, `n`, `l`) y ajustar `PED`, `CMAP`, `hn`, `donde`, `parC`, `chipsH`.
4. Menús: selector de campo (`#cv`), botones 1–9 / 10–18 / Los 18 / hoyo suelto.
5. Competir: filas Campo y Recorrido en filtros, en «Nueva partida» (`newMatch`) y en el filtro de la tabla mundial (`filtW`).
6. Tarjeta final y textos que dependan del campo (`pillT`, puntuación `score`/`parOf` con `CMAP`).
7. Estilo del campo: árboles, color de hierba, fondo (colinas, globo, niebla) en `setZone`.

## 6. Base de datos (Supabase, proyecto `drift-rush`, esquema `golf`)

Migración con `apply_migration`:

- Ampliar las restricciones de `hole` (1–18 y 101–118) y `course` (`a,b,c,p,q,r`) en `scores`, `rounds`, `matches`, `hstats`, etc.
- Insertar en `golf.hole_info` el par y hándicap de cada hoyo nuevo.
- Insertar en `golf.tees` el **Course Rating y Slope** por barras (Pedreña: amarillas 70,1/143, blancas 71,4/145; rojas 66,5/124 estimado). Los valores del Nacional son estimados. Estos datos alimentan el hándicap WHS.
- Funciones que dependen del campo: `golf_board` (tabla mundial: solo campos enteros desde negras), `golf_hole`, `golf.net_sc`, `golf.hcp_hist`, `golf.stats`. Si un campo nuevo cambia el criterio de «campo entero», hay que tocarlas.
- Las funciones públicas `golf_*` son `SECURITY DEFINER` con permiso para `anon`; el esquema `golf` es privado. **No tocar las tablas de Drift Rush ni PalomApp** que viven en el mismo proyecto.

## 7. Pruebas (`/home/claude/golf/*.py`, con Playwright)

| Prueba | Qué hace |
|---|---|
| `node --check` del script principal | Sintaxis tras cada parche. |
| `hl.py` + `p1.py <hoyos> <etiqueta>` | Carga las teselas y renderiza intro, tee y green de cada hoyo. Sin errores en consola. |
| `n7.py <hoyos>` | Rondas automáticas: la bola debe completar los hoyos con 2–6 golpes razonables. |
| `n19.py` / `n25.py` | Ronda completa por la interfaz hasta la tarjeta (`n25` = 18 hoyos). Se lanzan **en segundo plano**: tardan más de 120 s. |
| `/tmp/pr_t.py` (ejemplo) | Prueba de base de datos con jugadores falsos: ronda, tabla mundial, `match_new` con el campo nuevo. Después se borran los jugadores de prueba con `golf_forget` y las partidas de prueba. |
| `g5.py`, `mc_t.py`, `fr_t.py` | Formatos de grupo (Ryder, match, stroke), tarjetas de estado y flujo de amigos. |

Criterio de aceptación: todos los hoyos se ven, se pueden jugar de tee a hoyo, la tarjeta final suma y el par total es el de la tarjeta del club (Pedreña: 35 + 35 = 70).

## 8. Publicación

```bash
cd /home/claude/golf
python3 web.py                      # convierte index.html en el sitio (../golfinger)
cd ../golfinger
git add -A && git commit -m "…" && git push origin main
```

Vercel despliega solo cada push a `main` (proyecto `golfinger`). **Comprueba el despliegue**: a veces tarda en arrancar. Una verificación fiable es descargar la web y buscar una cadena que solo exista en la versión nueva (¡no una que ya existiera!). Si no sale, un commit vacío fuerza el redespliegue.

## 9. Lecciones aprendidas (trampas conocidas)

- **OSM miente**: calles sin dibujar, búnkeres de más, tees descolocados. Revisar siempre sobre la ortofoto.
- **Los árboles de la foto no bastan**: en Pedreña la foto daba árboles pequeños y claros. El LiDAR dio el tamaño real (pinos de 15–20 m con copa plana).
- **La distancia de tarjeta no siempre cabe**: si por detrás del tee hay árboles, casas o fuera de límites, el tee se adelanta. Documentar las diferencias.
- **Mismo par total que el club**: comprobar la suma 35 + 35 (o la que sea) antes de publicar.
- **No usar `clipPath` con ids repetidos** en los emblemas SVG: en móvil, copias ocultas en la página rompían el recorte. Dibujar con geometría directa.
- **Los iconos o textos de campo se repiten en varios sitios** (menú, Competir, mundial, nueva partida, tarjeta): busca todas las apariciones al cambiar nombres.
- **Pruebas largas en segundo plano** y servidor local (`python3 -m http.server 8765`) que muere entre turnos: relanzarlo antes de probar.
- **Rendimiento**: el archivo ya pesa unos 5 MB y cada tesela nueva lo aumenta. Medir el tiempo de carga en móvil antes de añadir más campos.

## 10. Lista de comprobación para un campo nuevo

- [ ] Origen UTM y recuadros de teselas definidos
- [ ] Ortofoto, MDT05 y LiDAR descargados
- [ ] OSM descargado y filtrado; huecos dibujados a mano
- [ ] Tarjeta oficial (par, hándicap, nombres, distancias, barras disponibles)
- [ ] `build` de cada tesela y revisión de `ov*.jpg` hoyo a hoyo
- [ ] `holes` con tees, línea de juego y sobrevuelo
- [ ] Parche del juego (HOLES, CO, menús, Competir, mundial, nueva partida)
- [ ] Migración de base de datos (restricciones, `hole_info`, `tees` con CR/Slope)
- [ ] Pruebas de render, rondas automáticas, ronda completa y base de datos
- [ ] Publicar y verificar con una cadena exclusiva de la versión nueva

## 11. Valderrama (secreto, hoyos 201–218)

- Se abre con 3 toques en la esquina superior derecha de Ajustes. Sus resultados no se mandan a la base de datos y no tiene retos: para publicarlo falta la migración del punto 6 y añadirlo a los menús.
- Teselas `VV` (3–6), `VW` (1, 2, 7–9), `VX` (10, 17, 18), `VY` (11, 16) y `VZ` (12–15). Recorridos `v`, `w` y `x`.
- Scripts en `tools/valderrama/`, en este orden: `get_va.py` (foto y LiDAR), `masks.py`, `osm2.py`, `build_va.py <V|W|X|Y|Z>`, `holes_va.py`, y `tools/patches/patch71.py`.
- Ambientación en `deco.js`: árboles y matas por especie, agrupados en celdas de 90 m que solo se dibujan si se ven.
- Ojo con la altura base: la primera altura de la rejilla tiene que quedar por debajo de 65 m (enteros de 16 bits a 2 mm).


## 12. Club de Campo Villa de Madrid, Recorrido Negro (dic. 2026)

En `tools/clubdecampo/`. Mismo método que Valderrama: `get_ccv.py` (ortofoto y LiDAR), `masks.py` y `sand.py` (copas y búnkeres de la foto), `ccdata.py` (calles, greens, salidas y pianos calcados a mano), `build_cc.py <K|L|M|N>` (terreno, arroyo Pozuelo, superficies) con `veg_cc.py` (árboles por especie: encina, pino, olivo, chopo, cedro, árbol del amor), `holes_cc.py` (hoyos 301-318 y vuelo de presentación sin atravesar copas). En el juego: `deco_cc.js` (casa club de pizarra, hockey, piscina, puentes, sierra y horizonte de Madrid en sus rumbos reales) y `ui115.py` (menús), aplicados por `patch115.py`; `patch116.py` saca las teselas a `campos/cc/`. Los greens se limitan a un 6 % de pendiente (el juego rueda con 0,066). `bk.py` juega las 18 con un robot.

## 13. Pebble Beach (dic. 2026, en modo pruebas)

Hoyos 401-418, recorridos `s`, `t` y `u`, teselas `MA` a `MF`. Scripts en `tools/pebble/` (carpeta de trabajo: `pb/`), en este orden:

1. `cfg.py` (origen UTM 10N, recuadros de las teselas, nivel del mar) y `osm.xml` (API de OpenStreetMap, `map?bbox=-121.956,36.5555,-121.925,36.5760`) con `osm2.py`.
2. `ept.py CA_FEMA_Z4_B1_2018 l18.npz`: LiDAR del USGS (2018, dominio público) desde el S3 `usgs-lidar-public`, sin claves. `dtm.py` saca terreno y copas a 0,5 m.
3. `pc.py` y `foto.py`: ortofoto NAIP 2024 (USDA, dominio público) desde Planetary Computer. `lejos.py`: relieve lejano (USGS 1/3") y horizonte.
4. `mar.py` (mar, franja de costa), `pinta.py` (la foto pasada a manchas lisas: `suelo.webp`; distancia a la orilla: `costa.webp`), `alrededor.py` y `vida.py` (`alrededor.json`).
5. `tees.py` (cada barra en la salida real que cuadra con la tarjeta), `build_pb.py <A..F>` con `veg_pb.py`, `holes_pb.py` y `sonido.py` (`mar.m4a`, sintetizado).
6. `tools/patches/patch139.py`. Pruebas: `pbv.py` (vistas), `pbk.py` (robot), `pbu.py` (vuelta entera por la interfaz).

Lo que es distinto de los otros campos:

- La tesela lleva `pb:1` y una novena capa, `mar`: roca y acantilado. La bola que se para ahí es penalidad (`b.roca`); donde además hay arena es la playa, que se puede jugar o dropar (`playaBox`).
- El suelo toma el color de `suelo.webp`; alrededor de la tesela se dibuja el terreno de verdad (12 m cerca, 60 m lejos), 635 edificios y el bosque.
- `hz` es la cota del mar dentro de la tesela: en `MD` y `MF` no es 0 porque la ladera no cabía en los 16 bits.
- Los greens guardan sus caídas reales, con la inclinación contenida (máximo, un 5 a 6 %) para que la bola se pare.
- En diciembre de 2026 el servidor de imágenes del USGS daba errores 502/504: por eso la foto sale de Planetary Computer.

Pendiente antes de publicarlo: citar a OpenStreetMap (su licencia lo pide; hoy no sale en ninguna página, tampoco por los otros campos), migración de la base de datos y nombre.

## 14. Los 18 pares 3 (dic. 2026, en modo pruebas)

Hoyos 501-518, recorridos `f`, `g` y `h`, campo `y`, una tesela por hoyo (`W01` a `W18`; el 507 usa la `MC` de Pebble Beach). Interruptor `p3`. Trece de los 18 guardan su número real.

Orden (carpeta de trabajo `p3/`, copia en `tools/pares3/`):

1. `osmget.py` (contornos, API de OpenStreetMap) y `geo.py`: `marco(h)` pone la salida en (0,0) y el green hacia arriba.
2. `terr.py` y `lejos.py`: terreno cercano, lejano y horizonte. Estados Unidos, USGS a 1 y 2 m; Escocia, LiDAR nacional a 0,5 y 1 m (`ele2.py` a `ele4.py`); Banff, MRDEM a 30 m; Portrush, Turnberry, Lahinch y Legend, teselas Terrarium a 30 m.
3. `cfg.py` (colores, tarjeta y textos de cada hoyo), `hoyos.py` (lo que se retoca a mano) y `legend.py` (el hoyo 18).
4. `build_mu.py [hoyos]` con `entorno.py` y `plantas.py`; `holes_mu.py`; `pon.sh` copia las teselas y aplica `tools/patches/patch140.py`.
5. Pruebas: `p3k.py` (robot), `p3u.py` (vuelta entera por la interfaz), `p3c.py` (foto desde cualquier sitio), `p3m.py` (menús) y `p3reg.py` (los demás campos, igual que en la versión publicada).

Lo que hay que saber:

- La tesela lleva `pb:1` y `mu:<hoyo>`: aprovecha el suelo pintado y la capa `mar` de Pebble Beach. `agu` dice qué agua es (1 estanque, 2 mar, 3 lago, 0 nada) y `z0` la cota de partida (en el 18, 400 m de caída no caben en 16 bits).
- Lo propio de cada hoyo (gradas, faro, castillo, puente, barco, jirafas) está en `V[hoyo]`, en `tools/patches/p140/mundo2.js`.
- Retocado a mano porque el dato público se queda corto: Portrush, Turnberry, Lahinch, Banff, Troon y Legend. El faro de Turnberry está más cerca de lo real para que se vea con el móvil de pie.
- En el 18 la caída tiene su propio freno del aire (`b.gnd.caida`): sin él, cualquier palo volaba 500 metros. Solo se aplica en esa tesela.
- El búnker del centro del green de Riviera se juega bien con la barra que propone el juego: hay que pasar por encima o rodearlo, el putt recto acaba dentro.

Pendiente antes de publicarlo: citar a OpenStreetMap y a quien da el terreno, migración de la base de datos, Competir y nombres.

## 15. Banff Springs, nevado (ene. 2027, en modo pruebas)

Hoyos 601-618, recorrido `o`, campo `z`, teselas `NA` a `NH`. Interruptor `bf`. Es el campo del reto de Reyes: la idea es que solo se pueda jugar en el reto.

Scripts en `tools/banff/` (carpeta de trabajo `bf/`), en este orden:

1. `cfg.py` (origen UTM 11N, recuadros y hoyos de cada tesela) y `get.py` + `osm2.py`: OpenStreetMap. Trae los 18 hoyos, calles, greens, salidas y búnkeres de verdad; con `dat.py` la tarjeta cuadra con el mapa a pocos metros.
2. `sat.py`: media de varios veranos de Sentinel-2 (Copernicus), para saber dónde hay bosque y dónde roca.
3. `relieve.py`: MRDEM-30 (Recursos Naturales de Canadá). No hay LiDAR público ahí. Se quita la pendiente del río (todo el Bow queda a cota 0), las montañas suben un 25 % más y se hacen a mano las salidas altas del 4 y del 15. Las caídas de los greens también son a mano, en `CAI` de `build_bf.py`, con la descripción de cada hoyo.
4. `capas.py` (suelo pintado, orillas y roca), `build_bf.py <A..H>` con `veg_bf.py`, `alrededor.py` y `holes_bf.py`. `pon.sh` lo copia al juego y aplica `patch152.py`.
5. Pruebas: `bfv.py` (vistas), `bfc.py` (fotos libres), `bfk.py` (robot) y `bfm.py` (menús). En `bfv.py`, `HUELLA` es `PRUH`.

Lo que es distinto (`tools/patches/p152/nieve.js`): la tesela lleva `nv:1`. Montañas de verdad hasta 17 km en tres mallas, con roca en estratos, nieve en las repisas y bosque hasta su cota. La luz cambia con el hoyo (`NVM`, `nvHora`): amanecer 1-3, día 4-11, tarde 12-15, ocaso 16-17 y noche con aurora el 18. Al salir, `nvFuera` devuelve la luz de siempre. No cambia ninguna física: la nieve se juega como rough.

Reto de Reyes: el campo se juega del 2 al 6 de enero solo con tres palos y el putter; reglas y código en `CLAUDE.md` y `tools/patches/p152/reto.js`.
