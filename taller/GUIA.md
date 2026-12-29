# Guia para hacer un video

Video vertical 1080x1920, 30 fps, de 60 a 90 s: caricatura colorida de contorno grueso, con humor, un personaje nuevo,
14 escenas, subtitulos en caja oscura, voz masculina agil, efectos de sonido y SIN musica. Sin marcas ni marca de agua.

## Pasos (todo desde la carpeta `taller/`)
1. `bash preparar.sh`
2. Leer `registro.md` y elegir tema, personaje y metaforas que no esten ahi.
3. `mkdir X` y escribir `X/guion.txt`: 14 lineas = 14 escenas; dentro de una linea, ` | ` separa frases. Unas 190-230 palabras.
   Estructura: gancho, personaje, situaciones comicas, el problema de fondo, 3-4 pasos practicos, el personaje cambia, pregunta final "¿Y tu, ...?".
   Con tildes y signos; nada de emojis. Sin estadisticas ni citas inventadas. Lenguaje sencillo.
4. `python3 voz.py 0.97 X && python3 asr.py X` y comparar con el guion. Si una frase se entiende mal, reescribirla y repetir.
   Duracion total entre 60 y 88 s (es lo primero que imprime voz.py). Ver tiempos: `X/meta.json`.
5. Escribir `esc_X.py` con `KEY` (palabras en amarillo, en minuscula) y `SC=[s1..s14]`. Cada `sN(c,t,s)` dibuja la escena:
   `t` = segundos desde que empieza la escena, `s[i]` = segundo en que empieza la frase i. Cambiar el dibujo cuando cambia la frase.
   Leer entero `kit.py` y `esc_ocupado.py` como modelo. NO copiar escenas de los videos anteriores: todas nuevas.
6. Escribir `X/fx.txt`: lista `E=[(escena, segundo, sonido, volumen), ...]`; `S(escena, frase)` da el inicio de una frase. Sonidos en `sfxrun.py`; ver `ocupado/fx.txt`.
7. Prueba: `python3 render.py X s 1:1.5 2:3 ...` crea `X/sheet.jpg`. MIRARLA con Read (2 momentos por escena) y corregir.
8. `bash hacer.sh X nombre_del_video` (3-5 min) crea `salida/nombre_del_video.mp4` y `X/fin.jpg`; mirar fin.jpg y leer la transcripcion.
9. `bash publicar.sh salida/nombre_del_video.mp4` da la URL directa.

## Reglas de dibujo
- Zona segura: y de 130 a 1480. Subtitulos en y=1600 (no poner nada importante debajo de 1500). Suelo `G=1390`.
- `guy(c,x,y,t,k,L=mano,R=mano,legs='stand|walk|sit|none',eyes='open|half|closed|happy|angry|wide',mouth='talk|frown|smile|grin|o|whistle|wavy|tape|line',look=(dx,dy),shirt,pants,skin,hair,style='tuft|long|melena|flat|cap|curly|none' (melena = pelo largo a los lados; mejor que long),glasses,beard,must,sweat,tie,...)`; (x,y) son los pies; mide unos 650*k de alto; las manos son relativas a la cadera.
- Los rotulos (`label`) no deben tapar cabezas ni otros rotulos; textos dentro de bocadillos y carteles con `maxw`.
- Se dibuja en orden: lo ultimo queda encima. No poner `with ...:instruccion` y otra linea indentada debajo.
- `el()` con radio 0 no dibuja; las escalas deben ser > 0.
- Personajes originales, nunca personajes conocidos, marcas ni personas reales.
