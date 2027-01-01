#!/bin/bash
# bash hacer.sh capNN nombre : render (reanudable; repetir si se corta a los 9 min), sonido y montaje -> salida/nombre.mp4
cd "$(dirname "$0")" || exit 1; K="${1:?falta capNN}"; mkdir -p salida
timeout 540 node r.mjs $K v 0 2 & timeout 540 node r.mjs $K v 1 2; wait
N=$(ls $K/s??.mp4 2>/dev/null | wc -l); T=$(python3 -c "import json;print(len(json.load(open('$K/meta.json'))['S']))"); [ $N = $T ] || { echo "FALTAN PLANOS $N/$T: vuelve a ejecutar"; exit 1; }
set -e; python3 sonido.py $K; (cd $K; ls s??.mp4 | sed "s/.*/file '&'/" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mezcla.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../salida/$2.mp4)
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of compact salida/$2.mp4; ffmpeg -hide_banner -i salida/$2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -y -i salida/$2.mp4 -vf "fps=0.55,scale=230:-1,tile=10x4:padding=3" -frames:v 1 $K/fin.jpg; echo LISTO
