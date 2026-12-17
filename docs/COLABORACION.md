# Trabajar en equipo en Golfinger (Álvaro, Alfredo y Claude)

Objetivo: que cualquiera de los tres pueda continuar exactamente donde lo dejó otro, sin pisarse y sin romper la web pública.

## 1. Reglas básicas

1. **La fuente de la verdad es `main` en GitHub** (`Alvar-ios/GOLFINGER`). Lo que está ahí es lo que está publicado en https://golfinger.vercel.app (Vercel despliega cada push a `main`).
2. **Antes de empezar: traer lo último** (`git pull`). **Al terminar: subirlo** (rama + pull request, ver más abajo).
3. **Un solo archivo de juego**: `index.html`. Es grande (≈5 MB, con campos, música y fuentes incrustados). Para evitar conflictos de fusión, evitad editar el mismo bloque a la vez y haced cambios pequeños y frecuentes.
4. **Nunca dos personas sobre la misma parte a la vez.** Avisad en el chat de qué zona tocáis (físicas, un campo, Competir, base de datos…).

## 2. Flujo con Git

```bash
git clone https://github.com/Alvar-ios/GOLFINGER.git && cd GOLFINGER
git pull                                  # siempre primero
git switch -c alfredo/nombre-del-cambio   # una rama por cambio
# … editar, probar en local …
git add -A && git commit -m "Qué cambia y por qué"
git push -u origin alfredo/nombre-del-cambio
# abrir pull request en GitHub → revisión → merge a main (despliega solo)
```

- Mensajes de commit en español, describiendo el efecto para el jugador.
- Un pull request = un cambio. Si toca la base de datos, incluir el archivo SQL (sección 4).
- Después de que se fusione un PR: `git switch main && git pull`.
- Aviso sobre Vercel: puede que el despliegue de un commit hecho por Alfredo necesite que Álvaro lo apruebe o lo fusione. Si un push no despliega, avisad: no es un fallo del juego.

## 3. Probar en local

```bash
python3 -m http.server 8765        # en la carpeta del repo
# abrir http://localhost:8765/index.html
```

Las pruebas automáticas (`tools/tests/`) usan Playwright y cargan `http://127.0.0.1:8765/index.html` por defecto. Para probar la web publicada: `GOLF_URL=https://golfinger.vercel.app/ python3 tools/tests/…`.

### Cómo trabaja Claude con el repo
Claude tiene una carpeta de trabajo con parches `tools/patches/patchNN.py` que parten de una copia del HTML. **Para que Claude continúe sobre lo que haga Alfredo**, Claude debe empezar cada sesión así:

1. `git pull` del repo.
2. Copiar el `index.html` del repo como nueva base versionada (`vNN.html`) y escribir el siguiente parche sobre esa base.
3. Publicar con `python3 tools/publish.py index.html ../GOLFINGER/index.html`, que es **idempotente** (si el HTML ya trae las etiquetas de cabecera, no las duplica).

Alfredo puede editar `index.html` directamente a mano; no necesita parches.

## 4. Base de datos (Supabase)

### Qué hay
La base del juego está en el proyecto Supabase `drift-rush` (esquema privado `golf`; el juego llama a funciones públicas `golf_*` con la clave publicable). En `supabase/` están:

- `schema.sql`: tablas, restricciones, índices, funciones, disparador y permisos (sin datos de usuarios).
- `seed.sql`: datos de referencia (par/hándicap de los 36 hoyos, Course Rating y Slope) y la fila `salt` de `golf.conf`.

### Por qué NO invitar a Alfredo a la cuenta de Supabase de Álvaro
En la misma organización de Supabase (`Alvar-ios`) están `drift-rush` y **PalomApp** (la app de finanzas). Invitar a Alfredo a la organización le daría acceso a esos proyectos. Lo seguro es separar.

### Opción A — recomendada para desarrollar: cada uno su base de pruebas
Cada desarrollador crea **su propio proyecto Supabase gratuito** y trabaja contra él:

1. Crear un proyecto nuevo en https://supabase.com (cuenta propia).
2. SQL editor → pegar y ejecutar `supabase/schema.sql`, y después `supabase/seed.sql`.
3. Copiar la URL del proyecto y la **clave publicable** (Settings → API Keys).
4. Abrir el juego en local con: `http://localhost:8765/index.html?db=https://TU-PROYECTO.supabase.co,TU_CLAVE_PUBLICABLE`. Se recuerda en ese navegador; `?db=off` vuelve a la base real.
   - Esto **solo funciona en `localhost`**. En la web pública ningún enlace puede cambiar la base de datos (así nadie puede robar códigos personales con un enlace trampa).

Así nadie toca los datos reales (jugadores, rondas, grupos) mientras prueba.

### Opción B — para cambios en la base real
Los cambios de estructura se **escriben como archivos SQL en `supabase/migrations/AAAAMMDD_nombre.sql`**, se revisan en el pull request y los aplica Álvaro (o Claude, a petición suya) al proyecto real. Después se actualiza `supabase/schema.sql` para que refleje el estado final. Así la base real y el repo no se desincronizan.

Reglas de la base real:
- No tocar las tablas de Drift Rush ni de PalomApp.
- Toda tabla nueva con RLS activado y sin políticas; el acceso va por funciones `SECURITY DEFINER` en `public` llamadas `golf_*` con permiso para `anon`.
- Cualquier cambio que borre datos se confirma antes con Álvaro.

### Opción C — a medio plazo (si queréis acceso conjunto a la base real)
Mover el golf a **su propio proyecto Supabase dentro de una organización nueva** solo para Golfinger, e invitar allí a Alfredo (rol Developer). Requiere: crear el proyecto, ejecutar `schema.sql` + `seed.sql`, **migrar los datos** (jugadores, rondas, grupos), cambiar la URL y la clave del juego y avisar a los jugadores. Se puede hacer, pero cambia lo que ya funciona: hacedlo solo si queréis que Alfredo administre la base real. Álvaro decide.

## 5. Qué hay que hacer ahora (lista)

**Álvaro:**
- [ ] Invitar a Alfredo a GitHub: repo → Settings → Collaborators → Add people.
- [ ] Decidir A, B o C para la base de datos (A + B recomendado).
- [ ] Si Alfredo va a ver despliegues de Vercel, invitarlo desde Vercel (opcional; no hace falta para programar).

**Alfredo:**
- [ ] Clonar el repo y leer `docs/FISICAS.md` y `docs/CAMPOS.md`.
- [ ] Crear su proyecto Supabase de pruebas y ejecutar `schema.sql` + `seed.sql` (opción A).
- [ ] Trabajar en ramas y abrir pull requests.

**Claude:**
- [ ] Antes de cada cambio, `git pull` y rebasar sobre el `index.html` del repo.
- [ ] Publicar con `tools/publish.py` y verificar el despliegue buscando una cadena que solo exista en la versión nueva.
- [ ] Aplicar a la base real las migraciones aprobadas y actualizar `supabase/schema.sql`.

## 6. Datos útiles

| Cosa | Valor |
|---|---|
| Repo | `Alvar-ios/GOLFINGER` (público), rama `main` |
| Web | https://golfinger.vercel.app |
| Vercel | proyecto `golfinger`, equipo `steveunemployeds-projects` |
| Supabase real | proyecto `drift-rush` (`ejneuibfdtawgaykxbko`), esquema `golf` |
| Clave en el código | publicable (pública por diseño); **nunca** subir claves secretas ni `service_role` |
