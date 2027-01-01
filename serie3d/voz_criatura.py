# Uso: python3 voz_criatura.py capNN NN_J   -> vuelve grave y grande la frase a/NN_J.wav (voz de la criatura) y ajusta lines.json. Ejecutar despues de voz.py y antes de tiempos.py
import sys,json,subprocess,soundfile as sf
K,q=sys.argv[1:3]; f=f'{K}/a/{q}.wav'; sr=sf.info(f).samplerate; i,j=map(int,q.split('_'))
g=lambda p,v:f'asetrate={int(sr*p)},aresample={sr},atempo={v}'
subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-filter_complex',f'[0]asplit=3[a][b][c];[a]{g(.84,.93)}[x];[b]{g(.8,.97)},volume=.3[y];[c]{g(.6,1.3)},volume=.2[z];[x][y][z]amix=3:normalize=0,aecho=0.8:0.7:60|130:0.15|0.08,volume=1.1,alimiter=limit=0.9','-ar',str(sr),'-ac','1','/tmp/c.wav'],check=True)
x,sr=sf.read('/tmp/c.wav'); import numpy as np; x=x/abs(x).max()*.8; sf.write(f,x,sr); L=json.load(open(K+'/lines.json')); L[i][j][1]=len(x)/sr; json.dump(L,open(K+'/lines.json','w'),ensure_ascii=False); print('criatura',len(x)/sr)
