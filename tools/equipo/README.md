# Modelos del equipo por marcas (RING, FingerMade, Feetleist)

De aquí salen `equipo/{ring,finger,feet}.bin` y `.webp`, que usa `equipo/nuevo.js`. Se trabaja en una copia fuera del repo: las mallas intermedias pesan unos 240 MB.

1. `planta.py`, `hierros3.py`, `maderas2.py`, `putters2.py`: hacen cada cabeza de una pieza (sólido implícito, marching cubes y suavizado) y la dejan en `m/`. Necesitan numpy, scipy y scikit-image.
2. `python3 -m http.server 8765` una carpeta por encima, con three.js en `../node_modules/three`, y `python3 exporta2.py`: dibuja los logos, ranuras y números (están en `marcas.js`) y los deja en `bj/`.
3. `python3 arma.py [ring|finger|feet]`: dobla el cuello hacia las manos del jugador, aligera las mallas a unos 6.000 triángulos, recorta los dibujos y lo escribe todo en `sal/`. Copiar a `equipo/` y subir `VER` en `nuevo.js`.

El loft de cada hierro y wedge se saca del mismo modelo al cargarlo (`mod` de cada palo en `CAT`, en `nuevo.js`). Los números que se pueden pintar están en `VAR`, en `arma.py`: hierros 2 a 9, wedges de 46 a 60 y maderas 3, 5, 7, 3H y 4H. Logos y diseños son propios; las fotos de referencia no están en el repo. Las letras son de Google Fonts, con licencia OFL.

`novedad.html` monta la imagen de la ventana «Equipo nuevo» (`equipo/novedad.webp`) con una foto de cada driver y los logos. Las fotos se sacan de los modelos del juego y no están en el repo.
