# Herramientas de Golfinger

Scripts con los que se construye y prueba el juego. Documentación: `../docs/CAMPOS.md` (creación de campos) y `../docs/FISICAS.md` (físicas y swing).

- `patches/`: parches en Python (`patchNN.py`) que parten de una copia versionada del HTML (`vNN.html`) y escriben `index.html`. Cada uno falla si el texto que busca no aparece exactamente una vez. El último es el del número más alto; en `patches/pendiente/` está lo que espera un visto bueno.
- `pedrena/`: pipeline de Pedreña (descarga IGN, OpenStreetMap, construcción de teselas y hoyos).
- `pebble/`: Pebble Beach (LiDAR del USGS, NAIP y OpenStreetMap; ver `../docs/CAMPOS.md`, punto 13).
- `pares3/`: los 18 pares 3 más famosos (OpenStreetMap y modelos de terreno de cada país; ver `../docs/CAMPOS.md`, punto 14).
- `nacional/`, `g19/`: scripts del Centro Nacional y utilidades de descarga (`get.py`).
- `tests/`: pruebas con Playwright (render de hoyos, rondas automáticas, formatos de grupo, base de datos).
- `ingles.js`: `node tools/ingles.js index.html` enseña los textos que siguen en español con el juego en inglés.
- `publish.py` (+ `head.html`): publica `index.html` añadiendo las etiquetas de cabecera. Es idempotente y no toca el README. **Úsalo en lugar de `web.py`.**
- `web.py`: regenera iconos, manifest y README (sobrescribe el README: no lo uses salvo que quieras regenerarlos).
- `hl.py`: utilidades comunes de las pruebas (lanza el navegador, carga las teselas).
- `data/`: datos pequeños ya generados (`hoyosP.json`, metadatos de teselas, elementos de OpenStreetMap).

## Avisos

- Las rutas están escritas para la carpeta de trabajo original (`/home/claude/golf` y `/home/claude/golfinger`). Hay que adaptarlas a tu máquina.
- Faltan los datos pesados (ortofotos, MDT, LiDAR, copias `vNN.html`): se regeneran con `pedrena/get2.py` y las URLs del IGN descritas en `CAMPOS.md`.
- `hl.py` abre `http://127.0.0.1:8765/index.html` (sirve la carpeta con `python3 -m http.server 8765`). Con `GOLF_URL=https://golfinger.vercel.app/` prueba la web publicada.
- La clave de Supabase que aparece en algunas pruebas es la publicable (la misma que usa el juego). No hay claves secretas en el repo.
