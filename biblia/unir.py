# Une varios videos en un especial largo que pese menos de 93 MB (1280x720, 24 fps).
# python3 unir.py salida/especial.mp4 intro.mp4 salida/daniel.mp4:355.2 salida/jonas.mp4 cierre.mp4     (":S" = cortar en el segundo S, para quitar la despedida de cada historia)
# El segundo de corte es el t0 de la ultima escena en X/meta.json. Imprime los tiempos de cada parte para los capitulos de la descripcion.
import sys,subprocess,os
o,*L=sys.argv[1:]; P=[]
for a in L:
  f,_,e=a.partition(':'); d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])); P.append((f,min(float(e),d) if e else d))
T=sum(d for _,d in P); kb=min(1500,int(93e6*8/T/1000)-96-12); I=[]; F=''
for i,(f,d) in enumerate(P):
  I+=['-t',f'{d:.3f}','-i',f]; F+=f'[{i}:v]scale=1280:720:flags=lanczos,fps=24,setsar=1,format=yuv420p,fade=t=in:d=0.3,fade=t=out:st={d-.3:.3f}:d=0.3[v{i}];[{i}:a]aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.1,afade=t=out:st={d-.3:.3f}:d=0.3[a{i}];'
F+=''.join(f'[v{i}][a{i}]' for i in range(len(P)))+f'concat=n={len(P)}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg','-v','error','-y',*I,'-filter_complex',F,'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-tune','animation','-b:v',f'{kb}k','-maxrate',f'{kb*3}k','-bufsize',f'{kb*8}k','-c:a','aac','-b:a','96k','-movflags','+faststart',o],check=True)
t=0
for f,d in P: print(f'{int(t//60):02d}:{int(t%60):02d}',os.path.basename(f)); t+=d
print('TOTAL',f'{int(T//60)}:{int(T%60):02d}',round(os.path.getsize(o)/1e6,1),'MB',kb,'kbps')
