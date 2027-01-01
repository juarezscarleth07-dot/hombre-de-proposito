# Short vertical 1080x1920 con las escenas de un video ya hecho.
# X/short/guion.txt (como el normal), X/short/sonido.txt, X/short/mapa.json = {"titulo":["LINEA 1","LINEA 2"],"escenas":[[n,dx,zoom],...]}  (una por linea; n = escena del video largo, desde 1; dx mueve el encuadre, + hacia la derecha; zoom normal .9)
# python3 short.py X s -> X/short/hoja.jpg   |   python3 short.py X v nombre -> salida/nombre.mp4
import sys,json,cairo,subprocess,os
K=sys.argv[1]; modo=sys.argv[2]; S=K+'/short'; arg=sys.argv[3:]; sys.argv=['render.py',K]
import render as R, lib
E=R.E; W,H=lib.W,lib.H; M=json.load(open(S+'/meta.json')); J=json.load(open(S+'/mapa.json')); Z=J['escenas']; assert len(Z)==len(M),(len(Z),len(M)); VW,VH,Y0,VS=1080,1920,430,1080
CAP=[]
for m in M:
  for p,t,d in m['ph']:
    w=p.split(); G=[w[i:i+3] for i in range(0,len(w),3)]
    if len(G)>1 and len(G[-1])==1:
      u=G.pop(); G[-1]+=u
    tot=sum(len(' '.join(g))+2 for g in G); s=t
    for g in G: e=s+d*(len(' '.join(g))+2)/tot; CAP.append([s,e,g]); s=e
    CAP[-1][1]+=.2
def frame(i,t):
  n,dx,zo=(Z[i]+[0,.9])[:3] if len(Z[i])>1 else (Z[i][0],0,.9); n-=1; m=M[i]; d=m['t1']-m['t0']; P=[q[1]-m['t0'] for q in m['ph']]+[1e9]*4
  a=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=lib.c=E.c=cairo.Context(a); E.SC[n](t,d,P); a.flush()
  o=cairo.ImageSurface(cairo.FORMAT_RGB24,VW,VH); c=lib.c=E.c=cairo.Context(o)
  c.save(); b=cairo.ImageSurface(cairo.FORMAT_RGB24,27,48); q=cairo.Context(b); q.scale(48/H,48/H); q.set_source_surface(a,-(W-H*27/48)/2,0); q.paint(); c.scale(40,40); c.set_source_surface(b,0,0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore(); c.set_source_rgba(.03,.02,.07,.72); c.paint()
  z=zo*(1+.06*t/d); z=max(z,VS/H); c.save(); c.rectangle(0,Y0,VW,VS); c.clip(); c.translate(VW/2,Y0+VS/2); c.scale(z,z); c.translate(-W/2-dx,-H*.5); c.set_source_surface(a,0,0); c.paint(); c.restore()
  for y in (Y0,Y0+VS): c.set_source_rgb(*lib.hx('F2B632')); c.rectangle(0,y-5,VW,10); c.fill()
  T=J['titulo']; [lib.text(l,VW/2,(300 if len(T)==1 else 215+j*130),118,lib.hx('FFD257') if j==len(T)-1 else lib.WHT,13,maxw=960) for j,l in enumerate(T)]
  g=m['t0']+t
  for s,e,w in CAP:
    if s<=g<e:
      k=.9+.1*lib.out((g-s)*8); c.select_font_face('Lilita One'); f=92; c.set_font_size(f); ws=[c.text_extents(x).x_advance for x in w]; L=sum(ws)+24*(len(w)-1); f*=min(1,960/L); k*=min(1,960/L); x=-L/2
      with lib.T(VW/2,1625,k):
        c.set_font_size(92)
        for u,h in zip(w,ws):
          c.move_to(x,30); c.text_path(u); c.set_line_join(1); c.set_source_rgb(.05,.03,.09); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*(lib.hx('FFD257') if R.norm(u) in E.KEY else lib.WHT)); c.fill(); x+=h+24
      break
  return o
if modo=='s':
  F=[]
  for i,m in enumerate(M):
    for q in (.3,.85): f=f'{S}/_p{len(F):03d}.png'; frame(i,(m['t1']-m['t0'])*q).write_to_png(f); F.append(f)
  subprocess.run(['montage',*F,'-tile','8x','-geometry','270x480+3+3','-quality','88',S+'/hoja.jpg']); [os.remove(f) for f in F]; print(len(F),'imagenes')
else:
  subprocess.run(['python3','sonido.py',S],check=True); os.makedirs('salida',exist_ok=True); o=f'salida/{arg[0]}.mp4'
  p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {VW}x{VH} -r 30 -i - -i {S}/mezcla.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {o}',shell=True,stdin=subprocess.PIPE)
  for i,m in enumerate(M):
    for n in range(round(m['t1']*30)-round(m['t0']*30)): p.stdin.write(bytes(frame(i,n/30).get_data()))
  p.stdin.close(); print('ERROR' if p.wait() else 'OK',o,round(M[-1]['t1'],1),'s')
