# Herramientas de Golfinger

Scripts con los que se construye y prueba el juego. Documentación: `../docs/CAMPOS.md` (creación de campos) y `../docs/FISICAS.md` (físicas y swing).

- `patches/`: parches en Python (`patchNN.py`) que parten de una copia versionada del HTML (`vNN.html`) y escriben `index.html`. Cada uno falla si el texto que busca no aparece exactamente una vez. El último es `patch38.py`.
- `pedrena/`: pipeline de Pedreña (descarga IGN, OpenStreetMap, construcción de teselas y hoyos).
- `nacional/`, `g19/`: scripts del Centro Nacional y utilidades de descarga (`get.py`).
- `tests/`: pruebas con Playwright (render de hoyos, rondas automáticas, formatos de grupo, base de datos).
- `web.py`: genera el sitio (iconos, metadatos) a partir de `index.html`.
- `hl.py`: utilidades comunes de las pruebas (lanza el navegador, carga las teselas).
- `data/`: datos pequeños ya generados (`hoyosP.json`, metadatos de teselas, elementos de OpenStreetMap).

## Avisos

- Las rutas están escritas para la carpeta de trabajo original (`/home/claude/golf` y `/home/claude/golfinger`). Hay que adaptarlas a tu máquina.
- Faltan los datos pesados (ortofotos, MDT, LiDAR, copias `vNN.html`): se regeneran con `pedrena/get2.py` y las URLs del IGN descritas en `CAMPOS.md`.
- `hl.py` abre `https://golfinger.vercel.app/` salvo que haya un servidor local; para probar cambios sin publicar, sirve la carpeta con `python3 -m http.server 8765` y apunta las pruebas a esa dirección.
- La clave de Supabase que aparece en algunas pruebas es la publicable (la misma que usa el juego). No hay claves secretas en el repo.
