# Biblioteca de dibujo para historias de la Biblia. Lienzo 1920x1080. Suelo habitual G=860. Zona de subtitulos: y>930.
import cairo, math, json, random, os
from math import sin,cos,pi
W,H,G=1920,1080,860
K=(.09,.06,.10)
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
WHT=(1,1,1); GOLD=hx('F2B632'); RED=hx('B8322C'); SK=hx('D9986B'); SK2=hx('B9764A'); SK3=hx('8A5432'); BEIGE=hx('E6D3A8'); BROWN=hx('7A4E2D'); STONE=hx('8C8391')
c=None
SOMBRA=True  # poner lib.SOMBRA=False para personas flotando (agua, vuelo)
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
    if ol: c.set_line_join(1); c.set_source_rgba(*st); c.set_line_width(ol*2); c.stroke_preserve()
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
    if SOMBRA: ell(0,6,105 if pose!='kneel' else 130,15,(0,0,0,.25),0)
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
      if head=='cinta': line([(-68,-26),(-36,-48),(0,-54),(36,-48),(68,-26)],20); line([(-68,-26),(-36,-48),(0,-54),(36,-48),(68,-26)],10,hcol or RED); (line([(-f*66,-24),(-f*92,-4),(-f*88,26)],14),line([(-f*66,-24),(-f*92,-4),(-f*88,26)],6,hcol or RED)) if abs(f)>.5 else None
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

# ---------- MAR, BARCO, PEZ (Jonas)
def waves(t,y,amp=20,col=hx('1F5F88'),sp=1.,ph=0,foam=True,wl=1.):
  "franja de olas desde y hasta abajo"
  P=[(x,y+amp*(.6*sin(x/(150*wl)+t*1.7*sp+ph)+.4*sin(x/(83*wl)-t*1.1*sp+ph*2))) for x in range(-160,W+221,40)]
  path(P); c.line_to(W+220,H+200); c.line_to(-160,H+200); c.close_path(); fs(col,6)
  if foam: line([(a,b+13) for a,b in P],6,(1,1,1,.5))
def sea_back(m='tormenta',t=0,amp=40,y=610):
  sky(m,t); q=m in('noche','tormenta'); waves(t,y,amp*.5,hx('2A3F5E') if q else hx('3E9CC0'),.8,1,False,.8); waves(t,y+70,amp*.8,hx('22385A') if q else hx('2F86AE'),.9,2.4)
def sea_front(m='tormenta',t=0,amp=40,y=800):
  q=m in('noche','tormenta'); waves(t,y,amp,hx('1B3050') if q else hx('25759C'),1.,.4); waves(t,y+105,amp*1.1,hx('14263F') if q else hx('1B5F85'),1.2,3.1)
def bolt(x,y0=-20,y1=480,a=1.,seed=1):
  R=random.Random(seed); P=[(x+(R.uniform(-60,60) if i else 0),y0+(y1-y0)*i/6) for i in range(7)]; glow(x,y1*.5,600,(.8,.85,1),.5*a); line(P,20,(1,1,1,.35*a)); c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; fs(None,8,(1,1,.92,a))
def ship(x,y,k=1,t=0,roll=.04,sail='full',crew=None,oars=0,cut=None,f=1,bob=10):
  """barco antiguo, ~1150*k de ancho; (x,y)=linea de flotacion. sail full|torn|None. crew()=dibuja gente detras de la borda (cubierta en y=-95).
  oars=n remos en movimiento; cut()=dibuja el interior visible dentro del casco (ventana de x -230..230, y -70..90)"""
  with T(x,y+bob*sin(t*1.5),k*f,k,roll*sin(t*1.25)):
    line([(0,-60),(0,-640)],30); line([(0,-60),(0,-640)],16,BROWN)
    for s in(-1,1): line([(0,-625),(s*470,-130)],5,hx('5A4632'))
    if sail=='full': b=14*sin(t*2); line([(-270,-590),(270,-590)],24); line([(-270,-590),(270,-590)],12,BROWN); blob([(-255,-580),(0,-572),(255,-580),(290+b,-400),(250,-235),(0,-215+b),(-250,-235),(-250+b,-400)],hx('F1E3C2')); [line([(q,-570),(q*1.1+b*.6,-400),(q,-236)],12,hx('C4573A')) for q in(-150,0,150)]
    if sail=='torn': line([(-270,-590),(270,-560)],24); line([(-270,-590),(270,-560)],12,BROWN); [blob([(a,-582),(a+110,-574),(a+130+30*sin(t*9+a),-470),(a+70+50*sin(t*8+a),-400-q),(a+30+30*sin(t*10+a),-480)],hx('D8CBB0'),6) for a,q in((-250,0),(-110,60),(40,10),(140,50))]
    if sail=='roll': line([(-270,-590),(270,-590)],46); line([(-270,-590),(270,-590)],32,hx('F1E3C2')); [line([(q,-608),(q,-572)],6,BROWN) for q in(-180,-60,60,180)]
    if crew: crew()
    path([(-600,-235),(-545,-120),(-300,-92),(0,-85),(300,-92),(520,-125),(610,-290)]); c.curve_to(600,-60,500,110,300,120); c.line_to(-330,120); c.curve_to(-500,110,-570,-40,-600,-235); c.close_path(); fs(hx('8C5A34'),8)
    for j in range(3): line([(-555+j*26,-70+j*54),(0,-40+j*50),(555-j*36,-78+j*56)],5,hx('5E3A20'))
    line([(-595,-225),(-545,-118),(-300,-90),(0,-83),(300,-90),(520,-123),(606,-280)],20); line([(-595,-225),(-545,-118),(-300,-90),(0,-83),(300,-90),(520,-123),(606,-280)],10,hx('C98A4A'))
    ell(470,-62,26,20,WHT,6); ell(476,-60,10,12,K,0)
    for i in range(oars):
      q=-330+i*660/max(1,oars-1); a=.55*sin(t*3.2); line([(q,-62),(q-150*sin(a)-30,215-34*cos(t*3.2))],20); line([(q,-62),(q-150*sin(a)-30,215-34*cos(t*3.2))],10,hx('C79A63'))
    if cut: c.save(); rr(-240,-72,480,172,50,hx('2A1A14'),0); rr(-240,-72,480,172,50,None,0); c.new_path(); c.arc(0,0,1,0,.01); c.new_path(); c.rectangle(-240,-72,480,172); c.clip(); cut(); c.restore(); rr(-240,-72,480,172,50,None,12)
def splash(x,y,t,k=1):
  "salpicadura: t desde el golpe"
  if not .09<t<1.4: return
  for i in range(15): a=-pi/2+(i-7)*.17; v=(420+90*(i%3))*k; X=x+v*cos(a)*t*1.3; Y=y+v*sin(a)*t*1.5+620*k*t*t; ell(X,Y,(18-(i%4)*3)*k*(1.3-t*.7),(24-(i%4)*3)*k*(1.3-t*.7),hx('BFE3F2'),4)
  ell(x,y,(60+230*t)*k,(14+34*t)*k,None,7,0,(1,1,1,.8*(1-t/1.4)))
def under(t=0,deep=0.,rays=True):
  "bajo el agua. deep 0 (claro) a 1 (abismo)"
  a=(hx('2C8DB0'),hx('0F4468'),hx('071C38')); b=(hx('0E2A4C'),hx('081730'),hx('030814')); grad([(i*.5,mix(a[i],b[i],deep)) for i in range(3)])
  if rays: [beam(300+i*330+40*sin(t*.5+i),-20,120,900,360,(.6,.9,1),.24*(1-deep*.75),-120) for i in range(5)]
def bubbles(t,x0=0,x1=W,n=24,seed=3,y0=-40,y1=H,a=.7):
  R=random.Random(seed)
  for i in range(n): r=R.uniform(5,18); x=R.uniform(x0,x1)+14*sin(t*2+i); y=y1-(R.uniform(0,y1-y0)+t*R.uniform(90,210))%(y1-y0); ell(x,y,r,r,(.8,.95,1,.18*a),4,0,(.85,.97,1,a)); ell(x-r*.3,y-r*.35,r*.22,r*.22,(1,1,1,a),0)
def weed(x,y,h,t=0,col=hx('2F7A4E'),n=6,w=20):
  P=[(x+26*sin(t*1.3+i*.8+x)*(i/n),y-h*i/n) for i in range(n+1)]; line(P,w+12); line(P,w,col)
  for i in range(1,n): s=1 if i%2 else -1; X,Y=P[i]; blob([(X,Y+6),(X+s*34,Y-26),(X+s*62,Y-20),(X+s*36,Y+6)],col,5)
def bigfish(x,y,k=1,f=1,t=0,open_=0.,col=hx('3C5F86'),eye=True,glowin=0.,inside=None):
  "gran pez (no ballena), ~1250*k de largo; mira a la derecha con f=1. open_=boca 0..1; inside()=dibujo visto en el vientre"
  B=mix(col,WHT,.55)
  with T(x,y,k*f,k,.02*sin(t*1.2)):
    w=30*sin(t*2.4)
    blob([(-470,0),(-640,-190+w),(-720,-210+w),(-650,-10+w*.5),(-720,200+w),(-630,170+w)],dk(col,.82),9); blob([(-180,-205),(-60,-330),(150,-300),(210,-205)],dk(col,.82),9); [line([(-110+i*75,-215),(-50+i*65,-285)],5,dk(col,.6)) for i in range(4)]
    o=open_; blob([(-520,10),(-330,-150),(-20,-240),(300,-205),(520,-110-70*o),(585,-30-90*o),(470,20),(500,70+80*o),(430,140+70*o),(150,215),(-180,190),(-400,90)],col,10)
    blob([(440,95+70*o),(300,165),(60,205),(-180,182),(-380,88),(-120,110),(180,110)],B,0)
    if o>.05: blob([(585,-30-90*o),(330,-8),(250,18),(330,40),(500,70+80*o),(520,30)],hx('2A0F18'),8); [poly([(540-i*52-10,-28-78*o+i*17*o+i*2),(540-i*52+14,-32-78*o+i*18*o+i*2),(540-i*52,0-76*o+i*18*o)],WHT,4) for i in range(4)]
    else: line([(585,-28),(480,22),(350,38)],11)
    for i in range(4): line([(-300+i*120,-60+20*(i%2)),(-270+i*120,-35+20*(i%2)),(-240+i*120,-60+20*(i%2))],6,dk(col,.72)); line([(-240+i*120,20),(-210+i*120,45),(-180+i*120,20)],6,dk(col,.72))
    line([(215,-120),(180,-10),(215,100)],9,dk(col,.6))
    if glowin or inside: ell(-60,20,190,125,hx('5A2430'),8); glow(-60,20,300,(1,.75,.4),glowin)
    if inside: inside()
    if not (glowin or inside): blob([(90,70),(-30,210+w*.6),(-90,230+w*.6),(-40,90)],dk(col,.8),8)
    if eye: ell(360,-95-30*o,42,44,WHT,8); ell(372,-92-30*o,20,23,K,0); ell(379,-101-30*o,7,7,WHT,0); line([(312,-142-30*o),(360,-152-30*o),(410,-134-30*o)],10)
def belly(t=0,light=.25):
  "dentro del pez"
  grad([(0,hx('2A0F1E')),(.55,hx('5A2434')),(1,hx('1E0A16'))]); s=1+.012*sin(t*1.6)
  for i in range(6): r=(1150-i*165)*s; ell(960,500,r,r*.62,mix(hx('3A1626'),hx('7A3444'),i/6),16,0,hx('1E0A16')); ell(960,500,r-18,r*.62-16,None,7,0,(1,.6,.6,.12))
  path([(-60,880),(300,845+6*sin(t*1.6)),(960,865),(1600,842-6*sin(t*1.6)),(1990,880)]); c.line_to(1990,1200); c.line_to(-60,1200); c.close_path(); fs(hx('3A1828'),8)
  for i in range(7): ell(120+i*290,930+20*(i%2),90,15,(.5,.75,.85,.35),4)
  if light: glow(960,420,760,(.55,.8,1),light)
def hold(t=0,sway=.05):
  "bodega del barco, de madera, con lampara que se mueve"
  col=hx('5E3B24'); c.set_source_rgb(*col); c.paint(); [line([(-60,q*110),(W/2,q*110+26),(W+60,q*110)],7,dk(col,.7)) for q in range(9)]
  for x in(150,560,1360,1770): blob([(x-30,-40),(x+30,-40),(x+44*(1 if x<960 else -1)+26,430),(x+30,G),(x-30,G),(x+44*(1 if x<960 else -1)-30,430)],hx('7A4E2D'),8)
  c.new_path(); c.rectangle(-60,G-40,W+120,400); fs(hx('4A2E1C'),8); [line([(-60,G+20+i*62),(W+60,G+20+i*62)],6,hx('36200F')) for i in range(4)]
  a=.35*sin(t*1.5)*sway/.05
  with T(960,-20,1,r=a): line([(0,0),(0,200)],8); rr(-34,200,68,84,16,hx('C98A3A'),7); ell(0,244,16,24,hx('FFE08A'),0)
  glow(960-244*sin(a),-20+244*cos(a),760,(1,.65,.28),.6)
def jar(x,y,k=1,col=hx('B9683E'),r=0):
  with T(x,y,k,r=r): blob([(-30,0),(-62,-80),(-48,-150),(-22,-170),(-26,-200),(26,-200),(22,-170),(48,-150),(62,-80),(30,0)],col); line([(-54,-110),(0,-98),(54,-110)],8,hx('F0DDB0')); [line([(s*24,-185),(s*66,-175),(s*52,-135)],8) for s in(-1,1)]
def crate(x,y,s=130,r=0):
  with T(x,y,1,r=r): rr(-s/2,-s,s,s,6,hx('B98550'),8); [line([(-s/2+6,-s*q),(s/2-6,-s*q)],5,hx('7A4E2D')) for q in(.33,.66)]; line([(-s/2+8,-8),(s/2-8,-s+8)],12,hx('8F6238'))
def sack(x,y,k=1,col=hx('CDB083'),r=0):
  with T(x,y,k,r=r): blob([(-80,0),(-92,-60),(-44,-112),(-18,-122),(-34,-158),(34,-158),(18,-122),(44,-112),(92,-60),(80,0)],col); line([(-22,-122),(22,-122)],12,BROWN)
def nineveh(y=G-40,s=1.,t=0,col=hx('C99B62'),gate=True,lights=False):
  "ciudad amurallada asiria, con puerta grande de arco y franja azul; y=base de la muralla"
  with T(960,y,s):
    R=random.Random(11); B=hx('2F6E9E')
    for i in range(15): x=-980+i*140; h=R.uniform(330,520); tower(x,0,R.uniform(100,150),h,mix(col,WHT,R.uniform(.08,.3)),R.random()>.4,2); (glow(x,-h+75,70,(1,.75,.35),.6) if lights else None)
    for i,(w,h) in enumerate(((560,120),(420,110),(280,100))): rr(-w/2+330,-420-sum((0,120,230)[i:i+1]),w,h+10,4,mix(col,WHT,.12+.08*i)); [rr(-w/2+330+22+j*56,-395-(0,120,230)[i],22,50,3,dk(col,.6),0) for j in range(int((w-30)/56))]
    rr(-1250,-270,2500,300,0,col,8); c.set_source_rgba(*dk(col,.86),1); c.set_line_width(4)
    for j in range(1,5): c.move_to(-1250,-270+j*58); c.line_to(1250,-270+j*58)
    c.stroke(); rr(-1250,-236,2500,34,0,B,5); [ell(-1220+i*62,-219,9,9,GOLD,0) for i in range(40)]; [rr(-1250+i*80,-304,48,40,3,col,6) for i in range(32)]
    for x in(-760,760,-250,250): rr(x-75,-370,150,400,4,mix(col,WHT,.1),8); [rr(x-84+i*48,-402,30,38,3,mix(col,WHT,.1),6) for i in range(4)]; rr(x-75,-300,150,30,0,B,5)
    if gate: rr(-170,-330,340,360,4,mix(col,WHT,.16),8); c.new_path(); c.arc(0,-165,110,pi,2*pi); c.line_to(110,30); c.line_to(-110,30); c.close_path(); fs(hx('2A1C22'),9); c.new_path(); c.arc(0,-165,138,pi,2*pi); fs(None,16,B)
def gourd(x,y,k=1,grow=1.,t=0,dry=0.):
  "planta que da sombra (crece con grow 0..1, se seca con dry 0..1); arco hacia la derecha"
  if grow<=.02: return
  g1=mix(hx('5C9A3E'),hx('A98A4A'),dry); g2=mix(hx('3F7A34'),hx('86683A'),dry)
  S=[(0,0),(-26,-120),(-10,-260),(50,-380),(170,-450),(310,-455)]; Lg=min(4.999,5*grow); n=int(Lg); u=Lg-n; P=S[:n+1]+[(S[n][0]+(S[n+1][0]-S[n][0])*u,S[n][1]+(S[n+1][1]-S[n][1])*u)]
  with T(x,y,k):
    line(P,34); line(P,20,g2)
    for i,(a,b,r,s) in enumerate(((-20,-130,58,-1),(-14,-210,70,1),(0,-300,86,-1),(60,-395,98,1),(150,-465,112,-1),(250,-470,112,1),(340,-440,104,1),(200,-410,90,1),(300,-400,86,-1))):
      q=back((Lg-(1,1.5,2.1,2.9,3.6,4.1,4.5,3.8,4.55)[i])*2.3)*(1-.28*dry); dy=dry*(40+12*(i%3)); R_=r*q
      if R_<=2: continue
      with T(a,b+dy,1,r=s*.15+.05*sin(t*1.6+i)+dry*s*.7): blob([(R_*(1 if j%2==0 else .68)*cos(j*pi/7-pi/2),R_*(.86 if j%2==0 else .6)*(1-.35*dry)*sin(j*pi/7-pi/2)) for j in range(14)],g1 if i%2 else mix(g1,g2,.5),6); [line([(0,0),(R_*.66*cos(j*pi/3.5-pi/2),R_*.56*(1-.35*dry)*sin(j*pi/3.5-pi/2))],4,g2) for j in range(7)]
def worm(x,y,k=1,t=0,f=1):
  with T(x,y,k*f,k):
    for i in range(6,-1,-1): ell(-i*34,-10-12*abs(sin(t*4+i*.7)),27,25,hx('D9B24A') if i%2 else hx('C4963A'),6)
    ell(10,-18-12*abs(sin(t*4)),30,29,hx('E6C564'),6); ell(18,-26-12*abs(sin(t*4)),6,8,K,0); line([(14,-4-12*abs(sin(t*4))),(30,-8-12*abs(sin(t*4)))],5)
def spear(x=0,h=330): line([(x,120),(x,120-h)],16); line([(x,120),(x,120-h)],7,BROWN); poly([(x-16,130-h),(x,66-h),(x+16,130-h)],hx('C9CED6'))
def wind(t,n=12,y0=150,y1=850,a=.6,v=900,col=(1,1,1)):
  R=random.Random(6)
  for i in range(n): x=W+300-(R.uniform(0,W+700)+t*v*R.uniform(.7,1.3))%(W+900); y=R.uniform(y0,y1); l=R.uniform(160,340); line([(x,y),(x+l*.5,y-12),(x+l,y+6)],6,(*col,a*R.uniform(.4,1)))
def mapa(t=0):
  "mapa de pergamino del Mediterraneo. Jope (1290,640), Ninive (1560,440), Tarsis (430,560)"
  c.set_source_rgb(*hx('6A4A30')); c.paint(); rr(110,60,1700,850,20,hx('EBD5A2'),10); c.save(); c.new_path(); c.rectangle(116,66,1688,838); c.clip()
  blob([(60,700),(60,520),(330,590),(520,600),(600,500),(700,400),(800,360),(900,420),(1000,500),(1090,420),(1160,470),(1290,480),(1320,560),(1300,690),(1180,740),(1000,720),(860,770),(740,690),(560,670),(380,650),(240,680)],hx('7DB9CF'),8)
  blob([(800,345),(850,380),(930,480),(975,525),(945,545),(900,490),(820,410)],hx('EBD5A2'),6); ell(890,580,40,20,hx('EBD5A2'),6); ell(725,500,18,34,hx('EBD5A2'),5); ell(1130,545,34,11,hx('EBD5A2'),5); ell(1240,540,32,13,hx('EBD5A2'),5)
  [line([(a,b),(a+26,b-10),(a+52,b)],5,(1,1,1,.7)) for a,b in((640,600),(1040,620),(1160,660),(820,640),(440,620))]; [poly([(a-34,b),(a,b-50),(a+34,b)],hx('C9A66B'),6) for a,b in((1420,330),(1480,350),(700,300),(560,420),(1120,350))]; line([(1500,300),(1540,420),(1600,560),(1700,680)],10,hx('7DB9CF')); c.restore()

# ---------- CAMPAMENTO, CUERNO, LAGAR, VELLON (Gedeon)
_CA={}
def capa(key,fn,dx=0,dy=0,a=1.):
  "dibuja fn() UNA vez en una capa guardada y la pega (para multitudes grandes). Dentro de fn solo funciones de lib, sin glow/beam"
  global c
  if key not in _CA:
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W+400,H+200); old=c; c=cairo.Context(s); c.translate(200,100)
    try: fn()
    finally: c=old
    _CA[key]=s
  c.set_source_surface(_CA[key],dx-200,dy-100); c.paint_with_alpha(a); c.new_path()
class Hoyo:
  "with Hoyo(x,y,a,b): recorta a quien esta dentro de un hoyo eliptico (se ve solo lo que asoma por encima del borde delantero)"
  def __init__(s,*a): s.a=a
  def __enter__(s): x,y,a,b=s.a; c.save(); c.new_path(); c.move_to(x+a,y); [c.line_to(x+a*cos(i*pi/24),y+b*sin(i*pi/24)) for i in range(25)]; c.line_to(x-a,-400); c.line_to(x+a,-400); c.close_path(); c.clip()
  def __exit__(s,*a): c.restore()
def lagar(x,y,a,b,col=hx('B9A48A')):
  "lagar: hoyo de piedra en el suelo. Dibujarlo antes de la persona y usar Hoyo(x,y,a,b)"
  ell(x,y,a+56,b+40,col,9); [ell(x+(a+28)*cos(i*pi/9),y+(b+20)*sin(i*pi/9),42,22,mix(col,WHT,.12 if i%2 else .28),5) for i in range(18)]; ell(x,y,a,b,hx('3A2A26'),8); ell(x,y+b*.22,a*.86,b*.66,hx('4E3A32'),0)
def horn(f=1,k=1,x=0,y=0,r=0):
  "cuerno de carnero; boquilla en (-65,14)*f"
  with T(x,y,k*f,k,r=r*f):
    blob([(-66,8),(-20,6),(28,-18),(58,-62),(84,-104),(118,-96),(96,-36),(54,16),(0,34),(-66,22)],hx('D9BE8C'),7); ell(102,-102,22,11,hx('5A4030'),6,.35); [line([(a,b),(a+14,b+22)],5,hx('A98A58')) for a,b in((-16,8),(14,-4),(44,-32))]; line([(-58,10),(-58,22)],9,hx('8A6A45'))
def sword(x,y,k=1,r=0):
  with T(x,y,k,r=r): poly([(-13,0),(-15,-210),(0,-250),(15,-210),(13,0)],hx('CDD3DB')); line([(0,-14),(0,-205)],4,hx('8E96A3')); rr(-46,-6,92,20,8,GOLD); rr(-11,14,22,62,8,BROWN); ell(0,84,16,16,GOLD)
def sheaf(x,y,k=1,r=0):
  "gavilla de trigo"
  with T(x,y,k,r=r):
    for i in range(9): q=(i-4)*.11; line([(0,0),(210*sin(q),-210*cos(q))],12); line([(0,0),(210*sin(q),-210*cos(q))],6,hx('DDAE45')); ell(222*sin(q),-222*cos(q),12,32,hx('F0C860'),5,q)
    poly([(-30,10),(-52,70),(52,70),(30,10)],hx('DDAE45')); rr(-34,-16,68,30,10,hx('A9652E'))
def wheat(y,n=60,h=150,seed=1,col=hx('E2B44C'),x0=-20,x1=W+20,t=0):
  R=random.Random(seed)
  for i in range(n):
    x=x0+(x1-x0)*i/n+R.uniform(-8,8); g=h*R.uniform(.8,1.15); q=.10*sin(t*1.6+x/160)+R.uniform(-.06,.06); X,Y=x+g*sin(q),y-g*cos(q); line([(x,y),(X,Y)],6,dk(col,.72)); ell(X,Y,9,25,col,4,q)
def fleece(x,y,k=1,wet=0.,t=0):
  "vellon de lana; wet 0..1"
  with T(x,y,k):
    W_=mix(hx('F7F1E2'),hx('BFD5E6'),wet*.8); Q=[(168*cos(i*pi/8),54*sin(i*pi/8),40+6*(i%3)) for i in range(16)]
    [ell(x,y,r,r*.8,K,14) for x,y,r in Q]; [ell(x,y,r,r*.8,W_,0) for x,y,r in Q]; ell(0,0,175,62,W_,0); [line([(a-18,b),(a-4,b-13),(a+12,b-2),(a+2,b+9)],5,mix(hx('D9CDB4'),hx('8FB0CB'),wet)) for a,b in((-110,-6),(-50,-30),(-40,22),(20,-6),(70,-34),(92,20),(135,-4))]
    if wet>0: [drop(a,b,.5*wet) for a,b in((-130,-30),(-78,4),(-8,-36),(44,26),(112,-10),(-20,46))]
def drop(x,y,k=1): 
  if k>0:
    with T(x,y,k): blob([(0,-34),(20,2),(14,22),(0,28),(-14,22),(-20,2)],hx('6FC3EC'),6); ell(-6,8,4,8,WHT,0)
def bowl(x,y,k=1,q=0.):
  "tazon de barro; q=lleno 0..1"
  with T(x,y,k): ell(0,-90,120,30,hx('7A4228'),8); (ell(0,-90+20*(1-q),(90+22*q),8+17*q,hx('6FC3EC'),4) if q>.03 else None); c.new_path(); c.save(); c.scale(120,30); c.restore(); path([(-120,-90),(-100,-30),(-46,4),(46,4),(100,-30),(120,-90)]); c.curve_to(110,-52,-110,-52,-120,-90); c.close_path(); fs(hx('C4734A'),8); line([(-96,-44),(0,-24),(96,-44)],7,hx('F0DDB0'))
def bread(x,y,r=90,rot=0):
  with T(x,y,1,r=rot): ell(0,0,r,r*.94,hx('B9783A'),9); ell(-r*.1,-r*.12,r*.78,r*.7,hx('D49A52'),0); [line([(-r*.5,q*r),(0,q*r-r*.1),(r*.5,q*r)],8,hx('8A5226')) for q in(-.3,.05,.4)]
def altar(x,y,k=1,fall=0.,pole=True,col=hx('A79C92')):
  "altar de piedras con poste de madera; fall 0..1 lo derriba"
  R=random.Random(5)
  with T(x,y,k):
    if pole:
      with T(190,0,1,r=1.35*ease(fall*1.2)): limb([(0,0),(0,-430)],34,hx('7A5230')); [line([(-16,-q),(16,-q-16)],6,hx('4E321C')) for q in(90,190,290,390)]
    for j in range(4):
      for i in range(4 if j<3 else 5):
        n=4 if j<3 else 5; w=76 if j<3 else 72; X=(i-(n-1)/2)*w; Y=-38-j*70; u=ease(fall*1.5-.12*(3-j)); dx=R.uniform(-170,170)*u*(.4+.3*j); dy=(-Y-R.uniform(20,60))*u
        with T(X+dx,Y+dy,1,r=R.uniform(-1.6,1.6)*u): rr(-w/2,-34,w,68,12,mix(col,WHT,R.uniform(0,.22)),7)
def ox(x,y,k=1,f=1,t=0,col=hx('9A6238')):
  with T(x,y,k*f,k):
    line([(-150,-170),(-185,-110),(-178,-60)],14); [limb([(q,-90),(q,-12)],26,dk(col,.85 if i%2 else 1)) for i,q in enumerate((-115,-80,70,105))]; blob([(-160,-180),(-60,-205),(80,-215),(145,-170),(130,-90),(0,-66),(-140,-84)],col)
    line([(140,-235),(128,-275),(160,-300)],22); line([(140,-235),(128,-275),(160,-300)],11,hx('F0E6D0')); blob([(118,-226),(180,-244),(224,-196),(246,-140),(212,-112),(168,-130),(122,-166)],col); ell(222,-136,30,24,hx('E0B890'),6); ell(184,-196,7,9,K,0); line([(200,-238),(214,-278),(190,-304)],22); line([(200,-238),(214,-278),(190,-304)],11,hx('F0E6D0'))
def donkey(x,y,k=1,f=1,t=0,col=hx('8C8588')):
  with T(x,y,k*f,k):
    line([(-120,-170),(-150,-110)],12); [limb([(q,-90),(q,-10)],20,dk(col,.85 if i%2 else 1)) for i,q in enumerate((-95,-65,60,90))]; blob([(-130,-175),(-20,-180),(100,-190),(120,-120),(40,-88),(-115,-92)],col); limb([(92,-160),(150,-250)],46,col)
    for q in(0,1): blob([(128+q*30,-290),(118+q*34,-380),(144+q*34,-370),(156+q*22,-290)],col,6)
    blob([(112,-282),(170,-306),(226,-250),(250,-206),(216,-190),(150,-226)],col); ell(226,-208,24,18,hx('E6DDD6'),5); ell(178,-262,7,9,K,0)
def tents(key,t=0,rows=6,y0=610,dy=46,night=True,seed=4,fires=12,a=1.,x0=-60,x1=W+60):
  "campamento enorme visto desde arriba (capa guardada) con hogueras que tiemblan"
  cols=[hx(q) for q in('5A3A78','7A2F3A','3A4A86','8A5A34','6A3A5A')]
  def dib():
    R=random.Random(seed)
    for j in range(rows):
      k=.13+.045*j; n=int(26-j*2.2)
      for i in range(n): x=x0+(x1-x0)*(i+.5*(j%2))/n+R.uniform(-12,12); tent(x,y0+j*dy+R.uniform(-7,7),k*R.uniform(.9,1.1),mix(R.choice(cols),hx('101638'),.35 if night else 0))
  capa(key,dib,a=a); R=random.Random(seed+1)
  if night: [glow(x,y,70+8*sin(t*9+i),(1,.6,.25),.75*a) or ell(x,y,5,8,hx('FFD36A'),0) for i,(x,y) in enumerate((R.uniform(x0,x1),y0+R.uniform(0,rows*dy)) for _ in range(fires))]
def shards(x,y,u,k=1,col=hx('B9683E'),seed=1):
  "cantaro que se rompe: u=segundos desde el golpe"
  R=random.Random(seed)
  if 0<u<1.6:
    for i in range(12): a=R.uniform(-pi,pi); v=R.uniform(160,460)*k; X=x+cos(a)*v*u; Y=min(y+260*k,y+sin(a)*v*u+700*k*u*u); poly([(X+R.uniform(18,38)*k*cos(a+j*2.1+u*4),Y+R.uniform(18,38)*k*sin(a+j*2.1+u*4)) for j in range(3)],mix(col,WHT,R.uniform(0,.25)),6)
