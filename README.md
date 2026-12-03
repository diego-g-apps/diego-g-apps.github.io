# Políticas de privacidad – Diego G Apps

Web estática (HTML + CSS, sin servidor, sin cookies y sin scripts) publicada gratis con **GitHub Pages**
en **https://diego-g-apps.github.io** (repositorio `diego-g-apps/diego-g-apps.github.io`).

Cada app tiene su política en **español, inglés, italiano y portugués**. La raíz incluye también
`app-ads.txt` para AdMob.

## Direcciones

| Idioma | Portada | Contacto | Política de cada app |
|---|---|---|---|
| Español | `/` | `/contacto.html` | `/privacy/<app>.html` ← la que va en Google Play |
| Inglés | `/en/` | `/en/contact.html` | `/en/privacy/<app>.html` |
| Italiano | `/it/` | `/it/contatti.html` | `/it/privacy/<app>.html` |
| Portugués | `/pt/` | `/pt/contato.html` | `/pt/privacy/<app>.html` |

No cambies las rutas en español ni en italiano: ya están puestas en Google Play.

## Estructura

```
app-ads.txt                 Vendedores autorizados de AdMob (una línea, vale para todas las apps)
index.html, contacto.html   Español (raíz)
en/, it/, pt/               Los otros idiomas
privacy/<app>.html          Políticas en español
assets/css/styles.css       Estilos
assets/img/<app>.png        Iconos de las apps (128×128)
assets/img/favicon.svg      Icono de la pestaña del navegador
_fuente/sitio.json          Nombre del desarrollador, correo, dirección de la web y fecha de actualización
_fuente/apps.json           Datos de cada app en los 4 idiomas
_fuente/textos.py           Todos los textos de la web en los 4 idiomas
_fuente/build.py            Genera todas las páginas a partir de los archivos anteriores (solo lectura en este PC)
_fuente/generar.py          Ejecuta build.py con las ampliaciones nuevas (usar este)
```

Las carpetas que empiezan por `_` **no se publican** (GitHub Pages las ignora).

## Regenerar las páginas

```
python3 _fuente/generar.py
```

`build.py` y `textos.py` están marcados como solo lectura en este PC: las novedades (permiso de vibración,
texto de «Tus derechos» en apps sin anuncios) se añaden en `generar.py` sin tocarlos. No necesita instalar nada. El script comprueba que cada app tenga sus textos en los 4 idiomas y su icono.

## Añadir una app nueva

1. Revisar el proyecto y el AAB: permisos del manifiesto, SDK incluidos (AdMob, Firebase…), acceso a
   Internet, qué se guarda en `user://` y si abre enlaces externos.
2. Añadir un bloque en `_fuente/apps.json` copiando uno existente, con los textos en `es`, `en`, `it` y `pt`:
   - `"tipo": "admob"` si muestra anuncios de AdMob con el formulario de consentimiento de Google (UMP).
     Rellenar `anuncio` y `boton_privacidad`.
   - `"tipo": "sin_red"` si **no** tiene permiso de Internet ni SDK de terceros.
     Si declara solo la vibración, añadir `"permisos": ["VIBRATE"]` (la política lo explica).
   - `"anuncios_g": true` si la app limita los anuncios a contenido para todos los públicos.
   - `"enlaces_externos": true` si la app abre enlaces a webs externas.
   - `"en_desarrollo": true` si aún no está publicada.
   - `"icono": false` si todavía no tiene icono (se muestran sus iniciales).
   - `"copia_android": true` si el juego permite la copia de seguridad de Android (`allowBackup`) y
     ofrece conservar los datos al desinstalar. La política lo explica en «Datos que la app guarda».
   - `"fecha_iso"` en una app usa esa fecha de actualización solo para su política (si no, la de `sitio.json`).
   - Si la app usa algo distinto (Firebase, compras, cuentas, ubicación…), hay que ampliar `build.py` y
     `textos.py` con una sección nueva. No reutilices un tipo que no describa la realidad.
3. Poner el icono en `assets/img/<slug>.png` (128×128) y quitar `"icono": false`.
4. Cambiar `fecha_iso` en `sitio.json`, ejecutar `python3 _fuente/generar.py`, revisar y publicar.

## Cuándo actualizar una política

Cuando una versión nueva añade o quita anuncios, SDK de terceros, permisos, cuentas, compras, multijugador
online o envío de datos a un servidor, o cambia el público objetivo. Después hay que revisar también el
formulario **Seguridad de los datos** de esa app en Play Console.

**Inca Chess:** desde la versión 0.2.3 (código 4) lleva AdMob: banner abajo solo en el menú principal, contenido de anuncios G, formulario UMP y botón «Privacidad de anuncios». El modo online sigue desactivado; si se activa, hay que ampliar la política antes de publicar esa versión.

**Alpaca Racing:** desde la versión 0.2.0 (código 2) lleva AdMob: banner abajo solo en el menú principal, contenido de anuncios G, formulario UMP y botón «Privacidad de anuncios». Sin copia de seguridad de Android.

**Mr. Hero: Greek Myths:** la versión 0.4.0 lleva AdMob (banner en el menú principal e intersticial cada 2
derrotas al pulsar «Reintentar»), contenido de anuncios G, copia de seguridad de Android activada y opción de
conservar los datos al desinstalar. Al exportar su primer AAB, comprobar que los permisos del manifiesto coinciden
con la tabla de la política (son los mismos del SDK de Google que en Crucigrama de Jergas).

**Master of Zigzag:** la versión 2.0.0 (código 1000104) no tiene Internet, anuncios ni SDK de terceros. Solo declara
el permiso `VIBRATE` (vibración al chocar o caer, desactivable en Opciones) y guarda en el teléfono ajustes, progreso
y estadísticas (`user://saves`). Sin copia de seguridad de Android. Si una versión futura añade AdMob, cambiar su
`"tipo"` a `"admob"` y revisar la política y el formulario de Seguridad de los datos antes de publicarla.
