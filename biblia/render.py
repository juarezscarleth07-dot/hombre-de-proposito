# Uso: python3 render.py X s [n ...]  -> X/hoja*.jpg (pruebas)   |  python3 render.py X v parte partes -> escenas  | X mini -> miniatura
import cairo,sys,subprocess,os,json,importlib.util,re
import lib
from lib import W,H
K=sys.argv[1]; sp=importlib.util.spec_from_file_location('esc',K+'/escenas.py'); E=importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
M=json.load(open(K+'/meta.json')); assert len(M)==len(E.SC),(len(M),len(E.SC)); FPS=30
CAP=[]
for m in M:
  for p,t,d in m['ph']:
    ch=[]; cur=[]
    for w in p.split():
      if cur and len(' '.join(cur+[w]))>38: ch.append(cur); cur=[]
      cur.append(w)
    if ch and len(cur)==1 and len(ch[-1])>3: cur=[ch[-1].pop()]+cur
    ch.append(cur); tot=sum(len(' '.join(q))+2 for q in ch); s=t
    for q in ch: e=s+d*(len(' '.join(q))+2)/tot; CAP.append([s,e,q]); s=e
    CAP[-1][1]+=.25
norm=lambda w: re.sub(r'[^\wáéíóúñü]','',w.lower())
def cap(c,g):
  for a,b,q in CAP:
    if a<=g<b:
      c.select_font_face('Lilita One'); c.set_font_size(58); sp=17; ws=[c.text_extents(w).x_advance for w in q]; w=sum(ws)+sp*(len(q)-1); k=.93+.07*lib.out((g-a)*7)
      with lib.T(W/2,1000,k):
        lib.rr(-w/2-34,-50,w+68,100,24,(.05,.04,.09,.88),0); x=-w/2
        for z,u in zip(q,ws): c.set_source_rgb(*(lib.hx('FFD257') if norm(z) in E.KEY else lib.WHT)); c.move_to(x,20); c.show_text(z); c.new_path(); x+=u+sp
      return
def frame(i,t,sub=True):
  s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=lib.c=E.c=cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_FAST)
  m=M[i]; d=m['t1']-m['t0']; P=[q[1]-m['t0'] for q in m['ph']]+[1e9]*4; cam=getattr(E.SC[i],'cam',None) or ((1.0,1.07,0,0) if i%2 else (1.07,1.0,0,0))
  cam=tuple(cam)+(0,0); q=lib.ease(t/d); z=cam[0]+(cam[1]-cam[0])*q; c.save(); c.translate(W/2+cam[2]*q,H*.46+cam[3]*q); c.scale(z,z); c.translate(-W/2,-H*.46); E.SC[i](t,d,P); c.restore()
  g=cairo.RadialGradient(W/2,H/2,620,W/2,H/2,1180); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,.03,.5); c.set_source(g); c.paint()
  fl=getattr(E.SC[i],'fade',.18)
  a=max(1-t/fl if t<fl else 0,1-(d-t)/.10 if d-t<.10 else 0)
  if a>0: c.set_source_rgba(0,0,0,a*.85); c.paint()
  if sub: cap(c,m['t0']+t)
  return s
if __name__=='__main__':
  if sys.argv[2]=='s':
    L=[int(x)-1 for x in sys.argv[3:]] or range(len(M)); n=0; fs_=[]
    for i in L:
      d=M[i]['t1']-M[i]['t0']
      for q in ((.3,.85) if len(M[i]['ph'])<3 else (.18,.55,.9)): f=f'{K}/_p{n:03d}.png'; frame(i,d*q).write_to_png(f); fs_.append(f); n+=1
    for j in range(0,len(fs_),30): subprocess.run(['montage',*fs_[j:j+30],'-tile','5x','-geometry','440x248+3+3','-quality','88',f'{K}/hoja{j//30+1}.jpg'])
    [os.remove(f) for f in fs_]; print(n,'imagenes')
  elif sys.argv[2]=='mini':
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1280,720); c=lib.c=E.c=cairo.Context(s); c.scale(1280/W,720/H); E.miniatura(); s.write_to_png(K+'/mini.png'); subprocess.run(['convert',K+'/mini.png','-quality','92',K+'/miniatura.jpg'])
  else:
    a,b=int(sys.argv[3]),int(sys.argv[4])
    for i in range(a,len(M),b):
      f=f'{K}/s{i:02d}'; N=round(M[i]['t1']*FPS)-round(M[i]['t0']*FPS)
      p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 21 -maxrate 3M -bufsize 6M -preset veryfast -pix_fmt yuv420p -threads 1 {f}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
      for n in range(N): p.stdin.write(bytes(frame(i,n/FPS).get_data()))
      p.stdin.close()
      if p.wait()==0: os.replace(f+'.tmp.mp4',f+'.mp4')
      else: sys.exit('FALLO '+f)
