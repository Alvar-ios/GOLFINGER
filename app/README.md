# Golfinger para iPhone, iPad e iPhone Duo

La app es el mismo juego de la web metido en [Capacitor](https://capacitorjs.com): `scripts/copiar.js` copia `index.html` y sus archivos a `app/www`, mete three.js dentro (Apple no deja bajar código de fuera) y avisa al juego con `window.GAPP`. No hace falta un Mac: compila GitHub Actions (`.github/workflows/ios.yml`).

| Qué | Dónde |
| --- | --- |
| Vibración, compartir, copia de seguridad del jugador, enlaces | `nativo-src.js` |
| Pantalla completa y gesto de inicio | `ios/App/App/SceneDelegate.swift` |
| Permisos, idiomas y esquema `golfinger://` | `ios/App/App/Info.plist` |
| Manifiesto de privacidad | `ios/App/App/PrivacyInfo.xcprivacy` |
| Icono (vector) | `icono/icono-app.svg` |
| Game Center (clasificaciones y logros) | `scripts/apple.js`, `gamecenter/` y, en el juego, `gcManda` y `gcReto` |
| Evento dentro de la app | `evento/evento.json` y sus dos imágenes |
| Textos de la ficha | `ios/App/fastlane/metadata/` |
| Nombres de los campos en la app («reales» o «neutros»: Centro Español, Pedreña y Club de Campo) | `ajustes.json` |

## Probar en local

```
cd app && npm ci && npm run copiar      # deja el juego en app/www
npx cap sync ios                        # solo si vas a abrirlo en Xcode
```

Cada push que toque `app/` comprueba que compila. Para verla en un iPhone simulado: Actions, «App de iPhone», Run workflow, «probar en el simulador»; las capturas quedan en la ejecución, en el artefacto «simulador».

## Subirla al App Store

1. **Crear la app** en [App Store Connect](https://appstoreconnect.apple.com): Apps, +, Nueva app. Plataforma iOS, idioma principal inglés (EE. UU.), identificador `com.golfinger.app`, SKU `golfinger`. El identificador se crea antes en developer.apple.com, Identifiers, +, App IDs, sin capacidades extra. **No se puede cambiar después de la primera subida.**
2. **Secretos** en este repositorio (Settings, Secrets and variables, Actions). Son los mismos cuatro que ya usa PalomApp:
   - `APPLE_TEAM_ID`: developer.apple.com, Membership.
   - `ASC_KEY_ID`, `ASC_ISSUER_ID` y `ASC_KEY_P8`: App Store Connect, Usuarios y acceso, Integraciones, claves de la API. Rol «Gestor de apps» con acceso a certificados. El `.p8` se descarga una sola vez.
3. **Subir a TestFlight**: Actions, «App de iPhone», Run workflow, con la versión.
4. **Textos de la ficha**: el mismo workflow, opción «textos de la ficha». Capturas y vídeo se suben a mano.
5. **Privacidad de la app** (App Store Connect, a mano): además de lo que ya hay, marcar «Ubicación aproximada», vinculada al usuario, sin rastreo, para analíticas y funcionamiento de la app. Es el país de conexión, que se guarda junto al jugador.
6. **Game Center y evento**: el mismo workflow, opciones «Game Center» y «evento». Crea lo que falte y no toca lo que ya hay. Los logros salen de la lista de trofeos (`TRO`).
7. **Borrador de envío**: opción «borrador de envío». Mete la versión, Game Center y el evento, sin enviar nada. China continental está quitada de la disponibilidad: pide licencias propias y bloquea el envío.
8. **Enviar a revisión**: a mano en App Store Connect. El workflow nunca lo hace.

## Antes de cada versión

Los resultados de la app cuentan en la misma clasificación que los de la web, así que si cambian las físicas hay que sacar versión. `app.json` (en la raíz) dice cuál es la versión mínima: si la app es más vieja, el juego pide actualizar.
