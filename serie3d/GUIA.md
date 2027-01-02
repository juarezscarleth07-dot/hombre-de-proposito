# Guia: "El niño sin luz", serie 3D de 10 capitulos (Facebook y TikTok de Hombre de Proposito)
Vertical 1080x1920, 30 fps, de 62 a 85 segundos. Muñecos de bloques en 3D, camara siempre en movimiento, un plano nuevo cada 2-4 s, subtitulo de una palabra, voz en primera persona, musica de intriga y sustos.
El usuario eligio este estilo a partir de un video de otro creador: historia, personajes y aspecto son PROPIOS. No imitar a otros creadores ni juegos o marcas conocidos.
Son 10 capitulos y SE ACABA: no hay temporada 2.

## Historia
Mundo: una ciudad de torres donde todos nacen con una luz en el pecho y valen segun cuanto brillan. Arriba viven los que brillan; abajo, los apagados, que limpian sus cristales. Aurea, la guardiana, da energia a la ciudad desde la torre mas alta.
El niño (narrador, sin nombre hasta el final; se puede llamar "apagado" o "chico") nacio con cero de luz. Su abuelo le decia: "Tu no estas apagado. Estas guardando."
Cap 1 (hecho, `cap01/guion.txt`): Aurea se apaga, se va la luz de la ciudad, algo enorme con ojos blancos y cuernos sube de la oscuridad, Aurea cae de rodillas y susurra "te ha encontrado"; al niño se le enciende una luz CELESTE en el pecho.
Plan (se pueden mejorar los detalles, no el rumbo):
2. Te ha encontrado: la criatura no lo ataca, se arrodilla ante el. Final: la criatura dice una palabra, la misma que le decia su abuelo: "guardando".
3. El secreto del abuelo: el abuelo ya conocia a la criatura. Final: bajo su chaleco hay una lampara rota, igual que la del niño.
4. La mentira de Aurea: la luz de la ciudad no es de ella: se la quitan a los recien nacidos pobres. Final: la luz que le quitaron al niño es la que alimentaba la torre.
5. La ciudad de abajo: hay mas niños apagados, escondidos; la criatura los cuida. Final: uno de ellos lleva su misma bufanda roja.
6. El primer poder: aprende a encender a otros, pero pierde el control. Final: apaga sin querer a un amigo.
7. El traidor: alguien cercano lo entrega (con un motivo humano). Final: se ve quien es.
8. La noche mas larga: Aurea va a por el y quiere su luz. Final: el abuelo se pone en medio.
9. El sacrificio del abuelo: le entrega la ultima luz que guardaba. Triste, tierno, sin violencia grafica: su lampara se apaga y sonrie. Final: el pecho del niño brilla en dorado y celeste.
10. La ultima luz: el niño vence repartiendo la luz, no quedandosela; todos se encienden por igual y Aurea tambien recibe un poco. Ultima escena en el tejado donde se sentaba con su abuelo: se entiende "no estas apagado, estas guardando". Final CERRADO: sin "parte 11", rotulo "FIN" y pregunta para comentar.
Cada capitulo: gancho de una frase muy corta en los 3 primeros segundos (en plena tension, sin "en el capitulo anterior"; basta una frase que situe a quien llega nuevo), una revelacion, un susto y un final con intriga. Del 2 al 9 la ultima frase es del tipo "¿Quieres la parte tres?" con rotulo PARTE N.
Apto para todos: sin sangre, armas reales ni muertes explicitas; sin autolesiones; el acoso nunca se presenta como algo gracioso o bueno.

## Estructura que engancha (obligatoria en capitulos y en historias sueltas; pedida por el usuario el 1-1-2027)
Sale de como se montan hoy los microdramas verticales y las historias cortas que mas retienen. Se copia la ESTRUCTURA y el ritmo, nunca la trama, frases, personajes, planos ni musica de otro video.
1. **0-3 s, golpe:** empezar con el problema YA en marcha: una cara que reacciona, una frase que descoloca o algo que se esta revelando. Escribir 5 ganchos y elegir el que mas obligue a seguir. Nada de presentar ni situar antes.
2. **3-10 s, pregunta:** quien es, que quiere y que puede perder, dicho con acciones. Dejar UNA sola pregunta abierta, clara, que se entienda sin haber visto nada antes.
3. **10-30 s, sube:** cada plano empeora la situacion o da una pista nueva. Enlazar con "pero" o "por eso", nunca con "y luego". Si se quita un plano y no pasa nada, sobra.
4. **Antes de la mitad (30-40 s), UN giro:** uno solo y fuerte, que cambie lo que se creia. Despues, un segundo de silencio para que cale.
5. **Ultimo tercio:** lo mas intenso. Primeros planos, frases mas cortas, menos musica justo antes del golpe.
6. **Final:** en la serie (2 a 9), resolver una cosa y abrir otra mas grande en la ultima frase, cortando en lo mas alto. En el 10 y en las historias sueltas, final cerrado que de un vuelco a la primera escena y de ganas de volver a verla (la ultima imagen puede enlazar con la primera).
Oficio: primeros y medios planos, porque en el movil los planos lejanos pierden la emocion; gestos claros; algo cambia en la imagen cada 1,5 a 3 s; subtitulo siempre; frases de menos de 12 palabras; se entiende sin sonido; una emocion humana reconocible (miedo a perder a alguien, injusticia, culpa, esperanza) por encima de los efectos.
Revision antes del render final, con respuesta honesta: ¿me quedaria a los 3 s?, ¿hay un momento en que nada cambia durante 4 s?, ¿se entiende sin ver los otros?, ¿el giro se adivina?, ¿la ultima frase da ganas de mas? Si una falla, reescribir el guion antes de seguir.

## Pasos
1. `bash preparar.sh`
2. Leer `registro.md` (que capitulo toca y que se conto), los `guion.txt` de TODOS los capitulos hechos, y `motor.js`, `fin.js`, `cap01/escenas.js` y `cap01/sonido.py` enteros.
3. `mkdir capNN`; `capNN/guion.txt`: una linea = un plano, ` | ` separa frases. 18 a 22 planos, 130 a 165 palabras, frases cortas, con tildes y signos, numeros con letras.
4. `python3 voz.py capNN` y `python3 asr.py capNN/a/*.wav`; reescribir lo que se entienda mal.
5. `capNN/ajustes.json` (pausa al final de cada plano, palabras con color, rotulo final; modelo en cap01) y `python3 tiempos.py capNN`: debe durar MAS de 62 s y menos de 85.
6. `capNN/escenas.js`: `B[0]..B[n]`, uno por plano. Cada uno monta la escena y devuelve `(t,d,P)=>{...; C(camara xyz, mirar xyz, fov, giro); return s}`; t = segundos del plano, d = duracion, P[i] = inicio de la frase i. El dibujo cambia cuando cambia la frase.
   Motor: `per({...})` personajes (NINO, ABU, AUR y `gente(r)`), metodos anda, resp, cara('ojos-boca-cejas'), luz, vuela, sienta, rodilla; partes en `.J` (cab cabeza, tor tronco, bd/bi brazos, cd/ci antebrazos, pd/pi piernas).
   ojos: nor sus med aba arr izq der cer ris; boca: rec son tri o car hab die; cejas: rec enf tri. Girar brazo hacia delante: rotation.x negativo.
   Fondos: esc, sol, pt, suelo, torres, estre, motas, haz, glow, letrero, calle(1|0), azotea, abismo, tentac+mueveT, sombraOjos (ojos de la criatura). La criatura es `criatura(s,escala)` (.2-.3): vive, pie, rod (arrodillada), ojos, mira, boca, estr (estrellas de la piel), hueco, brazos en .J; `manoC` es su mano suelta. Su voz: `python3 voz_criatura.py capNN NN_J` tras voz.py. Otros decorados: plazaRota, callejon. Desde el cap 3: `chaleco(per({...ABU,...}))` viste al abuelo (.abre(0..1), .rota lampara rota, .falsa bombilla), bombilla, lamparaRota, hondo() (fondo del abismo, para el cap 5), lluvia().cae(t). La luz del niño sobre su piel: usar '#d2f1ff' (el celeste puro la pone verde). `"entrada":0.01` en ajustes quita el fundido negro del principio (la primera imagen es la portada).
   Desde el cap 4: `frasco(p,color,{etq})`, `etiqueta({titulo,pie,foto,cara})`, `salaFrascos()` (radio 11: la camara y los personajes siempre a z<10.5), `frascoGrande(s,{roto,etq})`, `tubo`, `cuna`, `nido()` (hospital), y en cap04/escenas.js `torreFuera()` (porton dorado). `rotulo0` en ajustes.json pone un rotulo corto en el primer plano sin quitar el del final. La boca 'car' es una risa: no usarla para llorar.
   Desde el cap 5: `puno(p,{brazo})` (puño de la criatura con gente dentro), `pozo(s).cae(y)`, `ciudadAbajo({luz}).luces(k)`, `pequeno(r,{...})` (niños de abajo), `ojosN(s,lista).abre(t)`, `libro(p)` (cuento desplegable: .tor .mon .nin). En ciudadAbajo, luces de punto de 5-8 y sol .45 o las caras se queman.
   Render: no lanzar `hacer.sh` mientras otro `r.mjs v` siga en marcha (se pisan los .tmp.mp4); lanzarlo en segundo plano con nohup (2 procesos) y esperar a que no quede ninguno.
   Desde el cap 6: `hilo(s,color,n,tam)` (chorro de luz `.va(a,b,k,t,arco)` o cometa `.cola(0,q,t,a,b)`), `onda(s,color).va(radio,opacidad)`, `arbolLuz(s).luces(k,t)` con `.tiembla`; en cap06/escenas.js: LEO(), OTRO, dosC() (dos cunas), brz() (Leo en brazos), dim(s,k) (baja los soles para dejar la ciudad a oscuras). La luz verde de Leo es '#2dff62' (mas clara se ve blanca). Si `preparar.sh` no acaba en `listo`, borrar dl/sherpa* y repetir (descarga cortada).
   Desde el cap 2 el niño lleva luz celeste '#8ff0ff'. Hacer decorados nuevos en cada capitulo y guardar en `motor.js` lo que sirva para otros.
   Luces de punto: intensidad 10-26 cerca de un personaje; mas, lo quema en blanco. En escenas oscuras las caras tienen que verse.
7. `capNN/sonido.py`: ambientes, efectos y musica (modelo en cap01): nana de caja de musica, pulso de cuerdas, silencios antes de los sustos, susto(), braam(), sube(). La voz manda: ningun golpe fuerte encima de una palabra, y menos en la ultima frase.
8. `bash armar.sh capNN` y `node r.mjs capNN s` -> MIRAR `capNN/hoja.jpg` y corregir: caras cortadas o tapadas, quemadas, oscuras, cosas flotando. Repetir hasta que quede bien. `node r.mjs capNN s 4,7` prueba solo esos planos.
9. `bash hacer.sh capNN el_nino_sin_luz_parte_N` (unos 8 min; si dice FALTAN PLANOS, repetir). Mirar `capNN/fin.jpg` y `python3 asr.py salida/....mp4`. Para rehacer un plano: borrar su `capNN/sNN.mp4`. Volumen entre -14 y -16.5 LUFS.
10. `bash publicar.sh salida/....mp4` -> usar la URL tras URL_OK.
Subtitulo al 69 % de la altura: nada importante ahi. Rotulo final al 16 %.
