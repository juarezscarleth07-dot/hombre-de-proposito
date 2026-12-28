set -e; P=$1; mkdir -p salida; O=salida/$2.mp4
python3 sfxrun.py $P
f=$(ffmpeg -hide_banner -i $P/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | grep input_i | grep -o '[-0-9.]*'); g=$(python3 -c "print(-14-($f))")
ffmpeg -y -v error -i $P/mix.wav -af "volume=${g}dB,aresample=192000,alimiter=limit=0.82:level=false,aresample=48000" -c:a aac -b:a 256k $P/audio.m4a
python3 render.py $P 1 3 5 7 9 11 13 & a=$!; python3 render.py $P 2 4 6 8 10 12 14 & b=$!; wait $a; wait $b
for i in $(seq -w 1 14); do echo "file sc$i.mp4"; done > $P/l.txt
ffmpeg -y -v error -f concat -safe 0 -i $P/l.txt -i $P/audio.m4a -map 0:v -map 1:a -c copy -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of compact $O
ffmpeg -hide_banner -nostats -i $O -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | tail -14 | grep -E "I:|Peak:"
ffmpeg -y -v error -i $O -vf "fps=1/2,scale=216:-1,tile=10x4" -frames:v 1 $P/fin.jpg
ffmpeg -y -v error -i $O -ac 1 -ar 48000 $P/chk.wav; python3 asr.py $P chk 2>/dev/null
