# Golfinger

- patch53: menú Jugar nuevo (campos, 18/9/un hoyo), El reto imposible, botones en el vuelo y ajustes del Range.

Se juega en https://golfinger.vercel.app

Juego de golf en 3D para el navegador, con estilo cartoon. Se lleva el palo atrás y se barre a través de la bola, con el dedo o con el ratón.

- Los 18 hoyos del Centro Nacional de Golf de Madrid y los nueve primeros del Real Golf de Pedreña, sueltos o seguidos con tarjeta para compartir.
- Práctica: range con greens de verdad, dianas, aros y gongs, aparato con los datos de cada golpe y vista desde arriba; chip eligiendo el sitio (calle, rough o búnker) y putt.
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

## Desarrollo en equipo

Guía de colaboración: [`docs/COLABORACION.md`](docs/COLABORACION.md). Físicas y swing: [`docs/FISICAS.md`](docs/FISICAS.md). Creación de campos: [`docs/CAMPOS.md`](docs/CAMPOS.md). Estructura de la base de datos: [`supabase/`](supabase/).

## Créditos

- Relieve y contornos a partir de MDT05 y PNOA, CC BY 4.0 scne.es.
- Tipografías Lilita One y Nunito, licencia SIL OFL 1.1.
- three.js, licencia MIT.
- Música: Nokie Golf Song, Tiger on the Woods (crashed), Roque Rage y Mickelson touching your Daughter.

- Range: bosque al fondo; si la bola llega a los árboles, te expulsa elBokeron. Ajuste «Cámara en el vuelo» para ver la bola desde el jugador con estela.
