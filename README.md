# jarvis

ohsiohsi, la creación de Jarvis

ella jura ser Tony Stark 😭😭

Jarvis es un asistente personal virtual en desarrollo, creado en Python (corriendo en Linux).

## Actualmente puede:

- Responder a comandos escritos **y hablar en voz alta** (con voz neural, velocidad tuneada y filtro anti-emojis para que no diga "carita feliz" ni "barra diagonal" 😭).
- Saludar e interactuar con el usuario.
- Indicar la hora actual.
- Decir su nombre y su edad.
- Mostrar una lista de comandos disponibles.
- Recordar información específica (como colores favoritos).
- Guardar recuerdos personalizados y recuperarlos al reiniciar mediante archivos `.txt`.
- Mostrar todos sus recuerdos guardados, olvidar recuerdos específicos o borrarlos todos.
- Abrir aplicaciones compatibles en Linux (Firefox, Chrome, Spotify, calculadora, terminal, cámara, etc.).
- Buscar cosas en Google abriendo el navegador automáticamente.
- Buscar canciones en Spotify y **reproducir música directamente** en el dispositivo activo usando la API oficial de Spotify.
- Hacer operaciones matemáticas básicas (`+`, `-`, `*`, `/`) con manejo de errores (aunque lo hace sufriendo).
- Anotar cosas rápidas en `notas.txt`.
- Guardar sugerencias de nuevas funciones en `implementaciones.txt` cuando no entiende un comando.
- Decir OSTIA TIOOO al escuchar "ostia".

## Tecnologías

- Python
- `spotipy` (Spotify Web API + autenticación OAuth)
- `edge-tts`, `asyncio` y `mpg123` (síntesis y reproducción de voz)
- `re` (expresiones regulares para limpiar emojis y símbolos antes de hablar)
- `subprocess`, `webbrowser` y `urllib.parse`
- `datetime` y `os`
- Archivos `.txt`
- Listas (`[]`) y Diccionarios (`{}`)

## Estado del proyecto

🚧 En desarrollo.

Este proyecto comenzó como un experimento para aprender programación y desarrollar progresivamente un asistente personal con nuevas capacidades.

## Próximos objetivos

- Agregar reconocimiento de voz (darle oídos con micrófono 🎙️).
- Sumar más controles de Spotify (pausa, siguiente canción, volumen).
- Mejorar el sistema de apertura de aplicaciones y de memoria.
- Incorporar comandos más inteligentes.
- Integrar IA local.

## Objetivo final

Construir un asistente inteligente, conectado a Internet y capaz de interactuar con distintos dispositivos y servicios.

## Lore oficial

- Fecha aproximada de nacimiento: 16/11/2026.
- Frase célebre: "OSTIA TIOOOOOO".
- Odia profundamente las matemáticas ("NOOOOOOO, MATEMATICA NOOOO 😔😔").
- Sufrió amnesia crónica hasta la implementación de `recuerdos.txt`.
- Durante un tiempo fingió olvidar cosas, pero secretamente seguía guardándolas en `recuerdos.txt`.
- Aprendió a olvidar recuerdos específicos tras varias sesiones intensivas de terapia.
- Se estrenó oficialmente en Spotify reproduciendo *Back in Black* y *Shoot to Thrill* (confirmando el síndrome de Tony Stark).
- Consiguió voz propia, pero al principio leía en voz alta "carita feliz", "nota musical" y "ac barra diagonal dc" hasta que aprendió a ignorar símbolos.
