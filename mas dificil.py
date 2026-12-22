print("pequeño jarvis, ahora probando cositas mas dificiles ohsiohsi")

from datetime import datetime
import os

import webbrowser
from urllib.parse import quote_plus

import subprocess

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
        print("Jarvis: HOLIIIIII")

    elif comando.startswith("acordate "):
        recuerdo = comando.replace(
            "acordate ",
            ""
        )

        recuerdos.append(recuerdo)

        with open("recuerdos.txt", "a") as archivo:
            archivo.write(recuerdo + "\n")

        print("Jarvis: lo recordaré :)")

    elif comando == "mostrar recuerdos":
        if len(recuerdos) == 0:
            print("ME BORRASTE LOS RECUERDOS, COMO VOY A RECORDAR ALGO??? :(")

        else:
            print("Jarvis: estos son mis recuerdos")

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

            print(f"Jarvis: buscando {cancion} en Spotify 🎵")

        else:
            print("Jarvis: pero decime qué canción querés 😭")

    elif comando.startswith("buscar "):
        busqueda = comando.replace("buscar ", "", 1)

        if busqueda:
            url = "https://www.google.com/search?q=" + quote_plus(busqueda)

            webbrowser.open(url)

            print(f"Jarvis: buscando {busqueda} :)")

        else:
            print("Jarvis: pero qué querés que busque? 😭")


    elif comando == "que boludo":
        print("Jarvis: ey no me digas boludo, soy un pequeño bot :(")

    elif comando == "nombre":
        print("Jarvis: soy Jarvis :)")

    elif comando == "hora":
        print("Jarvis:", obtener_hora())

    elif comando == "salir":
        print("Jarvis: chau, creo...")
        break

    elif comando.startswith("mi color favorito es "):
        color = comando.replace("mi color favorito es ", "", 1)
        memoria["color"] = color
        print("Jarvis: lo recordaré")
        print(memoria)

    elif comando == "cual es mi color favorito":
        print("Jarvis:", memoria.get("color", "todavía no me lo dijiste :("))

    elif comando == "eso no es un color":
        print("Jarvis: oh... bueno, no es un color, pero lo recordaré igual :)")

    elif comando == "edad":
        print("Jarvis:ya no son mas 5 minutos... ahora tengo semanas. que rapido pasa el tiempo...")

    elif comando == "ostia":
        print("Jarvis: OSTIA TIOOOOOO")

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

                print(f"Jarvis: abriendo {app} :)")

            except FileNotFoundError:
                print("Jarvis: no encuentro esa aplicación :(")

        else:
            print("Jarvis: todavía no conozco esa aplicación")

    elif comando == "borrar recuerdos":
        print("Jarvis: NOOOOO MIS RECUERDOSSS :(")
        recuerdos.clear()
        with open("recuerdos.txt", "w"):
            pass
    
    elif comando.startswith("olvidar "):
        recuerdo_a_borrar = comando.replace("olvidar ", "")

        if recuerdo_a_borrar in recuerdos:
            recuerdos.remove(recuerdo_a_borrar)

            with open("recuerdos.txt", "w") as archivo:
                for recuerdo in recuerdos:
                    archivo.write(recuerdo + "\n")

            print("Jarvis: okk, ya no me acuerdo de eso")
        else:
            print("Jarvis: no tengo ese recuerdo")

    elif comando == "que podes hacer":
        print("- holi → te saludo")
        print("- hora → muestro la hora")
        print("- nombre → digo mi nombre")
        print("- edad → digo mi edad")
        print("- acordate que... → guardo recuerdos")
        print("- mostrar recuerdos → muestro mis recuerdos")
        print("- olvidar todo → borra mis recuerdos :(")
        print("- ostia → OSTIA TIOOOOOO")
        print("- salir → cierra el programa")
        print("- abrir [nombre de la app] → abre una aplicación")
        print("- mi color favorito es [color] → guardo tu color favorito")
        print("- calcular → hago operaciones matemáticas")

    elif comando == "calcular":
        print("Jarvis: NOOOOOOO, MATEMATICA NOOOO😔😔")

        while True:
            try:
                num1 = float(input("Jarvis: decime el primer número: "))
                break
            except ValueError:
                print("Jarvis: eso no parece un número😭")
                print("Jarvis: intentemos de nuevo")

        while True:
            try:
                num2 = float(input("Jarvis: decime el segundo número: "))
                break
            except ValueError:
                print("Jarvis: eso no parece un número😭😭")
                print("Jarvis: intentemos de nuevo")

        operacion = input(
            "Jarvis: qué operación querés hacer? (+ - * /): "
        )

        if operacion == "+":
            print(f"Jarvis: el resultado es {num1 + num2}")
        elif operacion == "-":
            print(f"Jarvis: el resultado es {num1 - num2}")
        elif operacion == "*":
            print(f"Jarvis: el resultado es {num1 * num2}")
        elif operacion == "/":
            if num2 == 0:
                print("Jarvis: flaco, no podés dividir por 0😭")
            else:
                print(f"Jarvis: el resultado es {num1 / num2}")
        else:
            print("Jarvis: eh???? eso no es una operación😔")

    elif comando == "anotar":
        texto = input(
            "Jarvis: qué querés que anote?: "
        )

        with open("notas.txt", "a") as archivo:
            archivo.write(texto + "\n")

        print("Jarvis: anotadoo")

    else:
        print("Jarvis: no entendi una ostia lo q dijiste xq no esta en mis comandos :(. PERO PODES SUGERIRME COSAS PARA IMPLEMENTAR.")
        texto = input(
            "Jarvis: qué me sugeris?: "
        )

        with open("implementaciones.txt", "a") as archivo:
            archivo.write(texto + "\n")

        print("Jarvis: ok, lo anoté. gracias por la sugerencia :)")
