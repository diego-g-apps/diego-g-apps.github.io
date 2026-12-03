#!/usr/bin/env python3
"""Genera el sitio igual que build.py, con las ampliaciones de extensiones abajo.

Uso (desde la carpeta raíz del sitio):
    python3 _fuente/generar.py

build.py y textos.py están marcados como solo lectura en este PC; las novedades
se añaden aquí sin tocarlos:
  - "permisos": ["VIBRATE"] en una app "sin_red": la sección de permisos explica que
    solo declara la vibración (Master of Zigzag), en lugar de «no declara ningún permiso».
  - En las apps sin anuncios, «Tus derechos» no menciona los datos de anuncios.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build  # noqa: E402
from textos import T  # noqa: E402

T["es"]["s_perm_vibrate"] = (
    "El único permiso que declara es <code>VIBRATE</code>, para que el teléfono vibre en algunos "
    "momentos del juego, por ejemplo al chocar o caer (puedes desactivarlo en las opciones del juego). "
    "No pide Internet, ubicación, cámara, micrófono, contactos, fotos ni archivos.")
T["en"]["s_perm_vibrate"] = (
    "The only permission it declares is <code>VIBRATE</code>, so the phone can vibrate at some "
    "moments of the game, for example when you crash or fall (you can turn it off in the game options). "
    "It does not request Internet, location, camera, microphone, contacts, photos or files.")
T["it"]["s_perm_vibrate"] = (
    "L'unica autorizzazione dichiarata è <code>VIBRATE</code>, per far vibrare il telefono in alcuni "
    "momenti del gioco, ad esempio quando ti schianti o cadi (puoi disattivarla nelle opzioni del gioco). "
    "Non chiede Internet, posizione, fotocamera, microfono, contatti, foto né file.")
T["pt"]["s_perm_vibrate"] = (
    "A única permissão declarada é <code>VIBRATE</code>, para o telefone vibrar em alguns "
    "momentos do jogo, por exemplo quando você bate ou cai (você pode desativá-la nas opções do jogo). "
    "Não pede Internet, localização, câmera, microfone, contatos, fotos nem arquivos.")

# Frase de «Tus derechos» que solo tiene sentido en apps con AdMob.
FRASE_ANUNCIOS = {
    "es": (", para los datos de anuncios puedes usar las opciones de consentimiento de la app y las herramientas de Google.",
           ", tus datos de juego se quedan en tu teléfono y puedes borrarlos tú."),
    "en": (", for advertising data you can use the app's consent options and Google's tools.",
           ", your game data stays on your phone and you can delete it yourself."),
    "it": (", per i dati pubblicitari puoi usare le opzioni di consenso dell'app e gli strumenti di Google.",
           ", i tuoi dati di gioco restano sul tuo telefono e puoi cancellarli tu."),
    "pt": (", para os dados de anúncios você pode usar as opções de consentimento do aplicativo e as ferramentas do Google.",
           ", seus dados de jogo ficam no seu telefone e você mesmo pode excluí-los."),
}

_politica_original = build.politica


def politica(app, lang, sitio):
    pagina = _politica_original(app, lang, sitio)
    if app["tipo"] != "admob" and "VIBRATE" in app.get("permisos", []):
        t = T[lang]
        if t["s_perm_none"] not in pagina:
            raise SystemExit(f"{app['slug']} ({lang}): no encuentro el texto de permisos a sustituir")
        pagina = pagina.replace(t["s_perm_none"], t["s_perm_vibrate"])
    if app["tipo"] != "admob" and app.get("permisos") is not None:
        viejo, nuevo = FRASE_ANUNCIOS[lang]
        viejo = build.e(viejo, quote=False) if viejo not in pagina else viejo
        if viejo not in pagina:
            raise SystemExit(f"{app['slug']} ({lang}): no encuentro la frase de anuncios en «Tus derechos»")
        pagina = pagina.replace(viejo, nuevo)
    return pagina


build.politica = politica

if __name__ == "__main__":
    sys.exit(build.main())
