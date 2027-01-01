# Guia: videos diarios sueltos en estilo 3D (Hombre de Proposito)
Desde el 1-1-2027 el usuario quiere TODOS sus videos con el estilo de "El niño sin luz": muñecos de bloques en 3D, luz de cine, camara en movimiento, un plano cada 2-4 s, subtitulo de una palabra y efectos propios.
**SIN MUSICA DE FONDO (el usuario lo pidio el 1-1-2027: con musica no se oia bien la voz).** Solo voz, ambientes flojos y efectos sueltos. Nada de melodias, acordes, coros, pulsos ritmicos ni cuerdas, tampoco a volumen bajo. Esto manda sobre cualquier otra linea.

Las herramientas y el motor son los de `GUIA.md` (leer alli los pasos 1 a 10 y los trucos del motor). Cambia esto:
- Carpeta: `cortos/AAAAMMDD_HHMM_nombre` en vez de `capNN`. `armar.sh`, `voz.py`, `tiempos.py`, `r.mjs`, `sonido.py` y `hacer.sh` necesitan ejecutarse desde `serie3d/` con una carpeta SIN barras: crearla como `cNNNN` (por ejemplo c0102a) dentro de `serie3d/` y guardar al final solo guion.txt, ajustes.json, escenas.js y sonido.py.
- Historias sueltas, NO de la serie: no usar al niño de la bufanda roja, su abuelo, Aurea, la criatura ni las lamparas del pecho. `per()` pone una lampara a todos: quitarla en estos videos con `luz(0)` y ocultando `J.lm`, `J.gl` y el aro (añadir a `per` una opcion `lampara:false`).
- Protagonista distinto cada dia, con ropa, pelo y complementos propios. Lugares reconocibles: cocina, salon, gimnasio, oficina, bus, calle, supermercado, parque. Decorados con detalles y objetos claros (movil, sofa, reloj, zapatillas...), que se entiendan sin sonido.
- Luz y color segun el momento: calida y alegre en lo cotidiano, oscura y tensa cuando aprieta el problema, amanecer o luz clara cuando lo resuelve. Nada de una historia entera a oscuras.
- Tono: intriga al principio, humor en medio y una idea practica al final. Sonido SIN musica: ambiente flojo, efectos comicos, silencios y un golpe o susto gracioso.
- Entre 62 y 85 segundos, 18 a 22 planos, 140 a 175 palabras, voz igual que la serie.
- Rotulo de 2 a 5 palabras en el primer plano: `rotulo` en ajustes.json con plano 0 y desde 0, y tam mas pequeño si no cabe a lo ancho.
- Lo que sirva para otros dias (muebles, objetos, fondos) se guarda en `motor.js` con un nombre claro y una linea de explicacion, sin romper lo que ya usa la serie.

## Piezas ya hechas en `motor.js` (bloque CORTOS DIARIOS) y modelo
Modelo completo: `cortos/20270101_1730_preocupacion` (para volver a montarlo, copiarlo a una carpeta sin barras, p. ej. `c0101e`).
- `per({lampara:false,b:0,...})` muñeco sin lampara; `ropa` y `pant` admiten `rayas('#a','#b')`. `compl(g,{barba,bigote,gafas,gorrod,corbata})` añade complementos.
- `texto3` palabras flotantes, `libreta`, `dormi` + `encama` (dormitorio de noche; `s.lampara(0..1)`), `despacho` (oficina de dia), `bicho` (criatura peluda verde, usada el 1-1-2027: no repetirla como protagonista).
- Rotulo en el plano 0: sale entero desde el primer fotograma, sin fundido desde negro, y admite `\n` (dos lineas, tam 0.115).
- Probar otros momentos de un plano: `QS=.01,.3,.6,.95 node r.mjs cNNNN s 0,1`. Con 2 nucleos el render de 75 s tarda unos 9 min; lanzarlo en segundo plano.
- Encuadre: cabezas a unos 8-9 de distancia con fov 40-42; mas cerca se cortan. Lo que va al 69 % de la altura lo tapa el subtitulo.
