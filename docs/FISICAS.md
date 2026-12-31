# Golfinger · Físicas, swing y contacto

Todo lo que decide adónde va la bola vive en un bloque de JavaScript autocontenido, `<script id="phys">`, que define el objeto global `Golf`. No depende del navegador: se puede ejecutar en Node para probar. La interpretación del dedo (el swing) vive en el script principal, en las funciones `hit`, `cross`, `rhythm`, `faceHigh` y `lieFx`.

Resumen del recorrido de un golpe:

```
dedo (gesto) → bs, sp, path, strike, lr → Golf.shot / Golf.short
            → Golf.high (altura en la cara) → Golf.place (bola adelantada/atrasada)
            → Golf.contact (lie: rough, arena…) → Golf.launch (bola con v, ángulo, spin, eje)
            → Golf.step a 240 Hz: vuelo → bote → rodadura → hoyo
```

## 1. Convenciones

- Unidades: metros, segundos, radianes por segundo (el spin se guarda en rpm hasta crear la bola).
- Ejes de la bola: `[f, u, r]` = hacia el objetivo, arriba, a la derecha del objetivo. El producto vectorial cumple `f×u=r`, `u×r=f`, `r×f=u`.
- Constantes: radio de la bola `R = 0,02135 m`, masa `M = 0,0459 kg`, gravedad `G = 9,81`, densidad del aire 1,2 kg/m³. `K = ½·1,2·π·R²/M` es el factor aerodinámico.
- Distancias de palo en yardas (`YD = 0,9144`), velocidades mostradas en mph (`MPH = 2,23694`).
- El tiempo se integra a **1/240 s** por paso (`Golf.run` llama a `step` hasta 12.000 pasos, 50 s).

## 2. Los palos (`CLUBS`)

Cada palo tiene un carry de referencia (el golpe perfecto), un ángulo de salida `la` (grados), un spin `spin` (rpm) y una «palanca» `sl` que decide cuánto curva.

| Palo | Carry (yd) | Salida (°) | Spin (rpm) | `sl` |
|---|---|---|---|---|
| Driver (en tee) | 228 | 13,2 | 2800 | 13 |
| Madera 3 | 208 | 12,6 | 3800 | 15 |
| Híbrido | 186 | 13,6 | 4800 | 18 |
| Hierro 5 | 166 | 14,8 | 6000 | 21 |
| Hierro 7 | 146 | 18,2 | 7600 | 26 |
| Hierro 8 | 134 | 20,8 | 8500 | 29 |
| Hierro 9 | 121 | 23,8 | 9200 | 33 |
| Pitching | 104 | 27,5 | 9700 | 37 |
| Sand | 60 | 35 | 9600 | 44 |
| Putter | — | 0 | 0 | 4 |

Driver y Sand son los del juego de referencia; el resto está interpolado.

**Velocidad máxima de bola (`vmax`)**: no se escribe a mano. Para cada palo se resuelve por bisección (26 iteraciones, entre 10 y 95 m/s) la velocidad que hace que el golpe perfecto (centro de cara, trayectoria recta, sin viento, calle llana) vuele exactamente el carry de la tabla. El putter usa `vmax = 6,2 m/s`.

### Material (`GEAR`)
Cada familia tiene variantes que cambian los parámetros del palo:

- `carry`, `spin`: multiplican lo del palo normal; `la`: grados de más o de menos.
- `sweet`: tamaño del «punto dulce» del centro de la cara, donde fallar no cuesta nada.
- `miss`: cuánto castiga salirse; `hi`: cuánto se nota pegar arriba o abajo en la cara.
- `work`: cuánto se puede curvar la bola; `bp`: cuánto cambia el golpe con la bola adelantada o atrasada.
- `core`: si es 1 (blade), un golpe muy centrado sale el doble de recto.
- Putter: `line` (error de línea), `rw` (castigo del ritmo), `rd` (margen de ritmo), `jit` (variación propia de la fuerza).

Variantes: maderas `max / std / low`, hierros `pd / cav / blade`, wedges `rust / chrome`, putters `blade / mallet`. `Golf.equip(kind, variante)` recalcula carry, ángulo, spin y `vmax` de todos los palos de esa familia.

#### Equipo por marcas (publicado el 28 dic, `PRU_OK.eq`)

RING es la fácil, FingerMade la media y Feetleist la pro. Los números están en `equipo/nuevo.js` y se suman a `Golf.GEAR` cuando termina de bajar el equipo. Para hacerlo hay cinco ajustes nuevos, neutros en los palos de siempre:

- `sc`: spin de menos en los hierros cortos. Sube con el loft: nada en el 5, todo en el 9.
- `top`: vueltas a partir de las que se frena el spin de los wedges, en `short`. Solo queda una quinta parte de lo que pase de ahí, así que toca los golpes enteros y no los cortos.
- `cap`: lo máximo que se puede perder de velocidad por pegar fuera del centro.
- `mh`: el `miss` que se usa solo para arriba y abajo de la cara. Con 0, el de siempre.
- `ex`: exigencia. Con la cara casi recta la bola curva menos de lo normal y, cuanto más abierta o cerrada, más.

La bola retrocede en el green cuando cae con más de unas 6.500 rpm. Antes los hierros 8 y 9 y los wedges enteros pasaban de ahí y volvían de 2 a 4 metros; con el equipo nuevo, solo los NoKey, y poco más de un metro.

Se ha ajustado con `tools/balance/`, que juega los hoyos reales con fallos sacados de 27.000 golpes de verdad.

**Los 22 palos** (`CAT` en `equipo/nuevo.js`). La cara se mide con `c.x` (posición del palo de 0 a 1, la que antes salía del índice en `CLUBS`), y `c.sw` marca los que salen bien del búnker. `Golf.viste(palo, modelo)` cambia un palo suelto; `Golf.equip` sigue cambiando la familia entera. Carry base, en metros:

| Maderas e híbridos | Hierros | Wedges |
|---|---|---|
| Driver, madera 3, madera 5 (196), madera 7 (185), híbrido 3 (186), híbrido 4 (176) | 2 (194), 3 (185), 4 (176), 5, 6 (156), 7, 8, 9 | 46°, 50° (91), 52° (83), 54° (72), 56°, 58° (52), 60° (44) |

A igual distancia, el híbrido sube más y sale mejor del rough y el hierro largo vuela bajo y corre más. De serie: driver, madera 3, híbrido 3, hierros 4 a 9, 46°, 52°, 56°, 60° y putter. El palo recomendado en el campo es el más corto de la bolsa que llega.

**Fitting** (`analiza` en `equipo/pantalla.js`). Guarda el gesto de cada bola (camino, contacto, ritmo, altura), no el resultado. Con once bolas largas mide cuánto varía el jugador, lo mezcla con un jugador medio, y repite 130 golpes por modelo en las físicas del juego. `AJ` y `NI` corrigen el resultado para que diga lo mismo que las vueltas simuladas (`tools/balance/calfit.js`): RING a quien más falla, Feetleist a quien repite el gesto. Si se cambia el balance de un palo hay que volver a pasar `calfit.js`.

#### Bolas de marca (modo pruebas, `pru('bo')`)

`Golf.bola(o)` pone la bola y `launch` la aplica una vez a cada golpe. Números en `equipo/bolas.js`: `v` velocidad con palos largos, `la` grados de más, `sl` y `sw` spin con palos largos y con wedges, `cur` cuánto curva, `wd` cuánto la mueve el viento y `pl` cuánto se nota la cara del putter. Con la bola de siempre (`bola(null)`) no cambia ni un decimal. Al cambiar de bola hay que vaciar lo ya calculado: `bolaCambia` en `index.html`.

Golpes por vuelta frente a la de siempre, según el jugador simulado (menos es mejor; el ruido es de unas tres décimas): Donut de −0,8 a +0,1; Globo de −0,8 a +0,7; FP5 de −0,2 a +0,2; Dardo de −0,9 a +0,5; Toe V1 de −0,3 a +0,4; Toe V1x de −0,4 a +0,8.

#### Tipos de golpe (publicado el 28 dic, `PRU_OK.tg`)

La barra entera deja de ser siempre el golpe entero: la subida se multiplica por `tgK()` antes de llegar a `Golf.short`.

- **Chip** (todos menos el driver): con la barra entera la bola se va a 30 m contando lo que rueda en un green llano, o al 45 % del golpe completo en los wedges más abiertos (56°, 25 m; 60°, 19 m). La velocidad que hace falta se busca con `tgT(palo)`. Camino, contacto y ritmo se notan un 40, un 30 y un 40 % menos.
- **Putter**: 5, 10 o 25 m en llano. Como la distancia va con el cuadrado de la subida, en un putt de 3 m el mismo fallo de subida pesa casi tres veces menos en la barra de 5 que en la de siempre (la de siempre llega a unos 39 m, y sale como «40 m» solo si hace falta).
- `tgAuto()` elige con la cuesta y el sitio de verdad: la barra de putt más corta que llega con un 6 % de margen, y el chip si llega a la bandera. En búnker y en el tee, completo. Lo que se toca a mano se queda hasta el golpe siguiente.
- Cerca del green el palo recomendado con chip es el más parecido a un sand que llegue.
- Con «Approach en swing Real», la chuleta del chip dice dónde PARA, y la del putter lleva números redondos.

## 3. El swing: de dedo a números

El gesto lo mide el script principal. Se mide la posición `x` (hacia atrás = subida) y `y` (desvío lateral) del dedo o ratón en el tiempo.

| Valor | Qué es | Cómo sale del gesto |
|---|---|---|
| `bs` | Subida, 0..1 | Hasta dónde llevas el palo atrás (`S.max`). Es la «potencia» del golpe completo. |
| `sp` | Velocidad, 0..1+ | Velocidad del dedo al bajar, dividida por `vFull`. `vFull` = 7,8 (ratón) o 9,6 (táctil) × ajuste de usuario; ×0,9 con wedge, ×0,62 con putter. |
| `path` | Trayectoria, grados | Recta de mínimos cuadrados de los últimos 90 ms del gesto. `+` = de dentro afuera (draw), `−` = de fuera adentro (fade/slice). |
| `strike` | Contacto, −1..+1 | Desvío lateral del dedo respecto a la bola, dividido por `tol`. `−1` = talón, `0` = centro, `+1` = punta. |
| `lr` | Ritmo (golpes cortos) | Logaritmo de lo rápido que pasas frente a tu ritmo normal. |

La mano (`hand = ±1`) espeja izquierda/derecha para zurdos.

### Dificultad (`ASSIST`)

| Nivel | `path` (escala) | `dead` (zona muerta, °) | `tol` (tolerancia de contacto) |
|---|---|---|---|
| Fácil | 0,28 | 4 | 0,62 |
| Normal | 0,50 | 2,5 | 0,40 |
| Real | 0,90 | 0,5 | 0,22 |

- `path = signo(raw) · max(0, |raw| − dead) · escala`, recortado a ±16°. En fácil, las desviaciones pequeñas del dedo no cuentan y las grandes se atenúan.
- `strike = −y / tol`: con `tol` pequeño (real), un desvío mínimo del dedo ya es un fallo de contacto.

### Ritmo aprendido
En golpes cortos, `vExp(k)` es tu velocidad natural para esa subida y el juego **aprende la tuya**: `rhythm(v)` calcula `lr = ln(v / vExp) − T` y, si `|lr| < 1,5`, ajusta `T` con un paso que se hace más fino cuanto más golpes llevas (mínimo 0,10). Dentro de una zona muerta, el ritmo no afecta.

## 4. Golpe completo: `Golf.shot(c, bs, sp, path, strike, hand)`

1. **Potencia**: `power = (0,22 + 0,78·min(1,bs))^0,62 · min(1,sp)` para maderas y hierros; en wedge y putt es `min(1,sp)`.
2. **Contacto**: `es = signo(strike)·max(0, |strike| − sweet)`: lo que se nota del fallo con este palo. `q = min(1,6, es²)`.
   - `|strike| > 1,4` → **al aire** (`whiff`): sin golpe.
   - Solo en hierros y wedges, `strike < −1,05 − sweet/2` → **socket** (`shank`): velocidad ×0,55, salida a 9°, dirección 38° a un lado, 2200 rpm y eje inclinado 20°.
3. **Velocidad**: `v = vmax · power · (1 − k·miss·min(1,2, q))`, con `k = 0,17` (madera) o `0,21` (resto).
4. **Ángulo de salida**: `la = la_palo · (1 − 0,16·min(1, q))`.
5. **Cara y dirección** (el corazón de la curva):
   - `face = path·0,3 + es·1,2` (hacia dónde mira la cara, grados);
   - `f2p = face − path` (cara respecto a trayectoria, determina el efecto);
   - `dir = (face·0,85 + path·0,15) · hand`, y si el palo tiene `core` y el golpe es muy centrado (`|strike| < 0,28`), la desviación se reduce a la mitad.
6. **Spin**: `rpm = spin · max(0,35, power) · (1 + (strike<0 ? 0,18 : −0,10) · min(1,q))`. Talón añade spin; punta lo quita.
7. **Efecto (curva)**:
   - `tilt = atan(f2p / (sl/work)) · 1,05` en grados, recortado a ±42°, ×`hand`. Las maderas restan `es·7`.
   - Es la inclinación del eje de giro: con `tilt = 0` el spin es backspin puro (la bola sube y no curva); con eje inclinado, la fuerza de Magnus empuja de lado y la bola **curva**. Positivo = fade/slice, negativo = draw/hook.
   - La curva crece con la fuerza del golpe y se limita con una tangente hiperbólica: `k = tanh(curve/22)·(0,45 + 0,55·power)`; modifica un poco el spin (`+17%·k`) y el ángulo (`+5%·k`).

## 5. Golpe corto: `Golf.short(c, bs, lr, path, strike, hand, nivel)`

En chips, pitches y putts la **longitud de la subida** manda (el doble de subida = el doble de velocidad de bola) y la velocidad del dedo solo cuenta como ritmo:

- `TEMPO` por nivel: fácil `{w .16, dead .34, mis 0}`, normal `{.34, .24, .65}`, real `{.75, .10, 1}`. **En modo pruebas** (`pru('app')`, pendiente del visto bueno de Álvaro): real `{.42, .18, 1}`, porque con el valor publicado un wedge falla ±35 % entre 30 y 75 m, y ±47 % por debajo de 30 m (medido con unos 2.200 golpes de wedge reales el 23 dic).
- **Chuleta** (`nota()`, clase `nota` en el body; también en modo pruebas): en swing Real la barra marca, con wedge, dónde bota la bola en llano con ½, ¾ y subida entera; con el putter, dónde para con ¼, ½ y ¾. No cuenta cuesta, viento ni mala posición.
- Si pasas de ritmo (`lr` alto) → **tirón/filazo** (`thin`): la bola baja y sale con poco spin. Si te frenas (`lr` bajo) → **pesada** (`fat`): corta y sin velocidad.
- Dentro de la zona muerta del nivel, el ritmo no cambia nada. Fuera, `potencia` se multiplica por `exp(w·x)` (limitado entre −0,5 y +0,25).
- A menos potencia, más ángulo (`la += 7·(1−potencia)`) y menos spin (`rpm ·= potencia^0,72`).
- Putter: la velocidad es directa, y el error de línea es `(path·0,35 + es·0,5)·line`.

## 6. Alturas en la cara y posición de la bola

- **`Golf.high(o, c, h)`**: `h` ∈ [−1, 1] es dónde impactó en la cara (abajo/centro/arriba). Abajo: la cara roza más, la bola sale más baja y con más spin. Arriba: menos spin y algo más alta. Lejos del centro se pierde velocidad. En el juego, `h` sale de `faceHigh`: ruido gaussiano escalado por dificultad (0,6 / 1 / 1,4) + efecto de la posición de bola + efectos de filazo, pesada, rough o piedra.
- **`Golf.place(o, c, p)`**: `p` ∈ {−1, −0,5, 0, +0,5, +1}. Con la bola atrasada el palo llega más cerrado: sale baja, algo más rápida y con menos spin, y corre. Adelantada: alta, más lenta, más spin, y para.
- **`posCarry`**: cuánto cambia el vuelo del golpe completo con esa posición (cacheado).

## 7. El sitio donde está la bola (`face`, `contact`)

`Golf.contact(o, c, superficie, hundimiento d, hand)` aplica cómo afecta el lie al golpe (`d` va de 0 = bola alta sobre la hierba a 1 = hundida o enterrada):

- **Tee**: bola limpia; algo más de spin (×1,2 en maderas, ×1,12 resto).
- **Calle**: sin cambios. **Semi-rough**: v ×0,97, spin ×0,80.
- **Rough**: pierde velocidad según el hundimiento, mucho menos spin (×0,50→0,30), y la cara se cierra (`pull`, desvío a un lado).
- **Arena**: sand wedge conserva bastante; los demás palos pierden mucho; si la bola cayó a plomo se entierra.
- **Piedra / camino**: bola más baja, desvío aleatorio.
- **Green / fringe**: sin cambios (el putter rueda algo peor sobre el fringe).

En el script principal, `lieFx` añade además la **pendiente**: subir o bajar la cuesta cambia el ángulo de salida (`atan(hf)·0,7`), y la pendiente lateral desvía el eje y la dirección. La posición hundida `nest` sale de un hash determinista (`sit`) según la superficie.

## 8. Vuelo (`acc`, `step` en modo aire)

Fuerzas: gravedad, **resistencia** y **sustentación por efecto Magnus**.

- Relación de giro: `S = min(0,6, ω·R / v)`.
- Coeficiente de arrastre: `Cd = 0,212 + 0,25·S`.
- Coeficiente de sustentación: `Cl = 0,36·(1 − e^(−6S))`.
- Aceleración aerodinámica: `a = K·v²`; la resistencia va contra la velocidad y la sustentación sale de `eje × dirección`.
- **Integración**: punto medio (RK2) a 240 Hz.
- **Pérdida de spin en el aire**: `ω ·= 1 − h/24` por paso (≈ 4 % por segundo).
- **Viento**: la velocidad relativa al aire se calcula restando el viento, que **aumenta con la altura**: `k = min(1,25, ((max(0,6, y+1))/10)^0,16)`.

### Viento de la vuelta (`windNew`, `windShot`)
Cada vuelta tiene un viento dominante: velocidad con distribución de Rayleigh (3–32 km/h) y dirección sesgada a Madrid: el 45 % de las veces sopla hacia el nordeste (viento del suroeste, el dominante), el 25 % hacia el suroeste y el 30 % restante en cualquier dirección. Cada golpe lo varía un poco (±24° y ±24 % de intensidad, con memoria entre golpes). `WMAX = 38 km/h`. En juego libre, el ajuste `cfg.wind` multiplica la intensidad (0 = sin viento); en partidas de grupo la intensidad la fija la partida (flojo / medio / fuerte) y es igual para todos.

## 9. Bote, deslizamiento y rodadura

### Superficies (`SURF`)
Cada superficie tiene: `e` rebote, `mu` agarre en el bote, `soft` hundimiento (cráter), `keep` velocidad que se conserva al atravesar la hierba o la arena, `hop` salto por debajo del cual ya rueda, `roll` resistencia de rodadura, `slide` fricción mientras patina con spin, `bump` irregularidad.

| Superficie | `e` | `mu` | `soft` | `keep` | `roll` | Notas |
|---|---|---|---|---|---|---|
| Green | 1 | 0,46 | 0,85 | 0,96 | 0,066 | rueda muy rápido |
| Fringe | 0,95 | 0,44 | 0,85 | 0,93 | 0,12 | |
| Tee | 1 | 0,42 | 0,60 | 0,93 | 0,15 | |
| Calle | 0,90 | 0,34 | 0,38 | 0,92 | 0,17 | |
| Semi | 0,80 | 0,36 | 0,90 | 0,80 | 0,27 | |
| Rough | 0,55 | 0,30 | 1,1 | 0,56 | 0,50 | |
| Arena | 0,16 | 0,55 | 1,6 | 0,22 | 0,90 | |
| Camino | 1,50 | 0,22 | 0 | 0,97 | 0,07 | bota mucho |
| Piedra | 1,35 | 0,25 | 0 | 0,86 | 0,35 | `rugged`: rebotes caóticos |
| Agua | 0,1 | 0,1 | 0 | 0,1 | 9 | la bola se detiene |

### El bote (`bounce`)
1. Se calcula la **normal** del suelo desde la pendiente local (`hf`, `hr`), con irregularidad (`bump`) o rugosidad (`rugged`) determinista por posición.
2. Si el suelo es blando, la normal se **inclina** contra la bola (cráter), según el ángulo y la velocidad de llegada.
3. **Coeficiente de restitución** dependiente de la velocidad normal de impacto: `e = (0,51 − 0,0375·vn + 0,000903·vn²)·e_superficie` (máx. 0,78; si `vn ≥ 20`, 0,12).
4. **Fricción**: se compara la velocidad de la bola en el punto de contacto (traslación + giro) con el suelo. El impulso tangencial es `min(2/7·C, mu·(1+e)·vn)`, escalado por `BITE`. Con backspin, el punto de contacto avanza y la bola **frena, muerde o retrocede**.
5. **Zona «HOT»** (3900–8400 rpm): con mucho spin, la cara patina en el primer bote y guarda vueltas para el segundo bote y la rodadura, que es cuando de verdad retrocede; con poco, lo gasta todo en el primer bote y corre. Hay un **tope de spin** en suelo blando (4800 rpm, el exceso se reduce al 25 %) para que ni el mejor wedge vuelva quince metros.
6. Después del bote, si el salto vertical queda por debajo de `hop`, la bola pasa a **rodar**.

### Rodadura (`mode = 'roll'`)
- Mientras hay deslizamiento (bola y suelo con velocidades distintas en el contacto), el spin que queda **empuja, frena o tuerce** la bola hasta que rueda limpia.
- La resistencia de rodadura (`roll`) frena la bola; la pendiente (`hf`, `hr`) la acelera o la desvía (**breaks** del green).
- La bola se **detiene** cuando la velocidad cabe en lo que la fricción frena en un paso y la pendiente no la sostiene en movimiento.
- Se guarda el punto más lejano alcanzado (`far`) para medir cuánto retrocede.

## 10. El hoyo (`cupIn`, `cupStep`, `cupTest`)

No hay regla de «entra o no entra»: cerca del hoyo la bola es una **esfera** que toca la hierba, el canto del borde, la pared, el fondo y el palo.

- Medidas: radio del hoyo `CR = 0,075 m`, bola `RC = 0,0285 m`, profundidad `CD = 0,14 m`, palo `RP = 0,012 m` (a escala del hoyo).
- Si la bola se acerca rodando a menos de `CR + 2·RC` y avanza hacia el hoyo, entra en modo `cup`; si llega volando y cruza el plano por dentro del radio, también.
- Cada paso se divide en 8 subpasos con colisiones: borde (`rim`), pared (`wall`), fondo (`floor`), palo (`pole`, solo con bandera puesta), con restitución y fricción propias y transferencia de giro.
- **Cae** si la gravedad la baja lo bastante antes de llegar al otro lado. De ahí salen solos: la corbata (`lip`), el golpe en la pared de atrás, la vuelta por dentro y el rebote en el fondo.
- Una bola rápida que sale del hoyo vuelve a rodar o a volar.

## 11. El terreno (`course`, `terrain`)

- El hoyo real se guarda como una **rejilla de 1 m** con 8 mapas de distancia con signo (en décimas de metro, centrados en 128): calle, green, agua, búnker, camino, dentro de límites (`inb`), tee y `in16` (límite especial del hoyo 16), más una rejilla de alturas (int16, ×0,002 m, codificada por deltas).
- Altura y pendiente con **B-spline cuadrática**: superficie suave con pendiente exacta.
- Clasificación de superficie (`surf`), por orden: green → arena → agua → camino → tee → calle → fringe (hasta 1,6 m fuera del green) → piedra (orilla del agua) → semi → rough.
- `Golf.terrain(g, x, f, a)` devuelve el terreno **visto desde la bola**: función `t(pf, pr)` con altura relativa, pendientes `hf` y `hr` en ejes de la bola y superficie. Los greens de práctica (`GR.putt`, `GR.chip`) usan funciones analíticas.

## 12. Etiquetas del golpe

Salen de `hit` en el script principal:

- **¡Pura!**: sin socket, `|strike|` pequeño (depende de `sweet`), altura en cara dentro de ±0,45, `|path| < 2,2°`, ritmo dentro de zona muerta y, en golpe completo, subida > 0,9 y velocidad > 0,93.
- **Hook / Slice** (> 8°), **Draw / Fade** (2–8°), **Recta**, **¡Buena!**.
- **De punta / De talón**, **¡Socket!**, **¡Filazo!**, **Pesada**, **¡Al aire!**.

## 13. Cómo probar cambios de física sin el navegador

```js
// En Node: extraer el bloque <script id="phys"> a phys.js y
const Golf = require('./phys.js');            // (exportar Golf al final)
const c = Golf.CLUBS.find(x => x.id === '7I');
const o = Golf.shot(c, 1, 1, 0, 0, 1);        // subida y velocidad completas, centro
const b = Golf.run(Golf.launch(o, false));    // sin terreno: calle llana
console.log(b.carry / Golf.YD, b.p[0] / Golf.YD);   // carry y total en yardas
```

Un golpe completo con `bs = 1`, `sp = 1`, `path = 0`, `strike = 0` debe volar el carry de la tabla de palos con tolerancia de unos metros; si no, `vmax` se ha desajustado (revisa `equip` / `solveV`).

## 14. Range y chip de práctica

- **Range**: cinco greens con hoyo de verdad en el centro (`TG`: distancia en la unidad elegida, desvío y radio en metros), cada uno con un búnker. La física lo lee con `rgK` (green, arena o calle) y el hoyo que cuenta es el del green más cercano a la bola en cada fotograma (`rgCup`), así que una bola puede embocar.
- **Dianas, aros y gongs** (`TGT`) a los lados, a varias alturas. Si la bola cruza el plano de uno dentro de su radio (`tgtCheck`), rebota en dianas y gongs (30 % de la velocidad normal y 40 % de la tangencial) o pasa por el aro. El gong suena con reverb larga (`rev`, `gong`) y llega con el retraso de la distancia (máx. 0,45 s).
- **Chuletas en fila**: la bola siguiente va justo detrás de la última chuleta (`RG.gap` = 0,24 m) y la chuleta se alarga para tocar la anterior. A las cinco el jugador da un paso de 0,3 m hacia su lado y empieza otra fila; a las nueve filas vuelve al principio con el césped arreglado.
- **Cubo**: 40 bolas. Baja con cada golpe y, vacío, se rellena con sonido de bolas cayendo.
- **Aparato de datos**: total, carry, velocidad de bola, curva (desvío al caer respecto a la línea de salida) y smash factor = smash ideal del palo × velocidad de bola / velocidad que daría un contacto perfecto con esa potencia. Smash ideal: driver 1,48, M3 1,46, híbrido 1,43, H5 1,38, H7 1,33, H8 1,31, H9 1,28, PW 1,24, SW 1,12. Verde (pura) desde el 98,5 % del ideal, amarillo (buena) desde el 95 %.
- **Chip**: la calle (`GR.chip.fw`) llega al green por delante; a 1,6 m de su borde hay semirough y fuera rough. El botón de mover abre la vista desde arriba para tocar dónde jugar; el sitio fija el lie. Pulsado otra vez da un sitio al azar.

### 14b. Range: correcciones (patch52)
- **Chuletas**: la bola vuelve siempre al mismo sitio; las chuletas se pisan unas a otras (se quitó la lógica de filas).
- **Mira**: en el range el giro se limita a ±28° (`AIML=.49` rad), cubre todas las dianas pero no los árboles de los lados.
- **Cenital del range**: el mapa ya no gira con la mira; está fijo al campo (centro a 126 m, 290 m de fondo). Tocar un punto fija un ángulo objetivo `S.mT` (absoluto, dentro de ±28°) y la mira se acerca con amortiguación (`damp(4.5)`), sin saltos.
- **Bosque del fondo**: manchas de abetos por ruido (`fd`) desde `FOR=230` m, más ralos en el borde y más altos hacia dentro (hasta ~540 árboles). El último green pasó de 225 a 212 m (radio 15) para dejarle sitio.
- **Expulsión**: si la bola está por detrás de `FOR` (en coordenadas de campo) y a menos de 9 m de altura, `bkHit()` congela la bola, suena `bokD` (audio incrustado, mp3 mono 80 kbps, 5,7 s), baja la música y se bloquean los toques. Al acabar el audio (o por temporizador si no hay sonido) `bkBoom()` explota la bola y, 1,15 s después, `menu()` y el aviso «¡elBokeron te ha expulsado del Range!». Un drive perfecto (236 m) llega; con el 93 % de la potencia (227 m) no.
- **Cámara fija** (ajuste `cfg.fix`, «Cámara en el vuelo»): tras el golpe la cámara se queda a la altura de los ojos mirando hacia el campo (inclinación según palo) con 10° más de campo de visión, y la estela es más gruesa y se queda hasta el siguiente golpe. No afecta al putt.

## 14c. Menú Jugar, reto imposible y ajustes del Range (patch53)

- Range: el bosque del fondo es un muro denso desde F=228 (la bola que llega a F>230 se frena justo entre árboles). Las chuletas vuelven a salir en fila de 5, ahora casi pegadas (`RG.gap=.07`, paso lateral `.24`).
- Cámara fija: la subida de cámara dura 1,0 s con curva suave (antes .62 s) y el giro del horizonte va más despacio. Durante el vuelo hay dos botones abajo a la derecha: alternar cámara (sigue la bola / fija en ti) y saltar el golpe (`finish()`).
- Jugar: lista de campos (emblema, nombre y vista giratoria de la casa club, `campos/*.webp`) → pantalla del campo (18 hoyos, 9 hoyos, El reto imposible, Juega un hoyo). 18 y 9 abren las opciones: salidas y viento (Sin viento, Flojo, Real, Aleatorio). Con 9 se elige 1-9 o 10-18.
- El reto imposible (botón negro con fuego en la home y en cada campo): 18 hoyos, salidas negras, viento Real y swing Real (`assist='real'`), sin poder cambiarlos (`body.lockI`). Pide nombre antes de empezar. Al salir al menú se restauran salidas, swing y viento anteriores (`cfg.keep.wind`). Es el único modo que se anuncia como válido para la clasificación mundial; el filtro del servidor no se ha podido inspeccionar desde aquí.

## patch54 — El reto imposible: contrato
Fotos fijas por campo (campos/*.jpg). Botón del reto sobre Práctica/Equipo/Competir. Al pulsarlo: música Lacrimosa (reto/), fondo oscuro, contrato con mano del diablo; al firmar se quema, fundido a negro y al campo con luz de atardecer permanente (SS/duskSet). Tras Lacrimosa suena Sun Day Red Knight. `endImp()` restaura música, luz y ajustes.

## patch80 · Árboles sólidos y búnker

- **Árboles** (`Golf.grove`, `treeHit`): en los tres campos. Tronco = cilindro macizo (rebote 0,20-0,34, pierde el 75 % del spin). Copa = elipsoide de hojas: frena según los metros recorridos dentro y a veces una rama desvía. Sin azar: mismo golpe, mismo resultado. Medidas por especie en `TDIM`. La línea de apuntado no los tiene en cuenta.
- **Pedreña**: árboles colocados con el LiDAR y la ortofoto (`tools/pedrena/trees_pd.py`), con pino radiata, eucalipto, tilo y encina. `lin.py` deja libre la línea recomendada de las 54 salidas.
- **Búnker**: wedge desde arena con tope de spin (lo que pasa de 2.600 rpm se queda en el 34 %), y abrir la cara ya no suma spin.
- **Nieve**: solo color en el sombreador (`sw` fuera, `sl_` en el rough); no cambia la física.

## patch90 · Campo congelado (Reto Navideño)

- `Golf.freeze(1)` cambia las superficies y convierte `water` en `ice`; `Golf.freeze(0)` lo deja todo como estaba. Solo lo enciende `startHole` con `RND.xr`.
- `bst` multiplica la velocidad vertical de salida del bote: calle ×1,45 con `c0` .62 (sale a unos 27°, unas 2 veces más alta que la normal), hielo ×3. `c0` y `c1` topan el primer bote y los siguientes. Driver, primer bote: 0,9 m normal, 1,9 m helada, 13 m en el lago.
- En el hielo la bola sale con el 80 % del spin que traía. No hay penalidad: se juega encima (`lie='ice'`).
- Muñecos de nieve (`snowmen`): macizos, solo cuentan congelado.
- Greens helados (patch91): bote ×1,4, algo menos de agarre y rodada 0,050 (normal 0,066). Un pitching pasa de quedarse clavado a correr unos 7 m.

## Normas del evento de la semana (`Golf.mod`, 24 dic)

- `Golf.mod({g,cr,b,w})`: `g` gravedad (1 = 9,81), `cr` veces el radio del hoyo, `b` bote de goma (0 = apagado; conserva esa parte de la velocidad de caída en cada bote y agarra un 40 %), `w` tope del viento. `Golf.mod({})` lo deja todo como estaba.
- `Golf.lejos(palo)`: vuelo del golpe completo con la gravedad que haya; lo usa `reachOf`. La velocidad máxima de cada palo (`solveV`) se calcula siempre con la gravedad normal, aunque se cambie de palos en mitad de un evento.
- El agujero del suelo se recorta con el uniforme `crU`, y los dos vasos (`cup.pit`) se escalan a la vez.
- Valores: hoyo XXL `cr 8` (1,2 m), Luna `g .5` (driver 298 m de vuelo; el tiempo corre un 60 % más deprisa con la bola en el aire), bola de goma `b .8`, vendaval 55 km/h de lado.
