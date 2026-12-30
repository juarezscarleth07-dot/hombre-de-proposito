# Biblioteca de dibujo para historias de la Biblia. Lienzo 1920x1080. Suelo habitual G=860. Zona de subtitulos: y>930.
import cairo, math, json, random, os
from math import sin,cos,pi
W,H,G=1920,1080,860
K=(.09,.06,.10)
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
WHT=(1,1,1); GOLD=hx('F2B632'); RED=hx('B8322C'); SK=hx('D9986B'); SK2=hx('B9764A'); SK3=hx('8A5432'); BEIGE=hx('E6D3A8'); BROWN=hx('7A4E2D'); STONE=hx('8C8391')
c=None
clamp=lambda x,a=0,b=1:max(a,min(b,x))
def ease(x): x=clamp(x); return x*x*(3-2*x)
def out(x): x=clamp(x); return 1-(1-x)**3
def back(x): x=clamp(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def mix(a,b,q): return tuple(u+(v-u)*q for u,v in zip(a,b))
def dk(f,q=.8): return tuple(v*q for v in f[:3])
class T:
  def __init__(s,x=0,y=0,sx=1,sy=None,r=0): s.a=(x,y,sx,sx if sy is None else sy,r)
  def __enter__(s): c.save(); x,y,a,b,r=s.a; c.translate(x,y); c.rotate(r); c.scale(a or 1e-3,b or 1e-3)
  def __exit__(s,*a): c.restore()
def fs(f=None,lw=7,st=K):
  if f is not None: c.set_source_rgba(*f); c.fill_preserve()
  if lw: c.set_line_join(1); c.set_line_cap(1); c.set_source_rgba(*st); c.set_line_width(lw); c.stroke()
  c.new_path()
def ell(x,y,a,b,f=None,lw=7,r=0,st=K):
  if a<=0 or b<=0: return
  c.save(); c.translate(x,y); c.rotate(r); c.scale(a,b); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); fs(f,lw,st)
def rr(x,y,w,h,r,f=None,lw=7,st=K):
  r=min(r,w/2,h/2); c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path(); fs(f,lw,st)
def poly(P,f=None,lw=7,st=K): c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); fs(f,lw,st)
def path(P,close=False):
  n=len(P); g=(lambda i:P[i%n]) if close else (lambda i:P[max(0,min(n-1,i))]); c.new_path(); c.move_to(*P[0])
  for i in range(n if close else n-1):
    a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
  if close: c.close_path()
def blob(P,f=None,lw=7,st=K): path(P,True); fs(f,lw,st)
def line(P,lw=7,col=K): path(P); fs(None,lw,col)
def limb(P,w,f): line(P,w+14); line(P,w,f)
def text(s,x,y,size,f=WHT,ol=10,r=0,sc=1,st=K,maxw=None):
  if sc<=0: return
  with T(x,y,sc,r=r):
    c.select_font_face('Lilita One'); c.set_font_size(size); e=c.text_extents(s)
    if maxw and e.width>maxw: size*=maxw/e.width; c.set_font_size(size); e=c.text_extents(s)
    c.move_to(-e.width/2-e.x_bearing,size*.35); c.text_path(s)
    if ol: c.set_line_join(1); c.set_source_rgb(*st); c.set_line_width(ol*2); c.stroke_preserve()
    c.set_source_rgba(*f); c.fill(); c.new_path()
# ---------- LUZ
def grad(stops,y0=0,y1=H):
  g=cairo.LinearGradient(0,y0,0,y1); [g.add_color_stop_rgb(p,*q) for p,q in stops]; c.set_source(g); c.paint()
def glow(x,y,r,col=(1,.8,.4),a=.6):
  "luz suave que suma"
  if r<=0 or a<=0: return
  g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.4,*col,a*.45); g.add_color_stop_rgba(1,*col,0); c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.arc(x,y,r,0,7); c.fill(); c.restore()
def dark(a=.45,col=(.03,.04,.14)): c.set_source_rgba(*col,a); c.paint()
def spot(x,y,r,a=.75,col=(.02,.02,.08),r0=.25):
  "oscurece todo menos un circulo"
  g=cairo.RadialGradient(x,y,r*r0,x,y,r); g.add_color_stop_rgba(0,*col,0); g.add_color_stop_rgba(1,*col,a); c.set_source(g); c.paint()
def beam(x,y0,w0,y1,w1,col=(1,.93,.65),a=.35,dx=0):
  g=cairo.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.new_path(); c.move_to(x-w0/2,y0); c.line_to(x+w0/2,y0); c.line_to(x+dx+w1/2,y1); c.line_to(x+dx-w1/2,y1); c.close_path(); c.set_source(g); c.fill(); c.restore()
def dust(t,n=40,col=(1,.95,.8),a=.5,seed=1,v=12,x0=0,x1=W,y0=0,y1=H):
  R=random.Random(seed)
  for i in range(n):
    x=x0+(R.uniform(0,x1-x0)+t*R.uniform(-v,v))%(x1-x0); y=y1-(R.uniform(0,y1-y0)+t*R.uniform(v*.4,v*1.5))%(y1-y0); c.set_source_rgba(*col,a*(.4+.6*abs(sin(t*R.uniform(.5,2)+i)))); c.arc(x,y,R.uniform(1.5,4.5),0,7); c.fill()
def rain(t,n=140,a=.45):
  R=random.Random(3); c.set_line_width(3); c.set_source_rgba(.8,.88,1,a)
  for i in range(n): x=(R.uniform(0,W+300)-t*260)%(W+300)-100; y=(R.uniform(0,H)+t*R.uniform(1400,1900))%(H+100)-50; c.move_to(x,y); c.line_to(x-9,y+48)
  c.stroke()
# ---------- FONDOS
SKY=dict(dia=((0,'3E9BD6'),(.6,'A9DDF2'),(1,'F3EBCB')),alba=((0,'34407F'),(.45,'D9798B'),(.75,'FFC07A'),(1,'FFE7B0')),tarde=((0,'5A3A78'),(.45,'D9604F'),(.75,'F7A347'),(1,'FFD98A')),noche=((0,'0A0F2E'),(.6,'1D2A5E'),(1,'33467F')),tormenta=((0,'22252F'),(.6,'454B5C'),(1,'6B6F7A')),oro=((0,'B06A1F'),(.5,'E8A93A'),(1,'FCE3A0')),fuego=((0,'2A0E14'),(.5,'7A1F1C'),(1,'E0662B')))
def stars(t=0,n=110,y1=560,seed=2):
  R=random.Random(seed)
  for i in range(n): c.set_source_rgba(1,1,.92,.35+.65*abs(sin(t*R.uniform(.4,1.6)+i))); c.arc(R.uniform(0,W),R.uniform(0,y1),R.uniform(1.3,4),0,7); c.fill()
def moon(x,y,r=70): glow(x,y,r*4.5,(.7,.8,1),.5); ell(x,y,r,r,hx('FFF4CF'),0); [ell(x+a*r,y+b*r,q*r,q*r,hx('E6D9A8'),0) for a,b,q in((-.3,-.25,.2),(.35,.2,.26),(-.1,.45,.13))]
def sun(x,y,r=80,a=.9): glow(x,y,r*6,(1,.8,.45),a); ell(x,y,r,r,hx('FFF3C2'),0)
def clouds(t,y=200,n=5,col=(1,1,1,.75),seed=1,v=14,s=1):
  R=random.Random(seed)
  for i in range(n):
    x=(R.uniform(0,2400)+t*v*R.uniform(.6,1.4))%2400-240; yy=y+R.uniform(-110,110); q=R.uniform(.7,1.4)*s
    for a,b,r in((-90,12,48),(-30,-18,66),(45,-8,56),(105,14,42)): ell(x+a*q,yy+b*q,r*q*1.25,r*q*.75,col,0)
def sky(m='dia',t=0,cl=True):
  grad([(p,hx(q)) for p,q in SKY[m]],0,G+40)
  if m=='noche': stars(t)
  if cl and m in('dia','tarde','alba'): clouds(t,210,5,(1,1,1,.8) if m=='dia' else (1,.82,.74,.5))
  if m=='tormenta': clouds(t,150,9,(.2,.22,.28,.9),4,40,1.7)
def hills(y,col,amp=70,seed=1,f=1.,dx=0,lw=6):
  R=random.Random(seed); a,b,d=[R.uniform(0,6) for _ in range(3)]
  P=[(x,y-amp*(.5*sin((x+dx)*f/310+a)+.3*sin((x+dx)*f/140+b)+.2*sin((x+dx)*f/70+d))) for x in range(-40,W+81,60)]
  path(P); c.line_to(W+60,H+60); c.line_to(-60,H+60); c.close_path(); fs(col,lw)
def ground(col=hx('D9B26A'),y=G-60,t=0,seed=1,marks=True):
  c.new_path(); c.rectangle(-60,y,W+120,H); fs(col,7)
  if marks:
    R=random.Random(seed)
    for i in range(26): x,yy=R.uniform(0,W),R.uniform(y+30,H); line([(x,yy),(x+R.uniform(20,70),yy)],5,dk(col,.82))
def desert(m='dia',t=0,far=True):
  sky(m,t); q={'dia':0,'alba':.25,'tarde':.3,'noche':.62,'tormenta':.4}.get(m,0); n=hx('1C2350')
  if far: hills(640,mix(hx('C79A63'),n,q),90,3,.8)
  hills(720,mix(hx('DDB470'),n,q),60,7,1.1); ground(mix(hx('E8C583'),n,q))
def tower(x,y,w,h,col,bat=True,win=2):
  rr(x-w/2,y-h,w,h+20,4,col,7); poly([(x+w*.22,y-h),(x+w/2,y-h),(x+w/2,y+20),(x+w*.22,y+20)],dk(col,.85),0); rr(x-w/2,y-h,w,h+20,4,None,7)
  if bat: [rr(x-w/2-8+i*(w+16)/5,y-h-26,(w+16)/9,32,3,col,6) for i in range(5)]
  for i in range(win): rr(x-14,y-h+50+i*90,28,46,14,hx('3A2A3A'),5)
def city(y=G-50,kind='babilonia',seed=1,s=1.,col=None,lights=False):
  R=random.Random(seed); col=col or (hx('C9925A') if kind=='babilonia' else hx('E3D0A4'))
  if kind=='babilonia':
    for i,(w,h) in enumerate(((620,90),(500,90),(380,90),(260,90),(150,80))): rr(960-w*s/2,y-(i+1)*88*s,w*s,h*s,4,mix(col,WHT,.05*i),7); [rr(960-w*s/2+20*s+j*62*s,y-(i+1)*88*s+28*s,22*s,34*s,3,dk(col,.62),0) for j in range(int((w-30)/62))]
    poly([(960-45*s,y),(960+45*s,y),(960+22*s,y-420*s),(960-22*s,y-420*s)],dk(col,.8),6)
  else:
    rr(760,y-330*s,400*s,330*s,6,mix(col,WHT,.3),7); poly([(740,y-330*s),(960,y-410*s),(1180,y-330*s)],GOLD,7); [rr(790+i*86,y-300*s,34,300*s,4,mix(col,WHT,.55),6) for i in range(5)]
  for i in range(11):
    x=70+i*178; 
    if abs(x-960)<330*s: continue
    h=R.uniform(130,300)*s; tower(x,y,R.uniform(110,160),h,mix(col,WHT,R.uniform(0,.18)),R.random()>.3,1 if h<200 else 2)
    if lights: rr(x-14,y-h+50,28,46,14,hx('FFC95A'),5); glow(x,y-h+74,70,(1,.7,.3),.5)
  c.new_path(); c.rectangle(-60,y-70*s,W+120,110*s); fs(dk(col,.9),7); [rr(-40+i*75,y-100*s,44,36,3,dk(col,.9),6) for i in range(28)]
def bricks(col,lw=4,sx=150,sy=74,y1=H):
  c.set_source_rgb(*dk(col,.86)); c.set_line_width(lw)
  for j in range(int(y1/sy)+1):
    c.move_to(0,j*sy); c.line_to(W,j*sy)
    for i in range(int(W/sx)+2): x=i*sx+(j%2)*sx/2; c.move_to(x,j*sy); c.line_to(x,(j+1)*sy)
  c.stroke()
def column(x,y0=60,y1=G-40,w=96,col=hx('E9C98A')):
  rr(x-w/2,y0,w,y1-y0,8,col,7); [line([(x-w*.25+i*w*.25,y0+50),(x-w*.25+i*w*.25,y1-50)],5,dk(col,.8)) for i in range(3)]; rr(x-w*.75,y0-14,w*1.5,52,10,GOLD,7); rr(x-w*.75,y1-34,w*1.5,46,10,dk(col,.9),7)
def curtain(x,w,col=RED,y1=520,s=1):
  blob([(x,-30),(x+w,-30),(x+w*.9,y1*.5),(x+w*(.35 if s>0 else .95),y1),(x+w*(.05 if s>0 else .65),y1),(x+w*.1,y1*.5)],col); [line([(x+w*(.25+.22*i),0),(x+w*(.2+.2*i),y1*.45)],5,dk(col,.7)) for i in range(3)]
def palace(t=0,night=False):
  col=hx('C98F54'); c.set_source_rgb(*col); c.paint(); bricks(col,4,190,95,G)
  for x in(480,960,1440): rr(x-105,170,210,430,105,hx('17204F') if night else hx('8FD3EE'),9); 
  if night: [ell(x+a,y,3,3,WHT,0) for x in(480,960,1440) for a,y in((-50,280),(30,230),(60,390),(-20,470))]
  for x in(200,720,1200,1720): column(x)
  c.new_path(); c.rectangle(-60,G-50,W+120,H); fs(hx('8E4F3A'),7); [poly([(i*240-120,H),(i*240,H),(960+(i*240-960)*.62,G-46),(960+(i*240-120-960)*.62,G-46)],hx('A3604A'),0) for i in range(0,10)]
  for x in(340,1580): torch(x,430,t)
def room(t=0,m='dia',wx=1180,open_=1.,col=hx('D8B27C'),view=True):
  "habitacion con ventana; open_=1 abierta"
  c.set_source_rgb(*col); c.paint(); bricks(col,4,170,85,G)
  c.save(); rr(wx-190,190,380,400,20,hx('223'*2),0); rr(wx-190,190,380,400,20,None,0); c.new_path(); c.rectangle(wx-190,190,380,400); c.clip(); c.translate(wx-960*.45,190-60); c.scale(.45,.55); sky(m,t); hills(720,mix(hx('C9A66B'),hx('1C2350'),.6 if m=='noche' else 0),60,5); c.restore()
  if open_<1:
    for k in(-1,1): w=190*(1-open_); c.new_path(); rr(wx-190 if k<0 else wx+190-w,190,w,400,4,BROWN,7)
  rr(wx-206,174,412,432,14,None,16,hx('7A4E2D')); rr(wx-206,174,412,432,14,None,5); rr(wx-240,600,480,34,8,BROWN)
  if open_>0:
    for k in(-1,1): poly([(wx+k*206,176),(wx+k*(206+120*open_),150),(wx+k*(206+120*open_),640),(wx+k*206,604)],BROWN)
  c.new_path(); c.rectangle(-60,G-50,W+120,H); fs(hx('A8794B'),7)
def cave(t=0,hole=True,light=(.6,.72,1),a=.35,hx_=960):
  "foso o cueva"
  c.set_source_rgb(*hx('2C2838')); c.paint(); R=random.Random(4)
  for i in range(70): x,y,r=R.uniform(0,W),R.uniform(0,G),R.uniform(50,130); blob([(x+r*cos(q*pi/3)*R.uniform(.8,1.2),y+r*.7*sin(q*pi/3)*R.uniform(.8,1.2)) for q in range(6)],mix(hx('3B3549'),hx('4A4358'),R.random()),5,hx('221E2C'))
  if hole: ell(hx_,-10,270,110,hx('A9BEDF') if a>.2 else hx('55506A'),9); beam(hx_,20,430,G+60,1000,light,a)
  c.new_path(); c.rectangle(-60,G-50,W+120,H); fs(hx('4A4152'),7); [ell(R.uniform(0,W),R.uniform(G,H),R.uniform(12,46),R.uniform(7,18),hx('5D5368'),4) for i in range(24)]
def seaside(m='dia',t=0,y=560):
  sky(m,t); g=cairo.LinearGradient(0,y,0,H); a,b=(hx('1C2B5A'),hx('0B1230')) if m in('noche','tormenta') else (hx('3AA6C9'),hx('17567F')); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.new_path(); c.rectangle(-60,y,W+120,H); c.set_source(g); c.fill()
  for j in range(9): yy=y+18+j*j*7; line([(x,yy+(5+j*(3 if m=='tormenta' else 1.4))*sin(x/(70+j*12)+t*(1.2+.1*j)+j)) for x in range(-40,W+81,80)],4+j*.6,(1,1,1,.28))
# ---------- PERSONAS
def hand(x,y,k,a,f,open_=True):
  with T(x,y,k,r=a):
    if open_:
      for q in(-15,-5,5,15): line([(14,q*.8),(37,q*1.15)],15); 
      line([(0,-14),(12,-30)],16)
      for q in(-15,-5,5,15): line([(14,q*.8),(37,q*1.15)],8,f)
      line([(0,-14),(12,-30)],9,f)
    ell(6,0,23,21,f,6)
    if open_: ell(12,0,16,15,f,0)
    else: [line([(12,q),(26,q)],4) for q in(-8,1,10)]
def face(eyes='open',mouth='flat',look=(0,0),t=0,brow=0,f=0,hair=K,old=False,beard=None,bcol=None,sk=SK):
  x=f*14
  for k in(-1,1):
    ex=x+k*25
    if eyes in('closed','happy'): s=1 if eyes=='closed' else -1; line([(ex-13,-2),(ex,-2+s*8),(ex+13,-2)],6)
    else:
      if eyes=='open' and (t*1.0)%3.7<.12: line([(ex-13,0),(ex+13,0)],6); continue
      r=19 if eyes=='wide' else 16; ell(ex,-2,r*.88,r,WHT,5); ell(ex+look[0]*7,-2+look[1]*7,6 if eyes=='wide' else 7.5,6 if eyes=='wide' else 8.5,K,0); ell(ex+look[0]*7+2.5,-5+look[1]*7,2.4,2.4,WHT,0)
      if eyes=='half': c.save(); c.new_path(); c.rectangle(ex-24,-26,48,22); c.clip(); ell(ex,-2,r*.88,r,sk,5); c.restore(); line([(ex-15,-4),(ex+15,-4)],5)
  for k in(-1,1): line([(x+k*40,-27-brow*(-5)),(x+k*25,-32),(x+k*11,-27+brow*9)],8,hair)
  if old: [line([(x+k*46,8),(x+k*56,14)],3.5,dk(sk,.75)) for k in(-1,1)]
  if beard:
    bc=bcol or hair
    if beard=='corta': blob([(-60,2),(-54,42),(-26,66),(x*.6,74),(26,66),(54,42),(60,2),(36,24),(x,18),(-36,24)],bc,6)
    if beard=='larga': blob([(-61,2),(-58,50),(-38,98),(x*.6,128),(38,98),(58,50),(61,2),(36,24),(x,18),(-36,24)],bc,6); [line([(q,70),(q*.8,100)],4,dk(bc,.82)) for q in(-22,0,22)]
    line([(x-26,26),(x,20),(x+26,26)],11,dk(bc,.92))
  m=mouth; my=38
  if m=='talk': q=abs(sin(t*11))*abs(sin(t*4.3+1)); ell(x,my,13,3+11*q,hx('6B1F24'),5)
  elif m=='smile': line([(x-17,my-4),(x,my+7),(x+17,my-4)],6)
  elif m=='sad': line([(x-15,my+6),(x,my-3),(x+15,my+6)],6)
  elif m=='o': ell(x,my,10,13,hx('6B1F24'),5)
  elif m=='yell': ell(x,my+3,19,20,hx('6B1F24'),6); rr(x-11,my-13,22,8,3,WHT,0)
  elif m=='grin': path([(x-22,my-6),(x,my+16),(x+22,my-6)],True); fs(WHT,6)
  else: line([(x-11,my),(x+11,my)],6)
  blob([(x+f*4-9,12),(x+f*9,-6),(x+f*4+9,12),(x+f*4,18)],mix(sk,hx('C0603F'),.25),5)
def per(x,y,k=1,f=1,t=0,pose='stand',robe=hx('4E7FB5'),sash=GOLD,stripe=None,cape=None,sk=SK,hair=hx('3A241C'),beard=None,bcol=None,old=False,head=None,hcol=None,eyes='open',mouth='flat',look=None,brow=0,L=(-62,120),R=(62,120),hl=True,hr=True,al=1.2,ar=1.2,item=None,rot=0,long=False,tilt=0):
  """persona. (x,y)=pies. mide ~430*k. f=1 mira a la derecha, -1 a la izquierda.
  pose stand|walk|run|kneel|sit. L,R = manos relativas a los hombros. hl/hr=mano abierta. al/ar=angulo de la mano.
  head: None|pano|corona|turbante|casco|capucha. beard: None|corta|larga. item=funcion() que se dibuja en la mano R (origen en la mano)"""
  look=(f*.7,0) if look is None else look; ph=t*(11 if pose=='run' else 7); bob={'walk':5*abs(sin(ph)),'run':14*abs(sin(ph))}.get(pose,1.6*sin(t*2.2))
  with T(x,y,k,r=rot):
    sh=-262; hem=0
    if pose=='kneel': sh=-172
    if pose=='sit': sh=-214
    sh-=bob; lean={'run':f*20,'walk':f*6}.get(pose,0)
    ell(0,6,105 if pose!='kneel' else 130,15,(0,0,0,.25),0)
    if cape: blob([(lean-50,sh+4),(lean+50,sh+4),(78-f*30,-30),(-78-f*30,-30)],cape)
    if pose in('stand','walk','run'):
      a=(0,0) if pose=='stand' else (sin(ph),sin(ph+pi)); st=26 if pose=='walk' else 52
      for q,o in((a[0],-24),(a[1],24)): fx=o*(1 if pose=='stand' else .3)+q*st; fy=-max(0,cos(ph+(0 if o<0 else pi)))*(16 if pose!='run' else 40)*(pose!='stand'); limb([(o*.7,-70),(fx,-12+fy)],22,sk); ell(fx+f*9,-7+fy,27,12,sk,6); line([(fx-6,-14+fy),(fx+16*f,-12+fy)],5,BROWN)
      B=[(lean-46,sh+8),(lean+46,sh+8),(66+a[1]*12,-44),(-66+a[0]*12,-44)]
    elif pose=='kneel':
      blob([(-20,-90),(f*70,-80),(f*92,-22),(f*70,-2),(-f*88,-2),(-f*96,-24),(-f*50,-70)],dk(robe,.9)); ell(-f*104,-9,26,12,sk,6); B=[(-46,sh+8),(46,sh+8),(70,-26),(-70,-26)]
    elif abs(f)<.3:
      [limb([(q*34,-60),(q*40,-14)],24,sk) or ell(q*44,-7,24,13,sk,6) for q in(-1,1)]; blob([(-70,-104),(70,-104),(92,-70),(80,-30),(0,-22),(-80,-30),(-92,-70)],dk(robe,.92)); B=[(-46,sh+8),(46,sh+8),(66,-60),(-66,-60)]
    else:
      blob([(-60,-100),(f*30,-112),(f*118,-98),(f*122,-24),(f*84,-22),(f*70,-60),(-60,-54)],dk(robe,.9)); ell(f*112,-9,30,12,sk,6); B=[(-46,sh+8),(46,sh+8),(66,-56),(-66,-56)]
    path([(B[0][0]+10,B[0][1]-8),(B[1][0]-10,B[1][1]-8),(B[1][0]+8,B[1][1]+24),((B[1][0]+B[2][0])/2+2,(B[1][1]+B[2][1])/2),B[2],((B[2][0]+B[3][0])/2,B[2][1]+8),B[3],((B[0][0]+B[3][0])/2-2,(B[0][1]+B[3][1])/2),(B[0][0]-8,B[0][1]+24)],True); fs(robe,7)
    h_=B[2][1]-B[0][1]; wy=sh+8+h_*.5
    if stripe: 
      for q in(-.42,.42): line([(lean+q*70,sh+18),(q*118,B[2][1]-4)],11,stripe)
    line([(-22,wy+34),(-28,B[2][1]-12)],4,dk(robe,.75)); line([(20,wy+34),(27,B[2][1]-12)],4,dk(robe,.75))
    if sash: rr(lean*.5-59,wy,118,24,10,sash,6)
    def arm(sg,Q,o,a):
      s0=(lean+sg*44,sh+24); q=(lean+Q[0],sh+Q[1]); mx,my=(s0[0]+q[0])/2,(s0[1]+q[1])/2; d=math.hypot(q[0]-s0[0],q[1]-s0[1]); b=max(0,110-d)*.45+8; dx,dy=(q[1]-s0[1])/(d+1),-(q[0]-s0[0])/(d+1); s_=sg if dx*sg>=0 else -sg; e=(mx+dx*b*s_,my+dy*b*s_)
      an=math.atan2(q[1]-e[1],q[0]-e[0]); limb([s0,e,q],19,sk); w=(e[0]+(q[0]-e[0])*.35,e[1]+(q[1]-e[1])*.35); limb([s0,e,w],33,robe); return q,an
    ps=arm(-1,L,hl,al); hand(*ps[0],.9,ps[1],sk,hl)
    hy=sh-58; 
    with T(lean*1.3,hy,1,r=tilt+(f*.10 if pose=='run' else 0)):
      if head in('pano','capucha'): q=hcol or BEIGE; blob([(-78,-30),(-60,-80),(0,-96),(60,-80),(78,-30),(84,50),(62,96),(-62,96),(-84,50)],dk(q,.88))
      if long or (head is None and beard!='x' and long): blob([(-74,-20),(-50,-78),(50,-78),(74,-20),(80,60),(52,88),(-52,88),(-80,60)],hair)
      ell(0,0,66,70,sk); [ell(q*66,8,11,15,sk,6) for q in((-1,1) if abs(f)<.5 else (-f,))] if head not in('pano','capucha') else None
      if head not in('pano','capucha') and hair:
        blob([(-70,2),(-74,-44),(-40,-84),(8,-92),(52,-78),(74,-38),(69,2),(54,-30),(18,-46),(-24,-42),(-54,-28)],hair,6)
      face(eyes,mouth,look,t,brow,f*.8,hair or bcol or K,old,beard,bcol,sk)
      if head in('pano','capucha'): q=hcol or BEIGE; blob([(-74,8),(-76,-40),(-46,-86),(0,-98),(46,-86),(76,-40),(74,8),(56,-34),(0,-50),(-56,-34)],q); (line([(-68,-42),(0,-62),(68,-42)],12,sash or BROWN) if head=='pano' else None)
      if head=='corona': poly([(-60,-46),(-70,-108),(-36,-80),(0,-124),(36,-80),(70,-108),(60,-46)],GOLD); rr(-63,-58,126,22,6,hx('D9921E'),6); [ell(q,-47,7,7,g,4) for q,g in((-36,RED),(0,hx('3E8EC9')),(36,RED))]
      if head=='turbante': q=hcol or hx('F0E6D0'); ell(0,-62,78,42,q); line([(-70,-52),(0,-86),(66,-72)],5,dk(q,.75)); line([(-60,-40),(10,-58),(72,-50)],5,dk(q,.75)); ell(0,-62,12,14,RED,5)
      if head=='casco': blob([(-70,-22),(-64,-76),(0,-122),(64,-76),(70,-22),(0,-40)],hx('B9A06A')); line([(0,-118),(0,-46)],6)
    if item:
      q=(lean+R[0],sh+R[1])
      with T(*q): item()
    ps=arm(1,R,hr,ar); hand(*ps[0],.9,ps[1],sk,hr)
def crowd(y,n=9,x0=100,x1=1820,k=.55,t=0,seed=1,f=1,mouth='flat',eyes='open',pose='stand',L=(-50,110),R=(50,110)):
  Rn=random.Random(seed); cols=['A8553F','4E7FB5','7A8F4E','B98A3E','7B5A8C','5E8E8A','A86F6F','C7A05A']
  for i in range(n):
    bt=Rn.choice([None,'corta','larga']); hd=Rn.choice([None,'pano','turbante','pano']); fem=bt is None and Rn.random()<.6
    per(x0+(x1-x0)*i/max(1,n-1)+Rn.uniform(-14,14),y+Rn.uniform(-10,16),k*Rn.uniform(.92,1.08),f,t+i*.7,pose,hx(Rn.choice(cols)),hx(Rn.choice(['F2B632','E6D3A8','7A4E2D'])),None,None,Rn.choice([SK,SK2,SK3,hx('E8B088')]),hx(Rn.choice(['2A1A16','4A2E20','6B4A32'])),bt,None,False,'capucha' if fem else hd,hx(Rn.choice(['E6D3A8','C96F5A','6F93B0','F0E6D0'])),eyes,mouth,None,0,L,R)
# ---------- ANIMALES
def lion(x,y,k=1,f=1,t=0,pose='stand',eyes='open',mouth='closed',mane=True):
  "leon. pose stand|walk|lie|sit. mouth closed|roar|smile"
  B=hx('D99A45'); M=hx('8A4A20'); 
  with T(x,y,k*f,k):
    ell(0,6,230,20,(0,0,0,.28),0); w=.06*sin(t*3)
    if pose in('stand','walk'):
      ph=t*5 if pose=='walk' else 0; line([(-190,-190),(-270,-170+20*sin(t*2)),(-300,-250+20*sin(t*2))],34); line([(-190,-190),(-270,-170+20*sin(t*2)),(-300,-250+20*sin(t*2))],20,B); ell(-302,-262+20*sin(t*2),26,32,M)
      for q,o in((-150,0),(-100,pi),(80,pi),(130,0)): fx=q+26*sin(ph+o)*(pose=='walk'); limb([(q,-120),(fx,-16)],40,B if o==0 else dk(B,.88)); ell(fx+12,-12,34,17,B,6)
      blob([(-215,-190),(-120,-235),(60,-240),(170,-200),(170,-110),(40,-88),(-110,-92),(-205,-120)],B); hd=(190,-235)
    elif pose=='sit':
      line([(-100,-30),(-190,-20),(-230,-70+14*sin(t*2))],34); line([(-100,-30),(-190,-20),(-230,-70+14*sin(t*2))],20,B); ell(-234,-82+14*sin(t*2),24,30,M); blob([(-130,0),(-140,-90),(-70,-210),(60,-240),(110,-150),(90,0)],B); [limb([(q,-120),(q+6,-16)],40,B) for q in(40,88)]; [ell(q+16,-12,34,17,B,6) for q in(40,88)]; ell(-70,-28,80,34,B); hd=(80,-280)
    else:
      line([(-200,-50),(-290,-24),(-350,-60+10*sin(t*1.6))],32); line([(-200,-50),(-290,-24),(-350,-60+10*sin(t*1.6))],18,B); ell(-356,-68+10*sin(t*1.6),24,28,M); blob([(-240,-10),(-245,-90),(-150,-150-3*sin(t*2)),(40,-150),(160,-110),(180,-10)],B); limb([(110,-40),(230,-18)],38,B); ell(246,-15,36,17,B,6); ell(-130,-20,80,28,dk(B,.92)); hd=(170,-150+3*sin(t*2))
    with T(*hd,1,r=(-.16 if mouth=='roar' else 0)+w*.3):
      if mane: blob([((142+(12 if i%2 else -12))*cos(i*pi/11),(136+(12 if i%2 else -12))*sin(i*pi/11)) for i in range(22)],M); blob([((112+(8 if i%2 else -8))*cos(i*pi/9),(106+(8 if i%2 else -8))*sin(i*pi/9)) for i in range(18)],hx('A85F2A'),0)
      [ell(q*68,-70,27,27,B) for q in(-1,1)]; ell(0,0,86,82,B); ell(14,34,54,38,hx('F2D29A'),5)
      for q in(-1,1):
        ex=8+q*32
        if eyes=='closed': line([(ex-14,-16),(ex,-9),(ex+14,-16)],6)
        else: ell(ex,-16,14,16,hx('FFE27A'),5); ell(ex+3,-15,5,10,K,0); line([(ex-16,-35+q*8),(ex+15,-35-q*8)],9,M) if eyes=='angry' else None
      blob([(-6,12),(34,12),(14,32)],hx('4A2A22'),5)
      if mouth=='roar': ell(14,62,34,30+4*sin(t*20),hx('6B1F24')); [poly([(14+q*20-7,40),(14+q*20+7,40),(14+q*20,62)],WHT,4) for q in(-1,1)]; [poly([(14+q*17-6,86),(14+q*17+6,86),(14+q*17,68)],WHT,4) for q in(-1,1)]
      else: line([(-12,50),(14,44),(40,50)] if mouth=='closed' else [(-16,42),(0,52),(14,42),(28,52),(44,42)],6); line([(14,32),(14,44)],5)
      for q in(-1,1): [line([(14+q*36,38+j*8),(14+q*84,32+j*14)],3) for j in range(2)]
def sheep(x,y,k=1,f=1,t=0):
  with T(x,y,k*f,k): [limb([(q,-50),(q,-8)],12,hx('4A3A3A')) for q in(-45,-20,30,50)]; blob([((88+(9 if i%2 else -6))*cos(i*pi/9),-85+(56+(8 if i%2 else -5))*sin(i*pi/9)) for i in range(18)],hx('F5F0E4')); ell(92,-104+3*sin(t*2),30,34,hx('4A3A3A'),6); ell(98,-110,6,7,WHT,0); ell(100,-109,3,4,K,0); ell(66,-120,16,8,hx('4A3A3A'),5,-.4)
def dove(x,y,k=1,f=1,t=0):
  with T(x,y,k*f,k): w=sin(t*13)*50; blob([(-20,0),(-60,-70-w),(30,-20)],WHT,6); blob([(-80,10),(-20,-22),(50,-16),(78,-30),(92,-14),(60,14),(-10,26)],WHT,6); poly([(90,-18),(112,-12),(90,-8)],hx('F2A63A'),5); ell(76,-18,4,4,K,0); blob([(0,0),(-40,-90-w),(50,-14)],WHT,6)
def camel(x,y,k=1,f=1,t=0,walk=True):
  B=hx('C99A5B')
  with T(x,y,k*f,k):
    for q,o in((-100,0),(-70,pi),(70,pi),(100,0)): fx=q+22*sin(t*4+o)*walk; limb([(q,-170),(fx,-10)],22,B if o==0 else dk(B,.88))
    blob([(-140,-190),(-90,-250),(-60,-330),(-10,-260),(30,-335),(70,-255),(130,-220),(120,-150),(-110,-145)],B); limb([(120,-200),(190,-200),(200,-330)],36,B); blob([(175,-370),(225,-380),(275,-345),(268,-318),(200,-316)],B); ell(220,-352,6,7,K,0); rr(-50,-262,80,70,8,RED)
def fish(x,y,k=1,f=1,t=0,col=hx('4A7FB0'),eye='open'):
  "pez enorme"
  with T(x,y,k*f,k): blob([(-420,0),(-560,-150+20*sin(t*2)),(-520,0),(-560,150-20*sin(t*2))],dk(col,.85)); blob([(-440,0),(-250,-170),(100,-210),(380,-90),(430,30),(340,140),(60,200),(-240,140)],col); blob([(420,40),(330,140),(60,200),(-200,150),(100,120)],hx('D5E6EE')); line([(425,45),(330,70),(230,60)],10); ell(270,-40,30,32 if eye=='open' else 6,WHT); ell(278,-38,13,15,K,0); blob([(20,60),(-60,190+20*sin(t*3)),(100,110)],dk(col,.8))
# ---------- OBJETOS
def torch(x,y,t=0,k=1,light=True):
  with T(x,y,k):
    line([(0,0),(0,110)],24); line([(0,0),(0,110)],12,BROWN); rr(-24,-12,48,30,6,hx('5A4A4A')); s=1+.1*sin(t*17)+.07*sin(t*29); blob([(-24,-8),(-30,-44),(-8,-70*s),(4,-110*s),(22,-62*s),(28,-34),(22,-8)],hx('F2702A'),6); blob([(-12,-8),(-14,-34),(2,-68*s),(15,-32),(11,-8)],hx('FFD95A'),0)
  if light: glow(x,y-40*k,330*k*(1+.04*sin(t*13)),(1,.6,.25),.55)
def fire(x,y,k=1,t=0): 
  [line([(x-60*k,y+(8*q)),(x+60*k,y-(8*q))],24*k,BROWN) for q in(-1,1)]
  for i,q in enumerate((-34,0,34,-14,18)): s=1+.18*sin(t*(11+i*2)+i); blob([(x+(q-24)*k,y),(x+(q-22)*k,y-50*k*s),(x+q*k,y-(130 if i==1 else 95)*k*s),(x+(q+22)*k,y-46*k*s),(x+(q+24)*k,y)],(hx('F2702A'),hx('FFB03A'))[i>2],6 if i<3 else 0)
  glow(x,y-60*k,420*k*(1+.05*sin(t*13)),(1,.55,.2),.6)
def throne(x,y,k=1): 
  with T(x,y,k): rr(-150,-470,300,470,40,GOLD,8); rr(-115,-430,230,330,26,RED,7); [ell(q,-478,30,30,hx('D9921E')) for q in(-140,0,140)]; rr(-180,-160,360,120,16,GOLD); rr(-190,-60,380,64,10,hx('D9921E'))
def scroll(x,y,k=1,r=0,lines=5,seal=False,title=None):
  with T(x,y,k,r=r): rr(-120,-150,240,300,6,hx('F3E3B8')); [rr(-142,q,284,34,16,hx('D9BB7A')) for q in(-168,134)]; [line([(-85,-85+i*38),(85-(i%3)*25,-85+i*38)],7,hx('8A6A45')) for i in range(lines)]; (text(title,0,-112,30,hx('6B2A20'),0,maxw=200) if title else None); ((ell(60,100,34,34,RED),ell(60,100,19,19,hx('8E211C'),4)) if seal else None)
def boulder(x,y,r=200,col=STONE,seal=0,rot=0):
  with T(x,y,1,r=rot): blob([(r*q*cos(i*pi/5),r*q*.94*sin(i*pi/5)) for i,q in enumerate((1,.95,1.04,.97,1,1.03,.94,1.02,.98,1.02))],col,9); blob([(-r*.6,-r*.5),(-r*.1,-r*.78),(r*.3,-r*.65),(-r*.2,-r*.45)],mix(col,WHT,.25),0); [line(P,5,dk(col,.7)) for P in(((-r*.3,r*.1),(-r*.05,r*.25),(-r*.1,r*.5)),((r*.3,-r*.2),(r*.5,0)))]
  if seal>0: line([(x-r,y),(x+r,y)],14,hx('D9BB7A')); ell(x,y,56*seal,56*seal,RED,8); ell(x,y,34*seal,34*seal,hx('8E211C'),5); text('D',x,y,44*seal,hx('E8A08A'),0)
def halo(x,y,r=300,t=0,col=(1,.93,.65)): 
  glow(x,y,r*1.6,col,.75); c.save(); c.set_operator(cairo.OPERATOR_SCREEN)
  for i in range(18): q=i*pi/9+t*.12; c.new_path(); c.move_to(x,y); c.line_to(x+r*1.8*cos(q),y+r*1.8*sin(q)); c.line_to(x+r*1.8*cos(q+.12),y+r*1.8*sin(q+.12)); c.close_path(); c.set_source_rgba(*col,.12); c.fill()
  c.restore()
def angel(x,y,k=1,t=0,f=1,L=(-120,60),R=(120,60),**kw):
  halo(x,y-250*k,330*k,t)
  for s in(-1,1):
    w=8*sin(t*1.8); blob([(x+s*30*k,y-230*k),(x+s*150*k,y-(400+w)*k),(x+s*310*k,y-(430+w)*k),(x+s*290*k,y-300*k),(x+s*240*k,y-190*k),(x+s*150*k,y-110*k),(x+s*50*k,y-140*k)],hx('FFFBEA'),6,hx('C9A95A')); [line([(x+s*(90+i*45)*k,y-(230+i*22)*k),(x+s*(170+i*45)*k,y-(200+i*50)*k)],4,hx('E0C98A')) for i in range(3)]
  per(x,y,k,f,t,robe=hx('FFF8E0'),sash=GOLD,hair=hx('E8C25A'),long=True,L=L,R=R,**kw)
def tent(x,y,k=1,col=hx('A8553F')): 
  with T(x,y,k): poly([(-260,0),(-60,-250),(60,-250),(260,0)],col); [poly([(-260+i*104,0),(-208+i*104,0),(-48+i*24,-250),(-60+i*24,-250)],mix(col,WHT,.3),0) for i in range(5)]; poly([(-260,0),(-60,-250),(60,-250),(260,0)],None); poly([(-60,0),(0,-190),(60,0)],hx('3A2420'))
def boat(x,y,k=1,t=0,sail=True): 
  with T(x,y+8*sin(t*1.5),k,r=.04*sin(t*1.1)):
    if sail: line([(0,-40),(0,-430)],20); line([(0,-40),(0,-430)],9,BROWN); blob([(10,-410),(200,-300),(190,-120),(10,-90)],hx('F3E8CC'))
    blob([(-280,-60),(280,-60),(220,60),(-210,60)],BROWN); [line([(-250+q*14,-26+q*30),(250-q*14,-26+q*30)],5,dk(BROWN,.7)) for q in(0,1,2)]
def tree(x,y,k=1,palm=True,t=0): 
  with T(x,y,k):
    if palm: limb([(0,0),(18,-160),(6,-330)],26,hx('A3713F')); [line([(6,-330),(6+130*cos(q),-370+40*sin(q)),(6+210*cos(q+.02*sin(t)),-330+130*abs(cos(q))-20)],26,K) or line([(6,-330),(6+130*cos(q),-370+40*sin(q)),(6+210*cos(q+.02*sin(t)),-330+130*abs(cos(q))-20)],15,hx('5E8E3F')) for q in(-2.9,-2.3,-1.57,-.8,-.25)]
    else: limb([(0,0),(-6,-90),(4,-180)],40,hx('7A5A3A')); [ell(a,b,r,r*.8,hx('6F8F4A')) for a,b,r in((-80,-210,90),(80,-215,95),(0,-280,110))]
def bubble(x,y,w,h,s,L,size=54,tail=(-60,70),col=K):
  if s<=0: return
  with T(x,y,s):
    poly([(tail[0]*.4-24,h/2-14),(tail[0]*.4+24,h/2-14),(tail[0],h/2+tail[1])],WHT); rr(-w/2,-h/2,w,h,42,WHT); poly([(tail[0]*.4-18,h/2-20),(tail[0]*.4+18,h/2-20),(tail[0]*.4,h/2)],WHT,0)
    [text(q,0,(i-(len(L)-1)/2)*size*1.08,size,col,0,maxw=w-50) for i,q in enumerate(L)]
def cross(x,y,s):
  if s>0: 
    with T(x,y,s,r=.0): line([(-70,-70),(70,70)],52); line([(70,-70),(-70,70)],52); line([(-70,-70),(70,70)],30,hx('E0423A')); line([(70,-70),(-70,70)],30,hx('E0423A'))
def label(s,x,y,size,q,f=WHT,r=0): text(s,x,y,size,f,12,r,back(q))
