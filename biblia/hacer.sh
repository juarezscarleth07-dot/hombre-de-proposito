#!/bin/bash
# Uso: bash hacer.sh X nombre   -> salida/nombre.mp4 y salida/nombre.jpg (miniatura)
set -e; K=$1; mkdir -p salida; rm -f $K/s[0-9]*.mp4
python3 sonido.py $K; n=$(nproc); P=""; for i in $(seq 0 $((n-1))); do python3 render.py $K v $i $n & P="$P $!"; done; for p in $P; do wait $p; done
(cd $K; ls s[0-9]*.mp4 | sed 's/^/file /' > l.txt; ffmpeg -v error -y -f concat -i l.txt -i mezcla.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../salida/$2.mp4)
python3 render.py $K mini; cp $K/miniatura.jpg salida/$2.jpg
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -of csv salida/$2.mp4; ls -la salida/$2.*
ffmpeg -nostats -i salida/$2.mp4 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E " I:|Peak:"
ffmpeg -v error -y -i salida/$2.mp4 -vf "fps=1/5,scale=320:-1,tile=9x10" -frames:v 1 -update 1 $K/fin.jpg
