# Golfinger · contexto para Claude

Juego de golf 3D cartoon para navegador, jugado con un dedo o con el ratón. Publicado en https://golfinger.vercel.app (Vercel despliega cada push a `main`). Developers: Álvaro y Alfredo. Se habla y se escribe en español de España.

## Objetivos

1. Dominio propio para la web.
2. Más adelante, posiblemente, app móvil.
3. Más campos, siempre reales, empezando probablemente por España. Cuáles: por decidir.
4. Leaderboard global como la actual, ordenada por campo y por color de barras. Hoy es «The Challenge» (antes «El reto imposible»): solo vueltas de 18 hoyos desde negras, con swing Real, desde el 19 de diciembre.
5. Cuenta de Instagram muy comunitaria (los jugadores aportan vídeos, golpes y rondas) para atraer usuarios a la web.

## Qué hay en el juego

- Centro Nacional de Golf (par 72) y Real Golf de Pedreña (par 70), 18 hoyos cada uno, sueltos o por vueltas.
- Valderrama (par 71), 18 hoyos, **escondido**: 3 toques arriba a la derecha en Ajustes. Detalles en `docs/CAMPOS.md`, punto 11.
- Club de Campo Villa de Madrid, Recorrido Negro (par 71, hoyos 301 a 318): **abierto a todos desde el 25 de diciembre** (`PRU_OK.cc=1`), tercer campo en Jugar. Teselas en `campos/cc/*.json`, que solo se bajan al elegirlo. Scripts en `tools/clubdecampo/`. Cuenta para estadísticas, hándicap, tablas, The Challenge y Competir desde el 25 de diciembre (vueltas j, k, l; SQL en `supabase/club_de_campo.sql`). El slope y valor de campo de negras y rojas son estimados. En el juego, `VLD(h)` deja fuera solo a Valderrama.
- Práctica: campo, chip y putt.
- Equipo (maderas, hierros, wedges, putter) con físicas propias, y ropa.
- Equipo por marcas (**para todos** desde el 28 de diciembre, `PRU_OK.eq`; en la app de iPhone, apagado hasta decidir los nombres): RING (fácil), FingerMade (medio) y Feetleist (pro), con modelos, textos y balance nuevos. Todo está en `equipo/` y se baja aparte, unos segundos después de abrir: primero la marca que lleva cada uno y las otras dos al entrar en Equipo. Entra con el juego parado, nunca a mitad de un golpe (`eqPon`, `eqCalma`, `eqVa`): `nuevo.js` (catálogo, físicas, bolsa y modelos), `bolsa.js` (la bolsa en 3D), `ropa.js` (la ropa de las marcas, con los logos en `logos.webp`) y `pantalla.js` (menú y fitting). Menú con cuatro pestañas: Bolsa, Modelos (antes Palos), Fitting y Ropa. Rehecho el 29 de diciembre (parche 136) con las medidas de la hoja `ui`: cada dato sale una vez y un botón principal por pantalla. En Bolsa, tocar el nombre del palo abre su modelo; en Modelos se pasa de palo con la tira de arriba o deslizando; en el resultado del fitting, tocar una familia enseña la comparación de las tres marcas; en Ropa lisa se elige la prenda y salen solo sus opciones. La Bolsa se ve en 3D: gira con el dedo, el palo elegido sale hacia arriba y arrastrando la regla sale el palo que toca para esa distancia (idea del menú de otra app de Alfredo). **Bolsa**: 22 palos para elegir hasta 14 (`cfg.eqb`), con el putter siempre dentro; los 12 nuevos van detrás de los 10 de siempre en `CLUBS` para no romper las repeticiones guardadas. Al servidor viajan con el número del palo de siempre más parecido (`c`) y el suyo aparte (`n`): `recOut` y `recIn`. Se puede llevar una marca por familia (`cfg.eqn`) u otra en un palo suelto (`cfg.eqm`). Jugando, al tocar el nombre del palo sale la bolsa entera. **Fitting**: 14 bolas (4 drives, 4 hierros, 3 wedges y 3 putts); repite cada gesto con las tres marcas y propone modelos y bolsa (`cfg.eqf`). Modelos en `tools/equipo/`, simulador de balance en `tools/balance/`, números en `docs/FISICAS.md`. **Ropa**: tres conjuntos por marca para chico y otros tres para chica (gorra o visera, arriba, pantalón o falda, guante y zapatos) que se pueden mezclar prenda a prenda (`cfg.eqr`); `CHM()` es lo que se lleva puesto. Los nombres imitan a marcas reales: decidirlo antes de llevarlo a la app de iPhone. Al entrar sale una vez la ventana «Equipo nuevo» (`nvAbre`, `cfg.nvE`; imagen `equipo/novedad.webp`, de `tools/equipo/novedad.html`) y el botón de Equipo lleva la burbuja «Nuevo» hasta que se abre (`cfg.eqv`).
- Muñecos (rehechos el 29 de diciembre, parche 137, código en `tools/patches/p137/`): cuerpo continuo con codos y rodillas (`tubo`, `dobla`, `cuerpo`, `postura`, `brazos`), cabeza y gorras de una misma forma (`cr`, `casq`, `gorro`) y final del swing con el talón levantado. **Chico o chica** (`cfg.ch.x`, `chCambia`): cada uno guarda su ropa (`cfg.chs`); la chica tiene falda (se aparta con los muslos, `vuelo`), sin mangas, visera y peinados (coleta, moño, melena). En Ropa, pestaña «Tú»: persona, peinado, pelo y piel. Cada marca tiene tres conjuntos de chico (0 a 2) y tres de chica (3 a 5). Solo cambia lo que se ve: ni físicas ni distancias.
- Competir: grupos, duelos por enlace, Stroke, Match y Ryder, tabla mundial («The Challenge»), perfil con hándicap y amigos. Sin correo ni contraseña: código personal.
- Partidas entre colegas (rehecho el 29 de diciembre, parche 135, código en `tools/patches/p135/partida.js`): una sola forma de ordenar y pintar cómo va una partida. `lbR` y `lbHtml` son la clasificación a golpes (por el resultado respecto al par de los hoyos que lleva cada uno, como en la tele); `mFin` y `mRes`, si está acabada y el resultado en una frase; `mPos`, cómo vas tú; `mBox`, la hoja «Cómo va» con las tarjetas de todos hoyo a hoyo. Jugando, el marcador de arriba sale también a golpes, se toca para abrir la hoja y se pone al día solo cada 40 s (`mtVe`), con la noticia del último hoyo de los demás. Al acabar cada hoyo sale la clasificación y al final el resultado; la tarjeta no salta sola en las partidas (botón «Tu tarjeta»). Una partida a medias sale en la portada como «Sigue la partida» (`cfg.mcur`).
- `supabase/partidas.sql`: arreglos del servidor para las partidas (hándicap a medias, victorias y partidas a medias en el grupo). Aplicado el 29 de diciembre (migración `golf_partidas_colegas`); solo funciones, sin tocar tablas ni datos.
- Tarjetas de 18 hoyos: ida, vuelta y total en todas (la de compartir, la del final de hoyo y las de las partidas).
- Cámaras de televisión: la repetición del hoyo entero y el resumen de la vuelta (con los mejores golpes, `localStorage.golfRecs`, 4 últimas vueltas) se ven desde varios ángulos; un golpe suelto va desde el jugador, con botón para verlo como en la tele.
- Salir a mitad de un hoyo no lo reinicia en ningún modo (tampoco A tu bola): se sigue donde estaba la bola.
- Mulligan (27 dic): solo en partidas entre colegas, una vez, tras la primera salida. Ese hoyo cuenta en la partida pero no en las tablas (`p_mull` en `golf_hole`, `supabase/mulligan.sql`). Nunca en The Challenge, Reto ni vueltas a tu bola.
- Audios en partidas: 5 s al acabar un hoyo, los demás los oyen al llegar a él; se borran a los 5 días (`supabase/audios.sql`). No salen en la app de iPhone.
- Reiniciar la vuelta: **para todos** desde el 28 de diciembre. En la pausa y en la ✕ de «Sigue tu vuelta». Vale en vueltas de uno solo, también The Challenge y Reto Navideño, y siempre se empieza desde el primer hoyo con otro `rid` (`reiOk`, `reinicia`). En partidas con más gente, no.
- Repeticiones: cada golpe se puede guardar o compartir como vídeo mp4 (jugador, golpe, campo, hoyo, logo de Golfinger y patrocinador). Se genera en el navegador. Incluye la subida del palo (los 2,4 s antes del golpe) y las chuletas y piques aparecen cuando pasan. También se puede mandar con un enlace (`golfinger.vercel.app/v/?c=…`, página en `v/`): el vídeo se sube al bucket `golf-clips` de Supabase y se borra a los 7 días (función `golf-clips-clean` cada noche con pg_cron; SQL en `supabase/clips.sql`). En el navegador de Instagram o TikTok es la única opción.
- Vuelta a medias: se guarda en el móvil (`cfg.cur`); en la home sale «Sigue tu vuelta». Además, cada golpe se guarda nada más pegar, con dónde va a acabar la bola (`midSave`, `cfg.mids`), en vueltas y partidas: salir a mitad de hoyo, incluso con la bola en el aire, no permite repetirlo. Los Match y Ryder se retoman desde Competir.
- Recorridos para vídeos: al acabar un hoyo que cuenta, se manda el recorrido de la bola y la bandera (`sendReplay`, tabla `golf.replays`, 30 días; SQL en `supabase/repeticiones.sql`). El Reto Navideño va con `golf_replay_xmas` (`xr=true`). Los de partidas están además en `golf.shots`. En los vídeos, nombres solo de quien sale en la tabla mundial (`players.world` y no `hidden`).
- Burbujas rojas en Jugar, Competir, pestañas y grupos cuando te retan a un duelo o hay partida nueva en tu grupo (se calcula con `golf_home` y `golf_group`, sin tablas nuevas).
- Medidor: es una calle segada con la bola que la recorre y la bandera donde está el hoyo (en juego corto). Dos opciones en Ajustes (`cfg.mtr`), «Clásico» por defecto y «Con puntos», que añade carteles de distancia (dónde PARA la bola; no cuentan el viento). En Real no hay bandera ni puntos (los tres carteles con la chuleta del palo están en modo pruebas).
- Flechas: todas con el mismo trazo redondo y contorno (`capsG`, `copias`). Puntos hacia el objetivo, tres flechas en el suelo al pegar, puntas pequeñas y translúcidas para la caída (que indiquen sin molestar: pedido por Álvaro) y flecha que bota donde cae la bola.
- Lupa del green (`#grB`, `S.gv`): al apuntar, vista desde arriba con las caídas y dónde bota la bola (con la cuesta, sin viento; en Real, el dato del palo en llano). Arrastrando se mueve la línea.
- Práctica de rango: banderas con hoyo real, dianas, aros, gongs y bosque.
- Mini retos del range: 10 pruebas (`MRET`), botón de la diana en el range o «Retos del range» en Práctica. Se quedan puestas hasta superarlas y salen solas una tras otra.
- Tipos de golpe (**para todos** desde el 28 de diciembre, `PRU_OK.tg`): todos los palos menos el driver tienen golpe completo y chip (unos 30 m con la barra entera, y se notan menos los fallos), y el putter barras de 5, 10 y 25 m (40 si hace falta). El juego elige al llegar a la bola (`tgAuto`) y se cambia al apuntar (`#tpS`) o con la tecla C. `tgK()` es lo que multiplica a la subida; apagado, 1. Números en `docs/FISICAS.md`.
- Trofeos: pestaña en el perfil, también sin nombre puesto (`TRO`). Bronce 15 puntos, plata 30, oro 90, diamante 300. Con los puntos se abren bolas y estelas de colores (`PREM`), solo adorno: nunca se cierra nada que ya tuviera la gente. Se guardan en el móvil (`cfg.tc`, `cfg.tr`) y se avisan con el juego parado, nunca durante el golpe.
- Evento de la semana (**en modo pruebas**, `pru('ev')`): tres hoyos con una norma rara que cambia cada lunes (`EVS`): hoyo gigante, Luna, solo sand, vendaval, bola de goma, con la otra mano y a oscuras. Misma semilla para todos, no cuenta para estadísticas ni tablas y de momento guarda solo la mejor marca de cada móvil. Las físicas se cambian con `Golf.mod` y vuelven a su sitio en `endEv()`.
- Idioma: el juego arranca en inglés; el selector está en Ajustes y hay también español.
- Modo Navidad: **activo para todos** desde el 22 de diciembre (`NAVIDAD_ACTIVA=true` al principio de `index.html`). 3 toques seguidos arriba a la izquierda del menú dejan ese móvil en la versión normal, y otros 3 la devuelven. Home de noche, copo en el botón Jugar y fotos nevadas de los campos (`campos/*-nieve.jpg`). Se apaga sola el 7 de enero (en la app, fuera del 1 de diciembre al 6 de enero).
- Reto Navideño: **activo para todos** desde el 22 de diciembre (`RETO_ACTIVO=true`); la prueba de 3 toques queda anulada. 18 hoyos del Centro Nacional congelado, amarillas, swing Normal, misma semilla de viento y banderas para todos. De noche, con búnkeres de nieve, greens duros y rápidos y luces en la bandera. Top 10: gorro en el perfil (1.º oro, 2.º plata, 3.º bronce, 4.º-7.º rojo, 8.º-10.º de paje; `htier` en `index.html`). Se cierra solo el 31 de diciembre. SQL en `supabase/reto_navidad.sql`.
- Interfaz (rehecha el 29 de diciembre, parche 134; pedido por Álvaro: menos cargada y con proporciones): una sola hoja de estilos, `<style id="ui">`, al final de `index.html`. Medidas y reglas al principio de esa hoja: separación 8/12/16, botones 62/52/40, un botón principal por pantalla y la sombra de abajo solo en lo que se puede pulsar (lo que informa va plano). No añadir capas nuevas de CSS para los menús: tocar esa hoja.
  - Portada: Reto Navideño (mientras dure), The Challenge con su copa, «Sigue tu vuelta» si hay, Jugar y Colegas, y una fila con Equipo, Práctica y Aprender (Tutorial de 8 pasos y Manual). Arriba: ajustes, jugadores de ahora (número real, sin multiplicar; función `golf_online`) y perfil con el hándicap. El nombre de la canción sale 5 segundos cuando empieza.
  - Las demás pantallas llevan la misma cabecera (`.hdr`): flecha de volver arriba a la izquierda y título. `page(n)`: 1 portada, 2 Práctica, 4 elegir campo y 3 preparar la salida.
  - Preparar la salida (`c5`): 18 hoyos, 9 o un hoyo, barras y viento en un solo panel, y se acuerda de lo último (`cfg.modo`). El viento ya no está en Ajustes. Si hay una vuelta empezada de ese campo, el botón dice Seguir.
  - Pausa (`#pzI`): Seguir, Reiniciar vuelta, Ajustes, Salir, música y efectos. Ajustes (`#sF`): lo de siempre arriba y lo demás en «Más ajustes»; dentro están también Instalar e Invitar.
  - En el campo: la posición de la bola se enseña con el botón de los dos pies (`#posB`) y queda como la dejes (`cfg.bpos`). En las vueltas, la ficha del hoyo ya no enseña las barras (se eligen al preparar la salida) y pone los metros junto al par. La última tarjeta está en el perfil.
- Tabla de The Challenge con vista semanal (lunes a domingo) e histórica.

- Enlace a un hoyo: `golfinger.vercel.app/?h=18` (del 1 al 18, Centro Nacional; del 101 al 118, Pedreña) abre el juego con ese hoyo listo.
- Bienvenida (`bienve`): la primera vez sale una ventana para entrar solo con un nombre, sin correo, o jugar sin él (`cfg.bien`). Si se llega con un enlace, no sale.
- La cuenta no se pierde (29 dic, parche 131): además del navegador (`cfg.me`), el código va en una cookie que pone el servidor (`api/yo.js`, función de Vercel; `YO` en el juego). Safari borra lo guardado a los 7 días sin jugar y el icono de inicio arranca vacío, pero copia las cookies. `#yo=CÓDIGO` trae la cuenta de otro navegador: lo lleva la dirección solo mientras se ven los pasos de Instalar, y es el enlace de «Pasar a otro móvil» del perfil. En ventanas privadas avisa (`PRV`). Al cambiar de dominio, las cuentas no pasan solas: habrá que llevarlas con `#yo=`.
- Iconos propios (**para todos** desde el 29 de diciembre, `PRU_OK.ic`, parches 132 y 133): trazo de la bolsa y la diana (contorno azul, relleno plano) con ideas de golf. Se dibujan en `tools/iconos/iconos.py` y en el juego están en `ICO`; `ICP` dice qué botón lleva cuál. La pausa, dos barras (los tees no gustaron). No se han usado iconos de terceros.
- Nombres: `feo()` rechaza los ofensivos al ponerlos y los tapa en las tablas. Al tocar un nombre en una tabla se puede ocultar o denunciar (correo a `MAIL`).
- Páginas de texto en español e inglés: `privacidad/`, `soporte/` y `reglas/` (las pide el App Store y se enlazan desde Ajustes).

## App de iPhone

- `app/`: proyecto Capacitor (`com.golfinger.app`) que mete la web dentro de una app. Pasos en `app/README.md`. La web no cambia: `app/scripts/copiar.js` hace los cambios al copiar.
- Dentro de la app existe `window.GAPP`: sin secretos de 3 toques, sin Instalar, escudos neutros y canciones con otro título. Los campos se llaman Centro Español, Pedreña y Club de Campo (`app/ajustes.json`, pedido por Álvaro el 25 de diciembre); la web mantiene los nombres reales.
- Vale para iPhone, iPhone Duo e iPad (en iPad, también tumbada). Game Center: The Challenge y los trofeos (`gcManda`, `gcReto`), con las fichas en `app/scripts/apple.js`.
- Se compila en GitHub Actions («App de iPhone»), con Xcode 27.1. Nunca envía a revisión: eso lo hacen los developers en App Store Connect.
- `app.json`: versión mínima de la app. Si se sube `minima`, las apps viejas piden actualizar.

## Patrocinio

- Patrocinador actual: **Traced**, con su logo en las repeticiones. Hay intención de extenderlo a más sitios; se hablará más adelante. Antes de añadir logos de terceros, confirmarlo con los developers.

## Panel de administración

- `/admin/` (`admin/index.html`, un solo archivo, sin librerías): contraseña comprobada en el servidor. Rehecho el 28 de diciembre. Secciones: Resumen, Jugadores, Journey, Campos, Partidas y grupos, Rendimiento, Redes y Sistema. Oscuro por defecto, con botón para pasar a claro.
- Todo lo que se ve se puede pulsar: `ind` (indicador), `hoja` (ficha de detalle), `cols`, `lineas`, `rosca`, `hbs` y `embudo` (gráficos). Un indicador nuevo sin ficha propia lleva al menos `q`, que explica qué mide.
- En el móvil (29 dic): barra abajo con Resumen, Jugadores, Journey, Redes y «Más», y cada sección partida en pestañas con `partes(sección, [[clave, nombre, html]])`; en el ordenador salen todas seguidas. Las fichas se cierran bajándolas con el dedo. Se puede poner en la pantalla de inicio (`admin/panel.webmanifest`).
- Redes, General: compara las dos cuentas con «×», veces lo normal en su propia red. Empareja el mismo vídeo por la hora de publicación, deduce el tema del texto (`TEX`; se corrige en la ficha y se guarda en `v.tema`) y separa por idioma. La edad, el sexo, el país y la ciudad de Instagram salen solos al llegar a 100 seguidores (`v.aud` de la fila `cuenta`, función `golf-redes`); TikTok no los da.
- Comprobaciones: `revisa()` busca los fallos gordos de cada sección con umbrales escritos en cada una; pintan el punto del menú y «Qué mirar hoy».
- Datos: `golf_panel`, `golf_panel_ux`, `golf_panel_sis` y `golf_panel_jug` (SQL en `supabase/panel_v2.sql`), y `golf_admin_social` para Redes. Una vuelta de 18 cuenta una vez (`golf.vueltas_v`), los hoyos de partidas cuentan (`golf.hoyos_v`) y todo va en hora de Madrid.
- Qué es cada cosa: «Jugadores», nombres que han terminado un hoyo. «Sesiones», veces que se juega un rato. «Visitas», veces que se abre la web, con o sin nombre (tabla `golf.visitas`, sin IP ni nombre, 90 días; las manda `VIS` en `index.html`, no en la app de iPhone).
- País por la conexión y dispositivo por `EQU` en el juego (`x-client-info: gf;dispositivo;zona horaria`). La zona horaria sirve para comprobar el país. Antes del 28 de diciembre los iPad salían como Mac.
- Jugadores, siempre por última conexión salvo que se elija otro orden. Señales de bot en `senales()`.
- Redes: Instagram se lee solo cada 6 horas con una clave que se pega en el panel (app de Meta «Golfinger panel», sin publicar; función `golf-redes`, SQL en `supabase/redes_auto.sql`; la clave vive en `golf.conf` y no se puede volver a leer). TikTok se lee igual (función `golf-tiktok`, SQL en `supabase/tiktok_auto.sql`) con la app «Golfinger panel» en modo de pruebas (Sandbox) y solo lectura: TikTok no aprueba apps de uso privado, así que nunca se manda a revisión; si la cortan, queda el CSV. Las apps de Meta y TikTok se llaman igual, «Golfinger panel». Las filas con `tipo='cuenta'` son la foto diaria de la cuenta, no publicaciones. Metricool gratis solo admite una marca y la usa PalomApp.

## Código

- El juego está en `index.html` (≈1 MB: físicas y fuentes); sin compilación y three.js desde jsDelivr. Los hoyos van en teselas (`campos/cn`, `campos/pe`, `campos/va`, `campos/cc`) que se bajan al jugarlas; la música en `musica/` y los golpes en `sonidos/`. Si se regenera una tesela, subir el `?v=` de `bajaTile`.
- Los cambios grandes se hacen con parches en `tools/patches/` (del 117 al 137: peso y rendimiento, anti-reinicio, repeticiones con cámaras, portada, equipo nuevo, reiniciar la vuelta, tipos de golpe, novedades, visitas para el panel y cuenta que no se pierde).
- `<script id="phys">` define `Golf` (físicas, ejecutable en Node). El swing se interpreta en `cross` y `hit`.
- El HUD es HTML superpuesto al canvas 3D.
- Documentación: `docs/FISICAS.md`, `docs/CAMPOS.md`, `docs/COLABORACION.md`, `tools/README.md`.
- Música del juego en `reto/` y en las carpetas de musica/navidad; Álvaro añade canciones en sus commits.

## Forma de trabajar

- `git pull` antes de empezar. Los cambios van directos a `main`, todos de golpe (decisión de los developers, 21 dic). Sin ramas ni pull requests salvo que se pida. Cada push a `main` despliega en Vercel: probar antes en local. Commits en español.
- **Lo que cambia el balance del juego no se publica** (pedido por Álvaro, 24 dic): va al modo pruebas para que lo pruebe él antes. Se abre con 3 toques seguidos en Aprender, en la home, o con `golfinger.vercel.app/?pruebas=1`; cada cambio tiene su interruptor, solo en ese móvil, y con algo encendido no se guarda ningún resultado. En el código: `PRU_OK` (lo publicado), `PRU` y `pru('nombre')`; la lista del panel es `PRUL`. Para publicar uno, ponerlo a 1 en `PRU_OK`. Ahora mismo: `app`, el approach nuevo de swing Real, y `ev`, el evento de la semana (en el panel se elige cuál).
- Publicar con `tools/publish.py`, no con `tools/web.py`.
- Probar en local con `python -m http.server 8765`. **En local el juego usa por defecto la base de datos real**: en pruebas automáticas, bloquear `*.supabase.co` o usar `?db=` con un proyecto de pruebas.
- Base de datos: Supabase, proyecto `drift-rush`, esquema `golf`, en la cuenta de Álvaro. Comparte organización con otros proyectos: no tocar sus tablas. Pendiente: cómo compartir el acceso entre los dos (opciones en `docs/COLABORACION.md`).

## Vídeos de marketing

- Diseño del primero (presentación): `docs/VIDEO_PRESENTACION.md`. `docs/VIDEO_PROMOCIONAL.md` es un intento anterior descartado: el resultado no gustó.
- Estilo: cartoon, muy dopamínico (stickers, pop-ups, cosas que entran y salen) pero con sentido, con buen hook. Que venda; no es una demo.
- Gameplay real grabado por los developers en el móvil.
- El primer vídeo lleva voz en off con ElevenLabs (chico, español de España, animada sin sonar excitada), además de música, efectos y rótulos. Montaje con Remotion. No usar Higgsfield ni OpenArt.
- Instagram: `golfinger_game`. Cierre de los vídeos: `golfinger.vercel.app`, y se puede decir «gratis».
- Música: siempre la del juego (tienen los derechos; los títulos con nombres de golfistas son bromas propias).
- Puede salir todo: campos, Competir, ropa y un adelanto de Navidad.
- Material bruto y renders fuera del repo.
