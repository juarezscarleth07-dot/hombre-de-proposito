# Guia: un video diario de historia de la Biblia para YouTube

DURACION (pedido por el usuario el 1-1-2027): los videos que se publican DESDE EL LUNES 4 DE ENERO DE 2027 duran unos 8 minutos, entre 8:05 y 8:50, y cada uno lleva ademas un SHORT vertical (ver el final). Los anteriores, entre 6:05 y 6:55.
Para 8 minutos: de 66 a 72 lineas de guion y unas 1150-1250 palabras. Alargar con mas historia (contexto, lugares, costumbres, lo que siente cada personaje segun el texto, que paso despues), nunca con relleno ni repeticiones. Si el pasaje es corto, elegir una historia mas larga. Poner un giro o una pregunta cada minuto y medio.

Video HORIZONTAL 1920x1080, 30 fps, con miniatura 1280x720. Caricatura de contorno grueso con luz de cine,
personajes de la epoca, una escena distinta para cada idea, voz masculina misteriosa y clara, subtitulos, ambiente, efectos y un colchon suave propio.
Modelo de calidad: la carpeta `daniel/` (guion.txt, escenas.py, sonido.txt). Leerla entera antes de empezar.

## Pasos (dentro de la carpeta `biblia/`)
1. `bash preparar.sh`
2. Leer `registro.md` y elegir una historia que no este. Ideas: Jonas; David y Goliat; Jose vendido por sus hermanos; Moises y el mar Rojo; Noe; Ester; Rut; Sanson; Elias y los profetas de Baal; Gedeon;
   los tres jovenes en el horno; Salomon y las dos madres; Abraham e Isaac; Jacob y Esau; Job; Josue y Jerico; Ana y Samuel; Eliseo y Naaman; Nehemias; el hijo prodigo; el buen samaritano; Zaqueo; Pedro sobre el agua;
   Lazaro; la mujer del pozo; Pablo camino de Damasco; Pablo y Silas en la carcel; los discipulos de Emaus; el nacimiento de Jesus; la ultima noche de Jesus; la resurreccion.
3. COMPROBAR LOS HECHOS: buscar y leer el pasaje completo (WebSearch / WebFetch) antes de escribir. Ser fiel al texto: no inventar milagros, dialogos ni datos.
   Lo que la Biblia no dice se dice asi ("la Biblia no cuenta..."). Lo que es opinion de estudiosos se dice como tal. Los dialogos se cuentan con palabras propias y breves; no copiar parrafos de traducciones modernas.
   Citar libro y capitulo al principio. Respeto: sin atacar a otras religiones, iglesias ni pueblos; sin politica; violencia sin mostrarla.
4. `mkdir X`, escribir `X/guion.txt`: cada linea = una escena; ` | ` separa frases. De 50 a 55 lineas y unas 820-900 palabras (para 8 minutos, 66 a 72 lineas y 1150-1250 palabras). Sin emojis, numeros con letras, con tildes y signos.
   Estructura: gancho en el momento de maxima tension (4 lineas) -> titulo y cita -> contexto -> historia -> climax -> desenlace -> que significa hoy (sin sermonear) -> pregunta para comentar -> suscribete.
5. `python3 voz.py X` (dice la duracion: debe quedar entre 6:05 y 6:55, o entre 8:05 y 8:50 desde el 4 de enero; cambiar el guion o el ritmo, entre .82 y .92) y `python3 asr.py X` para comparar con el guion. Reescribir lo que se entienda mal. Tiempos en `X/meta.json`.
6. Escribir `X/escenas.py`: `KEY` (palabras en amarillo, minusculas), `cam` como en daniel, `s1..sN` y `SC=[...]`, y `miniatura()`. Cada `sN(t,d,P)`: t = segundos en la escena, d = duracion, P[i] = segundo en que empieza la frase i.
   CAMBIAR el dibujo cuando cambia la frase. Leer entera `lib.py`: fondos (sky, desert, city, palace, room, cave, seaside, hills, ground), luz (glow, beam, spot, dark, halo), `per(...)`, crowd, angel, lion, sheep, dove, camel, fish, y objetos.
   Si falta algo (barca, horno, honda, arbol, estrella...) dibujarlo y anadirlo a `lib.py`. Protagonista con aspecto propio y siempre igual (definir una funcion como `dan`). No copiar escenas de videos anteriores.
   No representar el rostro de Dios Padre: usar luz. Jesus: tunica clara, cabello largo castano, barba corta, siempre con respeto. Nada de personajes conocidos, marcas ni imitar cuadros o peliculas.
7. `X/sonido.txt`: A = ambientes por escena, E = efectos, CALLA = escenas casi en silencio. Lista de sonidos en `sonido.py`.
8. `python3 render.py X s` crea `X/hoja1.jpg`... (30 imagenes cada una). MIRARLAS TODAS con Read y corregir: caras tapadas por rotulos o manos, cosas flotando, texto cortado, escenas vacias. `python3 render.py X s 5 12` prueba solo esas escenas.
9. `python3 render.py X mini` y mirar `X/miniatura.jpg`: 2 a 4 palabras muy grandes que den curiosidad sin mentir, caras grandes, sin tapar caras; la esquina inferior derecha libre (ahi va la duracion).
10. `bash hacer.sh X nombre_del_video` (unos 9 minutos: ejecutarlo en segundo plano con aviso, o con tiempo maximo de 10 minutos) y mirar `X/fin.jpg`. Escuchar con `python3 asr.py X X/mezcla.wav`.
    Para rehacer una sola escena N: `python3 render.py X v N-1 1000` y volver a unir con la linea de ffmpeg concat de `hacer.sh`.
11. `bash publicar.sh salida/nombre.mp4 salida/nombre.jpg` imprime las dos URL.

## Reglas de dibujo
- `lib.py` tiene tambien (de Jonas): waves, sea_back, sea_front, bolt, ship, splash, under, bubbles, weed, bigfish, belly, hold, jar, crate, sack, nineveh, gourd, worm, spear, wind, mapa. Para personas flotando: lib.SOMBRA=False.
- Enfado: eyes='open' con brow=2 y mouth='sad' o 'yell' ('grin' parece sonrisa). El texto '...' sale mal: dibujar tres circulos.
- hacer.sh puede pasar de 10 minutos si hay que recomprimir (videos de mas de 94 MB): ejecutarlo con nohup en segundo plano.
- Subtitulos en y=1000: nada importante debajo de 930. Suelo G=860. Rotulos arriba (y 110-250), sin tapar cabezas.
- `per` mide unos 430*k; (x,y) = pies; L y R = manos relativas a los hombros; con `pose='kneel'` y f=1 las manos juntas para orar: L=(75,20),R=(92,16),al=-1.1,ar=-1.1. Brazos arriba: manos con y de -190.
- Cada elemento de `cam`: (zoom inicial, zoom final, dx, dy).

## El Short de cada video (desde el que se publica el 4 de enero)
Vertical 1080x1920, de 30 a 50 segundos, con las escenas ya dibujadas. Ejemplo completo: `jonas/short/`.
1. `X/short/guion.txt`: 8 a 10 lineas. Primera frase: pregunta o dato que descoloque, de 8 palabras como mucho. Contar lo mas intrigante SIN revelar el final. La ultima linea manda al video: "La historia completa, está en el canal."
2. `X/short/mapa.json`: titulo en 2 lineas cortas y, por cada linea del guion, [escena del video largo, dx, zoom]. Elegir escenas que pegen con la frase y con las mismas frases (`|`) o mas que la linea del Short. dx mueve el encuadre para no cortar caras. No usar escenas con texto ancho.
3. `X/short/sonido.txt` como en el video largo. `python3 voz.py X/short .95`; `python3 short.py X s` y MIRAR `X/short/hoja.jpg`; `python3 short.py X v nombre_short` -> `salida/nombre_short.mp4`.
4. Comprobar la voz: `python3 asr.py X/short X/short/mezcla.wav`.
5. NO subirlo a YouTube: el plan de Windsor.ai solo permite 1 subida al dia y es para el video largo. Enviarlo en el chat con titulo y descripcion para copiar; lo sube el usuario.

## Especial largo del domingo (20 a 30 minutos)
Varias historias ya hechas, unidas con presentacion, enlaces y cierre NUEVOS, para que sea un video con sentido propio y no una simple repeticion.
1. Elegir 3 o 4 historias ya publicadas que no hayan salido en otro especial y con un hilo comun claro ("tres hombres que quisieron huir", "cuando el miedo es mas grande que tu"). Anotarlas en `registro.md` como ESPECIAL.
2. Rehacer cada video si no esta en `salida/`: `python3 voz.py X` y `bash hacer.sh X nombre` (unos 10 min cada uno, en segundo plano).
3. Crear la carpeta `esp_FECHA_intro` (40 a 60 s: gancho con el hilo comun y que se va a contar), un `esp_FECHA_enlaceN` corto entre historias (10 a 20 s) y `esp_FECHA_cierre` (40 a 60 s: que une las historias, pregunta y suscribete), con guion.txt, escenas.py, sonido.txt y el mismo `hacer.sh`. En `escenas.py` se pueden importar los personajes de las otras carpetas. Toda carpeta que pase por `hacer.sh` necesita `miniatura()`; la del especial es la de la intro.
4. `python3 unir.py salida/especial.mp4 ...` cortando la despedida de cada historia. Imprime los tiempos para poner capitulos en la descripcion (el primero, 00:00).
