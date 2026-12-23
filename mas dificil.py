print("pequeño jarvis, ahora probando cositas mas dificiles ohsiohsi")
# para hacer que jarvis reproduzca musica vas a tener que ir a spotify for developers y copiar tus client id y secret. por motivos de seguridad no voy a poner mis id aca
from datetime import datetime
import importlib
import os
import re
import webbrowser
from urllib.parse import quote_plus
import subprocess
import asyncio
import edge_tts

try:
    spotipy = importlib.import_module("spotipy")
    SpotifyOAuth = getattr(importlib.import_module("spotipy.oauth2"), "SpotifyOAuth")

    sp = spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            client_id="CLIENT_ID_ACA",
            client_secret="CLIENT_SECRET_ACA",
            redirect_uri="http://127.0.0.1:8888/callback",
            scope="user-modify-playback-state user-read-playback-state"
        ),
        requests_timeout=15
    )
except (ImportError, ModuleNotFoundError):
    sp = None


def limpiar_para_voz(texto):
    texto = re.sub(r"[\U00010000-\U0010ffff\u2600-\u27BF\uFE0F\u200D]", "", texto)
    texto = texto.replace("/", " ")  
    return texto.strip()


def hablar(texto):
    print("Jarvis:", texto)  
    texto_voz = limpiar_para_voz(texto) 

    if not texto_voz:
        return

    try:
        async def generar_audio():
            comunicador = edge_tts.Communicate(
                texto_voz,
                voice="es-US-AlonsoNeural",
                rate="+20%",
                pitch="+3Hz"
            )
            await comunicador.save("voz.mp3")

        asyncio.run(generar_audio())
        subprocess.run(["mpg123", "-q", "voz.mp3"])
        if os.path.exists("voz.mp3"):
            os.remove("voz.mp3")
    except Exception as e:
        print("(No pude hablar:", e, ")")


def preguntar(texto):
    hablar(texto)
    return input("Yo: ")


memoria = {}
recuerdos = []

apps = {
    "firefox": ["firefox"],
    "chrome": ["google-chrome"],
    "spotify": ["flatpak", "run", "com.spotify.Client"],
    "calculadora": ["kcalc"],
    "archivos": ["dolphin"],
    "terminal": ["konsole"],
    "camara": ["kamoso"]
}

with open("recuerdos.txt", "r") as archivo:
    for linea in archivo:
        recuerdos.append(linea.strip())

with open("implementaciones.txt", "r") as archivo:
    for linea in archivo:
        recuerdos.append(linea.strip())


def obtener_hora():
    return datetime.now().strftime("%H:%M")


while True:
    comando = input("Yo: ").lower().strip()

    print("DEBUG:", comando)

    if comando == "holi":
        hablar("HOLIIIIII")

    elif comando.startswith("acordate "):
        recuerdo = comando.replace("acordate ", "", 1)

        recuerdos.append(recuerdo)

        with open("recuerdos.txt", "a") as archivo:
            archivo.write(recuerdo + "\n")

        hablar("lo recordaré :)")

    elif comando == "mostrar recuerdos":
        if len(recuerdos) == 0:
            hablar("ME BORRASTE LOS RECUERDOS, COMO VOY A RECORDAR ALGO??? :(")
        else:
            hablar("estos son mis recuerdos")
            for recuerdo in recuerdos:
                print("-", recuerdo)

    elif comando.startswith("buscar en spotify "):
        cancion = comando.replace("buscar en spotify ", "", 1).strip()

        if cancion:
            enlace = "spotify:search:" + quote_plus(cancion)

            subprocess.Popen(
                ["xdg-open", enlace],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True
            )

            hablar(f"buscando {cancion} en Spotify 🎵")
        else:
            hablar("pero decime qué canción querés 😭")

    elif comando.startswith("poner "):
        cancion = comando.replace("poner ", "", 1).strip()

        if not cancion:
            hablar("pero decime qué canción querés 😭")
            continue

        if sp is None:
            hablar("falta instalar Spotipy para usar Spotify 😅")
            continue

        try:
            resultados = sp.search(q=cancion, type="track", limit=1)
            tracks = resultados["tracks"]["items"]

            if not tracks:
                hablar("no encontré esa canción :(")
                continue

            track = tracks[0]
            uri = track["uri"]
            nombre = track["name"]
            artista = track["artists"][0]["name"]

            dispositivos = sp.devices()["devices"]

            if not dispositivos:
                hablar("abrí Spotify primero así lo detecto 😅")
            else:
                dispositivo = next((d for d in dispositivos if d["is_active"]), dispositivos[0])
                sp.start_playback(device_id=dispositivo["id"], uris=[uri])
                hablar(f"reproduciendo {nombre} de {artista} 🎵")

        except Exception as e:
            hablar("Spotify tardó mucho o tiró un error 😅")
            print("Detalle del error:", e)

    elif comando.startswith("buscar "):
        busqueda = comando.replace("buscar ", "", 1)

        if busqueda:
            url = "https://www.google.com/search?q=" + quote_plus(busqueda)
            webbrowser.open(url)
            hablar(f"buscando {busqueda} :)")
        else:
            hablar("pero qué querés que busque? 😭")

    elif comando == "que boludo":
        hablar("ey no me digas boludo, soy un pequeño bot :(")

    elif comando == "nombre":
        hablar("soy Jarvis :)")

    elif comando == "hora":
        hablar(f"Son las {obtener_hora()}")

    elif comando == "salir":
        hablar("chau, creo...")
        break

    elif comando.startswith("mi color favorito es "):
        color = comando.replace("mi color favorito es ", "", 1)
        memoria["color"] = color
        hablar("lo recordaré")
        print(memoria)

    elif comando == "cual es mi color favorito":
        hablar(memoria.get("color", "todavía no me lo dijiste :("))

    elif comando == "eso no es un color":
        hablar("oh... bueno, no es un color, pero lo recordaré igual :)")

    elif comando == "edad":
        hablar("ya no son mas 5 minutos... ahora tengo semanas. que rapido pasa el tiempo...")

    elif comando == "ostia":
        hablar("OSTIA TIOOOOOO")

    elif comando.startswith("abrir "):
        app = comando.replace("abrir ", "", 1)

        if app in apps:
            try:
                subprocess.Popen(
                    apps[app],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True
                )

                hablar(f"abriendo {app} :)")

            except FileNotFoundError:
                hablar("no encuentro esa aplicación :(")
        else:
            hablar("todavía no conozco esa aplicación")

    elif comando == "borrar recuerdos":
        hablar("NOOOOO MIS RECUERDOSSS :(")
        recuerdos.clear()
        with open("recuerdos.txt", "w"):
            pass

    elif comando.startswith("olvidar "):
        recuerdo_a_borrar = comando.replace("olvidar ", "", 1)

        if recuerdo_a_borrar in recuerdos:
            recuerdos.remove(recuerdo_a_borrar)

            with open("recuerdos.txt", "w") as archivo:
                for recuerdo in recuerdos:
                    archivo.write(recuerdo + "\n")

            hablar("okk, ya no me acuerdo de eso")
        else:
            hablar("no tengo ese recuerdo")

    elif comando == "que podes hacer":
        hablar("Esto es todo lo que puedo hacer")
        print("- holi → te saludo")
        print("- hora → muestro la hora")
        print("- nombre → digo mi nombre")
        print("- edad → digo mi edad")
        print("- acordate [texto] → guardo recuerdos")
        print("- mostrar recuerdos → muestro mis recuerdos")
        print("- borrar recuerdos → borra mis recuerdos :(")
        print("- poner [canción] → reproduzco música en Spotify")
        print("- ostia → OSTIA TIOOOOOO")
        print("- salir → cierra el programa")
        print("- abrir [nombre de la app] → abre una aplicación")
        print("- mi color favorito es [color] → guardo tu color favorito")
        print("- calcular → hago operaciones matemáticas")

    elif comando == "calcular":
        hablar("NOOOOOOO, MATEMATICA NOOOO😔😔")

        while True:
            try:
                num1 = float(preguntar("decime el primer número"))
                break
            except ValueError:
                hablar("eso no parece un número😭, intentemos de nuevo")

        while True:
            try:
                num2 = float(preguntar("decime el segundo número"))
                break
            except ValueError:
                hablar("eso no parece un número😭😭, intentemos de nuevo")

        operacion = preguntar("qué operación querés hacer? más, menos, por o dividido")

        if operacion == "+":
            hablar(f"el resultado es {num1 + num2}")
        elif operacion == "-":
            hablar(f"el resultado es {num1 - num2}")
        elif operacion == "*":
            hablar(f"el resultado es {num1 * num2}")
        elif operacion == "/":
            if num2 == 0:
                hablar("flaco, no podés dividir por 0😭")
            else:
                hablar(f"el resultado es {num1 / num2}")
        else:
            hablar("eh???? eso no es una operación😔")

    elif comando == "anotar":
        texto = preguntar("qué querés que anote?")

        with open("notas.txt", "a") as archivo:
            archivo.write(texto + "\n")

        hablar("anotadoo")

    else:
        hablar("no entendi una ostia lo que dijiste porque no esta en mis comandos. Pero podes sugerirme cosas para implementar.")
        texto = preguntar("qué me sugerís?")

        with open("implementaciones.txt", "a") as archivo:
            archivo.write(texto + "\n")

        hablar("ok, lo anoté. gracias por la sugerencia :)")
