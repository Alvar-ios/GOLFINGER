# Balance de los palos con golpes de verdad

Simula vueltas en los hoyos reales con jugadores que fallan como los de verdad y dice cuántos golpes por vuelta gana o pierde cada palo.

- `fit.js`, `sg.py`, `clas.py`, `disp.py`: de los recorridos guardados (`golf.replays`, exportados solo de lectura y sin nombres) sacan cómo salió cada bola y cuántos golpes se tardan desde cada sitio (`E.json`).
- `modelo.js`: tipos de jugador ajustados a esos golpes (`jug.json` y `jugX.json`: de principiantes a los mejores, en swing Normal y Real).
- `campo.js`, `mapa.js`, `sim.js`, `fam.js`, `pt.js`: un golpe en un hoyo, y las pruebas de driver, hierros, wedges y putter.
- `node todo.js arcade,experto salida.txt`: compara los palos de `final.json` en todas las salidas y todos los golpes a green guardados. Tarda unos minutos. Con menos de cien salidas el resultado del driver baila medio golpe: no fiarse.
- `node largo.js`: distancia, altura y rodada de los palos largos, para que no haya dos iguales.
- `node calfit.js`: compara lo que diría el fitting con las vueltas simuladas, por tipo de jugador.
- `node bolas.js normal,realM 10 24`: golpes por vuelta de cada bola frente a la de siempre (los números, en un `bolas.json` con los de `equipo/bolas.js`). En `campo.js`, el viento va multiplicado por `G.BL.wd`.

Hacen falta `phys.js` (el bloque `<script id="phys">` del juego, con `module.exports=Golf`), las teselas en `tl/` y los golpes exportados (`sh.json`), que no se guardan en el repo.
