from lib import *
import lib
def cam(*a,fade=.18):
  def d(f): f.cam=a if a else None; f.fade=fade; return f
  return d
KEY=set('gedeón dios demasiados trescientos jueces escondido madianitas langostas valiente lagar fuerza miedo obedeció señal baal cuerno cántaro antorcha espada silencio sueño pan biblia quedarte suscríbete lana contigo casa'.split())
VD=hx('4E9A52'); CR=hx('EFE0B6'); NO=hx('1C2350'); HI=hx('7FA653')
def ged(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=VD,sash=hx('A9562E'),stripe=CR,hair=hx('3A241C'),beard='corta',head='cinta',hcol=hx('C4472F')); o.update(a); per(x,y,k,f,t,**o)
def pura(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('D8A23E'),sash=hx('5A3A28'),hair=hx('1F1412'),sk=SK2); o.update(a); per(x,y,k,f,t,**o)
def men(x,y,k=1,f=1,t=0,**a):
  "mensajero de Dios: manto claro con capucha y baston"
  o=dict(robe=hx('FBF3DA'),sash=GOLD,head='capucha',hcol=hx('F6EBCB'),hair=hx('6B4A32'),hr=False); o.update(a)
  if 'item' not in o: o['item']=lambda:(line([(0,-110),(0,230)],20),line([(0,-110),(0,230)],9,BROWN))
  per(x,y,k,f,t,**o)
def mad(x,y,k=1,f=1,t=0,i=0,**a):
  o=dict(robe=hx(('4A3A86','7A2F4A','2F5A7A')[i%3]),sash=GOLD,head='turbante',hcol=hx(('E0B84A','D9CDB4','B8527A')[i%3]),hair=hx('1F1412'),beard=('corta','larga',None)[i%3],sk=(SK2,SK,SK3)[i%3]); o.update(a); per(x,y,k,f,t,**o)
def isr(x,y,k=1,f=1,t=0,i=0,**a):
  o=dict(robe=hx(('A8553F','7A8F4E','B98A3E','5E8E8A','8A6A4A','A86F6F','4E7FB5')[i%7]),sash=hx(('E6D3A8','7A4E2D','F2B632')[i%3]),head=(None,'pano','pano',None,'pano')[i%5],hcol=hx(('E6D3A8','C96F5A','6F93B0','F0E6D0')[i%4]),hair=hx(('2A1A16','4A2E20','6B4A32')[i%3]),beard=('corta','larga',None,'corta')[i%4],sk=(SK,SK2,SK3)[i%3]); o.update(a); per(x,y,k,f,t,**o)
def tropa(key,y=600,rows=4,k=.42,dk_=.09,n=17,dy=62,f=1,eyes='open',mouth='flat',lanzas=True,x0=-40,x1=1960,dx=0,bob=0,pose='stand',a=1.,t=0):
  "multitud de hombres en una capa guardada por fila"
  for j in range(rows):
    def dib(j=j):
      K_=k+j*dk_; N=max(3,int(n-j*2.2)); R=random.Random(j+7)
      for i in range(N):
        x=x0+(x1-x0)*(i+.5*(j%2))/N+R.uniform(-9,9); Y=y+j*dy+R.uniform(-5,5)
        if lanzas and (i+j)%2==0:
          with T(x+52*K_,Y-120*K_,K_): spear(0,430)
        isr(x,Y,K_,f,.5+(i%4)*.7,i=i*3+j*5+R.randrange(9),eyes=eyes,mouth=mouth,pose=pose,look=(f*.5,-.1),L=(-50,110),R=(52,110))
    capa(f'{key}{j}',dib,dx,bob*sin(t*5+j*1.3),a)
def valle(m='dia',t=0,g=HI,cl=True):
  q={'dia':0,'alba':.2,'tarde':.3,'noche':.66,'tormenta':.4}[m]; sky(m,t,cl); hills(600,mix(hx('8FA36B'),NO,q),110,3,.8); hills(700,mix(hx('9DB565'),NO,q),60,7,1.1); ground(mix(g,NO,q),G-60)
def encina(x,y,k=1,noche=0.):
  with T(x,y,k):
    limb([(0,0),(-14,-120),(6,-260)],64,mix(hx('7A5A3A'),NO,noche)); limb([(0,-200),(-90,-300)],34,mix(hx('7A5A3A'),NO,noche)); limb([(4,-200),(100,-310)],34,mix(hx('7A5A3A'),NO,noche))
    for a,b,r in((-170,-330,120),(180,-340,125),(-60,-430,140),(90,-450,135),(0,-340,120)): ell(a,b,r,r*.76,mix(hx('5C8243'),NO,noche)); ell(a-r*.2,b-r*.24,r*.5,r*.26,mix(hx('7FA65A'),NO,noche),0)
def luz(x=960,a=.55,w=300,y1=G+80): beam(x,-60,w,y1,w*3.4,(1,.93,.65),a); glow(x,40,620,(1,.92,.65),a)
def antorcha(t,k=.75,light=True): return lambda: torch(0,-62*k-20,t,k,light)
def enhoyo(x,y,a,b,fn): lagar(x,y,a,b); 
def pozo(t,x=960,y=800,a=430,b=120,m='dia',**k):
  valle(m,t); lagar(x,y,a,b)
  with Hoyo(x,y,a,b): ged(x,y+330,1.5,k.pop('f',1),t,**k)
# ------------------------------------------------ ESCENAS
@cam(1.0,1.1,0,20,fade=.4)
def s1(t,d,P):
  u=t>P[1]; valle('alba',t); tropa('a',560,5,.44,.11,16,76,eyes='wide' if u else 'open'); dust(t,30,(1,.9,.7),.5)
  if u: dark(.30); luz(960,.75,360); label('¡DEMASIADOS!',960,230,190,(t-P[1]-1.0)*3,GOLD,-.03)
  else: label('32.000',960,230,230,(t-.3)*3)
def s2(t,d,P):
  if t<P[1]: valle('tarde',t); tropa('b',640,4,.5,.13,13,80,-1,eyes='half',mouth='sad',lanzas=False,x0=-140,x1=2060,dx=-t*34,bob=7,t=t,pose='walk'); label('SE VAN 22.000',960,220,170,(t-.3)*3)
  else: valle('tarde',t); dark(.35); tropa('c',690,2,.5,.12,13,80,0,eyes='wide',lanzas=False); luz(960,.7,320); ged(960,G+130,1.35,0,t,eyes='wide',mouth='o',look=(0,-1),L=(-130,30),R=(130,30),brow=-1); label('¿TODAVÍA?',960,190,150,(t-P[1]-1.6)*3,GOLD)
def s3(t,d,P):
  if t<P[1]:
    sky('noche',t); moon(1560,190); hills(790,hx('232B52'),40,6); [isr(190+i*195,G+20+(i%2)*40,.8,(i<4)-(i>4)*1,t+i,i=i,mouth='flat',eyes='open') for i in range(9) if i!=4]; ged(970,G+70,1.15,0,t); dark(.18); label('300',960,240,260,(t-.4)*3,GOLD)
  else: sky('noche',t); hills(600,hx('1A2148'),80,3); c.new_path(); c.rectangle(-60,590,W+120,700); fs(hx('222B4C'),0); tents('camp',t,7,620,46,fires=26); dust(t,30,(1,.7,.4),.5,y0=500)
@cam(1.0,1.16)
def s4(t,d,P):
  grad([(0,hx('0A0F2E')),(1,hx('2A1A2E'))]); [torch(x,y,t+x,1.3) for x,y in((230,690),(1690,690))]; q=.85+.15*out(t*2); text('¿POR QUÉ',960,330,170,WHT,16,0,q); text('SOLO 300?',960,540,250,GOLD,20,0,q)
@cam(1.08,1.0,fade=.4)
def s5(t,d,P):
  sky('noche',t); moon(960,300,120); hills(760,hx('2A3260'),50,4); hills(850,hx('1A2044'),40,8); dark(.12); q=out(t*1.2)
  for i in range(5): 
    for s in(-1,1): isr(960+s*(430+i*120),G+60-(i%2)*30,.78,-s,t+i,i=i*2+(s>0),R=(60,0) if s<0 else (62,120),L=(-60,0) if s>0 else (-62,120),item=antorcha(t+i,.6) if s<0 else None); torch(960+s*(430+i*120)-46,G-230-(i%2)*30,t+i,.45) if s>0 else None
  text('GEDEÓN',960,300-(1-q)*60,250,GOLD,20,0,q); text('Y LOS TRESCIENTOS',960,490,112,WHT,14,0,out((t-.5)*1.4))
  if t>P[1]:
    with T(960,650,back((t-P[1])*3)): rr(-270,-52,540,104,20,hx('F3E3B8')); text('JUECES 6 Y 7',0,0,70,hx('6B2A20'),0)
def s6(t,d,P):
  if t<P[1]: sky('oro',t,False); halo(960,420,420,t); rr(700,G-60,520,330,12,STONE,9); per(960,G-50,1.35,0,t*0+1,robe=hx('B9A06A'),sash=GOLD,cape=RED,head='casco',hair=hx('3A241C'),beard='corta',sk=hx('C9A06A'),R=(90,-120),ar=-1.57,hr=False,L=(-70,90),item=lambda:sword(0,-40,.8)); cross(960,520,2.3*back((t-.9)*3))
  else: valle('dia',t); lagar(960,800,430,120); 
  if t>=P[1]:
    u=t-P[1]
    with Hoyo(960,800,430,120): ged(960,1210-170*ease(u*.9),1.5,0,t,eyes='wide',look=(sin(u*2.6),0),brow=-1,L=(-70,40),R=(70,40))
    sheaf(1530,870,.9,.3)
def s7(t,d,P):
  if t<P[1]:
    valle('tormenta',t); [tower(x,780,150,h,hx('B98A5A'),False,1) for x,h in((300,150),(480,190),(1480,170),(1660,130))]; [isr(600+i*240,G+60,1.0,0,t+i,i=i+2,mouth='sad',eyes='half',brow=-1.2,tilt=.08) for i in range(4)]; label('7 AÑOS',960,220,210,(t-.4)*3,GOLD)
  else:
    u=t-P[1]; sky('fuego',t,False); hills(740,hx('4A1E22'),40,4); [(camel(250+i*470+u*16,830+(i%2)*26,1.05,1,t+i),mad(240+i*470+u*16,650+(i%2)*26,.72,1,t,i,pose='sit',R=(80,10),L=(40,60),brow=1.4)) for i in range(4)]; dust(t,50,(1,.6,.3),.6,v=40); label('MADIANITAS',960,180,180,u*3,WHT)
def s8(t,d,P):
  if t<P[1]:
    valle('dia',t); q=t/P[1]; [(camel(1900-q*560+i*210,720+i*14,.5,-1,t+i),mad(1900-q*560+i*210,628+i*14,.36,-1,t,i,pose='sit')) for i in range(4)]; [tent(1280+i*170-q*60,716,.28,hx(('5A3A78','7A2F3A','3A4A86')[i%3])) for i in range(4)]; [ox(1100-q*160+i*130,740,.4,-1,t) for i in range(2)]
    for j in range(3): line([(60,850+j*36),(1240,850+j*36)],14,hx('6E5230')); [line([(x,848+j*36),(x-8,826+j*36),(x+8,812+j*36)],7,hx('3F7A34')) for x in range(90+j*20,1240,84)]
    isr(480,G+50,1.15,-1,t,1,pose='walk',L=(-110,70+20*sin(t*5)),R=(40,80),item=lambda:sack(0,60,.5)); isr(840,G+40,1.05,1,t,4,eyes='wide',mouth='o',L=(-50,70),R=(70,60),brow=-1)
  else:
    sky('fuego',t,False); hills(760,hx('6E3A22'),50,4); R=random.Random(9); u=t-P[1]
    wheat(G+120,70,150,2,t=t*3)
    for i in range(230):
      x=(R.uniform(0,2300)+u*R.uniform(120,300))%2300-180; y=R.uniform(60,760)+22*sin(t*5+i); k=R.uniform(.5,1.25); w=10*sin(t*40+i); ell(x,y,20*k,7*k,hx('4A3A1E'),0); ell(x-4*k,y-7*k-w*.4*k,13*k,5*k,(.95,.85,.6,.6),0,-.5); line([(x-8*k,y),(x-18*k,y+12*k),(x-26*k,y+2*k)],3*k,hx('2A1E10'))
def s9(t,d,P):
  if t<P[1]: sky('tarde',t); hills(700,hx('8A6A3A'),60,4); ground(hx('A98A4A'),G-60); R=random.Random(4); [line([(x,G+R.uniform(-20,110)),(x+R.uniform(30,90),G+R.uniform(-40,90))],7,hx('D9B04A')) for x in range(40,1900,70)]; [mad(260+i*520+t*90,G+50,1.15,1,t+i*.3,i,pose='run',mouth='grin',L=(-60,40),R=(100,40),item=lambda:sheaf(10,40,.85,.55)) for i in range(3)]; dust(t,60,(1,.85,.5),.7,v=50)
  else:
    sky('tarde',t); hills(700,hx('8A6A3A'),60,4); ground(hx('9A7A48'),G-60); u=t-P[1]; n=(.9,1.75,2.6)
    for i,(f,x) in enumerate(((lambda a:sheep(380,G+40,1.35,1,t),380),(lambda a:ox(930,G+40,1.25,1,t),930),(lambda a:donkey(1530,G+40,1.15,1,t),1530))):
      if u<n[i]+.55: f(0)
      if u>n[i]: cross(x+20,G-90,1.5*back((u-n[i])*4))
def s10(t,d,P):
  if t<P[1]: cave(t,False); ell(1500,420,330,300,hx('E8A95A'),12,0,hx('1A1620')); glow(1500,420,700,(1,.7,.35),.5); [isr(260+i*230,G+40+(i%2)*40,1.0,1,t+i,i=i+1,pose='sit',eyes='open',mouth='sad',brow=-1.2,L=(20,60),R=(60,70)) for i in range(5)]; dark(.12)
  else: cave(t,True,(1,.88,.6),.55); [isr(420+i*270,G+70+(i%2)*30,1.05,0,t+i,i=i+3,pose='kneel' if i%2 else 'stand',eyes='closed',mouth='talk',L=(-80,-110),R=(80,-110),al=-1.9,ar=-1.2) for i in range(5)]; dust(t,50,(1,.95,.7),.7)
def s11(t,d,P):
  if t<P[1]: sky('dia',t); hills(700,HI,60,4); ground(hx('D9B872'),G-60); a=sin(t*5); ged(760,G+90,1.5,1,t,look=(.7,.8),L=(64,92+34*a),R=(118,84+40*a),hl=False,hr=False,item=lambda:(line([(-70,8),(210,40+50*a)],20),line([(-70,8),(210,40+50*a)],9,BROWN))); [sheaf(1130+i*120,G+40,.85,(i-1)*.5+1.2) for i in range(3)]; dust(t,50,hx('F0C860'),.9,x0=950,x1=1500,y0=560,y1=900,v=40)
  elif t<P[2]: sky('dia',t); sun(1560,190,80,.5); hills(700,HI,60,4); ell(960,G+30,720,150,hx('E3C98A'),9); ell(960,G+20,600,112,hx('F0D89A'),0); [sheaf(560+i*90,G+10,.6,(i-2)*.3) for i in range(5)]; isr(1120,G+60,1.1,-1,t,3,L=(-120,-60),R=(40,-40),al=-1.9); dust(t,80,hx('F0C860'),1,x0=500,x1=1150,y0=300,y1=800,v=60); wind(t,6,260,620,.5,500); cross(960,470,2.2*back((t-P[2]+.9)*3))
  else: a=sin(t*5); u=t-P[2]; pozo(t,eyes='wide',look=(sin(u*1.3),-.3),brow=-1,L=(40,80+24*a),R=(100,72+28*a),hl=False,hr=False,item=lambda:(line([(-64,8),(170,20+30*a)],18),line([(-64,8),(170,20+30*a)],8,BROWN))); dust(t,24,hx('F0C860'),.9,x0=900,x1=1300,y0=640,y1=840,v=30); label('UN LAGAR',960,170,130,(u-.5)*3)
def s12(t,d,P):
  if t<P[1]: valle('dia',t); encina(1230,G-10,1.35); glow(1230,640,420,(1,.95,.7),.7*ease(t)); blob([(1130,G+60),(1140,G-40),(1230,G-66),(1330,G-36),(1345,G+60)],STONE,8); men(1230,G+40,1.15,-1,t,pose='sit',mouth='smile',L=(-60,70),R=(50,40)); lagar(430,830,300,80); 
  if t<P[1]:
    with Hoyo(430,830,300,80): ged(430,1120,1.15,1,t,eyes='wide',mouth='o')
  else: valle('dia',t); encina(300,G-10,1.6); halo(1000,470,400,t); men(1000,G+220,2.0,-1,t,mouth='talk',L=(-120,20),R=(110,40))
@cam(1.0,1.18,0,10)
def s13(t,d,P):
  if t<P[1]: grad([(0,hx('E8A93A')),(1,hx('FCE3A0'))]); halo(960,470,520,t); men(960,G+260,2.1,0,t,mouth='talk',look=(0,0),L=(-130,-10),R=(150,40))
  else: grad([(0,hx('1B2C5A')),(1,hx('3F6FA8'))]); halo(960,560,420,t); ged(960,G+330,2.1,0,t,eyes='wide',mouth='o',look=(0,0),brow=-1.2,L=(-70,90),R=(70,90)); text('VALIENTE',960,160,200,GOLD,18,0,back((t-P[1])*3))
def s14(t,d,P):
  if t<P[1]: pozo(t,f=0,eyes='wide',mouth='o',look=(0,0),brow=-1.3,L=(-20,40),R=(20,40),al=-.3,ar=3.4); bubble(1420,300,420,210,back(t*3),['¿YO?'],130,(-230,80))
  else: pozo(t,f=1,eyes='open',look=(-.9,0),brow=-1.2,mouth='sad',L=(-40,70),R=(96,64),item=lambda:sheaf(6,50,.75,.5)); dark(.12)
def s15(t,d,P):
  valle('tarde' if t>P[1] else 'dia',t); encina(1560,G-10,1.3); glow(1420,560,420,(1,.95,.7),.5); men(1420,G+70,1.3,-1,t,L=(-60,110),R=(90,40))
  if t<P[1]: ged(640,G+90,1.5,1,t,brow=2,mouth='sad' if t<1.2 else 'talk',L=(-40,70),R=(40,70),al=.2,ar=3)
  else: ged(640,G+90,1.5,1,t,brow=1.6,mouth='talk',L=(-150,10),R=(150,0),al=3.1,ar=0); bubble(840,210,620,200,back((t-P[1]-1.2)*3),['¿POR QUÉ?'],125,(-90,110),RED)
def s16(t,d,P):
  if t<P[1]: valle('tarde',t); encina(330,G-10,1.4); halo(960,470,360,t); men(960,G+150,1.75,0,t,mouth='smile',look=(0,0),L=(-110,60),R=(110,40))
  elif t<P[2]: valle('tarde',t); u=t-P[1]; glow(960,680,560*ease(u),(1,.85,.45),.7); ged(960,G+190,1.9,0,t,eyes='open',look=(0,.9),L=(-70,70),R=(70,70),al=-1.9,ar=-1.2); glow(960,600,200,(1,.9,.5),.5)
  else: u=t-P[2]; valle('alba',t); sun(1420,540,110,.9); poly([(700,1100),(1220,1100),(1000,790),(930,790)],hx('E6CF9A')); ged(960,G+60-u*12,1.15-.04*u,0,t,pose='walk',mouth='flat'); label('YO TE ENVÍO',960,190,160,u*3,GOLD)
def s17(t,d,P):
  if t<P[1]: valle('dia',t); encina(1560,G-10,1.3); men(1420,G+70,1.3,-1,t,mouth='flat'); ged(760,G+90,1.5,1,t,eyes='wide',mouth='talk',brow=-1.4,L=(-130,0),R=(140,0),al=-1.9,ar=-1.2,tilt=.06*sin(t*6))
  elif t<P[2]: valle('tarde',t); rr(700,430,620,460,10,hx('C9A06A'),9); bricks_=[line([(720,500+i*80),(1300,500+i*80)],4,hx('A98250')) for i in range(5)]; rr(930,620,170,270,20,hx('3A2A26'),8); [line([(1120+a,440),(1150+a,540),(1110+a,620)],8) for a in(0,90)]; rr(660,395,700,50,8,hx('8A6238'),8); [isr(500+i*180+(620 if i>0 else 0),G+70,1.0,0,t+i,i=i+4,mouth='sad',brow=-1) for i in range(3)]; label('LA MÁS POBRE',960,200,140,(t-P[1]-.5)*3)
  else: valle('dia',t); [isr(260+i*290,G+70,1.55-.16*i,1 if i<2 else 0,t+i,i=i+1,beard='larga' if i<2 else 'corta') for i in range(4)]; ged(1560,G+70,.72,-1,t,mouth='sad',eyes='wide',brow=-1.4); label('EL MÁS PEQUEÑO',960,180,130,(t-P[2]-.7)*3)
@cam(1.0,1.14)
def s18(t,d,P):
  if t<P[1]: valle('tarde',t); dark(.25); ged(960,G+110,1.55,0,t,look=(0,-1),eyes='wide',L=(-50,90),R=(50,90))
  else: grad([(0,hx('B06A1F')),(.5,hx('E8A93A')),(1,hx('FCE3A0'))]); halo(960,420,560,t); luz(960,.6,420); ged(960,G+150,1.7,0,t,mouth='smile',eyes='closed',L=(-70,110),R=(70,110)); label('YO ESTARÉ CONTIGO',960,150,140,(t-P[1])*3)
def roca(x=1000,y=900): blob([(x-330,y),(x-300,y-130),(x-190,y-190),(x+150,y-200),(x+290,y-140),(x+340,y)],STONE,9); blob([(x-280,y-130),(x-180,y-178),(x+140,y-188),(x+270,y-138),(x,y-120)],mix(STONE,WHT,.3),0)
def comida(x=990,y=742): ell(x,y,170,26,hx('B9835A'),7); blob([(x-110,y-10),(x-100,y-60),(x-40,y-70),(x+6,y-12)],hx('A85A38'),7); [ell(x+52+i*8,y-18-i*20,62,16,hx('E6C78A'),6) for i in range(3)]
def s19(t,d,P):
  if t<P[1]: valle('dia',t); encina(1560,G-10,1.3); men(1420,G+70,1.3,-1,t); ged(740,G+90,1.5,1,t,mouth='talk',R=(110,-90),ar=-1.5,L=(-50,110)); label('UNA SEÑAL',760,170,130,(t-.5)*3)
  elif t<P[2]: valle('dia',t); roca(); comida(); ged(520,G+90,1.4,1,t,R=(170,70),L=(90,80),look=(1,.5),mouth='smile')
  else:
    u=t-P[2]; valle('tarde',t); dark(.15); roca(); comida(); F=u>2.2; men(1500,G+90,1.4,-1,t,L=(-150,60),hl=False,R=(50,110),item=lambda:None); line([(1420,470),(1290,590),(1150,716)],20); line([(1420,470),(1290,590),(1150,716)],9,BROWN)
    if F: fire(990,760,1.5*out((u-2.2)*2.5),t); glow(990,600,800,(1,.7,.3),.6*out((u-2.2)*3))
    ged(430,G+90,1.35,1,t,eyes='wide',mouth='o' if F else 'flat',L=(-110,-20) if F else (-50,110),R=(110,-30) if F else (50,110),brow=-1,al=-1.9,ar=-1)
def s20(t,d,P):
  if t<P[1]: room(t,'noche',1430); dark(.2); luz(760,.5,260); ged(760,G+80,1.45,0,t,look=(0,-1),eyes='wide',mouth='flat')
  else: sky('noche',t); moon(300,200); hills(740,hx('2A3260'),60,4); ground(hx('323A5E'),G-50); altar(1040,G+40,1.15); isr(1580,G+50,1.2,-1,t,4,robe=hx('7A3A2E'),beard='larga',bcol=hx('B9B0A8'),hair=hx('B9B0A8'),old=True,look=(-.6,0)); glow(1040,500,460,(.7,.4,.9),.25); label('ALTAR DE BAAL',960,170,140,(t-P[1]-.6)*3); ged(340,G+80,1.2,1,t,eyes='wide',mouth='sad',brow=-1)
def s21(t,d,P):
  sky('noche',t); moon(1600,200); hills(740,hx('2A3260'),60,4); ground(hx('323A5E'),G-50)
  if t<P[1]: q=clamp((t-.5)/1.4); altar(1120,G+50,1.15,q); ged(560,G+80,1.35,-1,t,eyes='closed' if 0 else 'open',L=(60,40),R=(130,20),brow=.8,hl=False,hr=False,mouth='grin' if 0 else 'flat',look=(.9,0)); line([(700,620),(900,600+60*q),(1060,620+190*q)],9,hx('C9A66B')); dust(t,50,(.8,.75,.7),.8*q,x0=800,x1=1500,y0=600,y1=950,v=50)
  else: [isr(1500-i*215+t*16,G+10+(i%2)*20,.86,1,t+i*.4,i=i,pose='walk',eyes='wide',L=(30,60),R=(60,60)) for i in range(6)]; ged(1180+(t-P[1])*20 if 0 else 420,G+110,1.4,1,t,eyes='wide',look=(-1,0),mouth='o',brow=-1.4,L=(20,10),R=(50,-20),pose='walk',ar=-1.5,al=-1); dark(.12); label('DE NOCHE',960,190,150,(t-P[1])*3)
def s22(t,d,P):
  if t<P[1]: sky('oro',t,False); rr(420,220,1080,600,20,hx('5A2A22'),10); blob([(450,250),(700,222),(950,272),(950,792),(700,752),(450,780)],hx('F7EBC8')); blob([(970,272),(1220,222),(1470,250),(1470,780),(1220,752),(970,792)],hx('F7EBC8')); [line([(510+b,330+i*64),(890+b,338+i*64)],8,hx('B9A27A')) for i in range(7) for b in(0,520)]; glow(1220,500,300,(1,.85,.4),.4)
  elif t<P[2]: grad([(0,hx('0A0F2E')),(1,hx('1D2A5E'))]); ged(960,G+340,2.15,0,t,eyes='wide',mouth='sad',brow=-1.5,look=(sin(t*3),0),L=(-60,50),R=(60,50)); [drop(960+a,420+((t*60+b)%90),.4) for a,b in((-170,0),(172,40))]; label('TUVO MIEDO',960,160,160,(t-P[1])*3)
  else: u=t-P[2]; sky('alba',t); hills(740,hx('6A5A7A'),60,4); ground(hx('8A7A6A'),G-50); altar(1400,G+30,1.0,1); ged(520+u*100,G+90,1.5,1,t,pose='walk',mouth='flat',brow=.6,R=(100,10),L=(-50,110),item=antorcha(t)); label('Y OBEDECIÓ',960,170,160,(u-.5)*3,GOLD)
def s23(t,d,P):
  if t<P[1]:
    valle('tarde',t); blob([(-80,790),(500,760),(1100,800),(2000,770),(2000,960),(1200,1000),(500,950),(-80,980)],hx('3F93B5'),8); [line([(x,840+20*(i%3)),(x+50,832+20*(i%3)),(x+100,840+20*(i%3))],6,(1,1,1,.6)) for i,x in enumerate(range(40,1900,210))]
    for i in range(6): x=1900-((i*360+t*80)%2300); camel(x,830+(i%3)*40,.72+.06*(i%3),-1,t+i); mad(x,706+(i%3)*36,.5,-1,t,i,pose='sit',brow=1)
    label('RÍO JORDÁN',960,200,130,(t-1)*3)
  else: u=t-P[1]; valle('alba',t); [isr(1900-min(u*170,260+i*0)-i*190+500,G+40+(i%2)*40,.9,-1,t+i*.3,i=i,pose='run' if u<2 else 'walk',mouth='yell' if i%2 else 'flat') for i in range(6)]; blob([(120,980),(200,800),(560,760),(880,810),(960,980)],HI,8); ged(520,G-60,1.5,1,t,R=(100,-34),L=(70,10),hl=False,hr=False,eyes='closed',item=lambda:horn(1,1.15)); [line([(760+i*50+20*sin(t*9),330-i*30),(790+i*58+20*sin(t*9),400-i*8),(770+i*50+20*sin(t*9),480+i*22)],9,(1,1,1,.85-.2*i)) for i in range(3)]
def campo(t,m,verde=True): sky(m,t); hills(720,mix(HI,NO,.6 if m=='noche' else .15),60,4); ground(mix(hx('C9A86A'),NO,.55 if m=='noche' else 0),G-120)
def s24(t,d,P):
  if t<P[1]: valle('noche',t); moon(300,190); ged(960,G+110,1.6,0,t,eyes='half',mouth='sad',look=(.5,-.7),brow=-1,R=(74,-110),ar=-1.9,L=(-60,110)); label('¿Y SI NO?',1440,330,130,(t-.5)*3)
  elif t<P[2]: campo(t,'noche'); moon(1560,190); fleece(1050,G,1.5,0,t); ged(440,G+60,1.3,1,t,pose='kneel',look=(1,.5),L=(60,40),R=(130,60)); 
  else:
    u=t-P[2]; c.set_source_rgb(*hx('24305E')); c.paint(); ground(hx('C9A86A'),560,marks=False); [line([(x,700+(x*7)%300),(x+40,720+(x*7)%300),(x+30,760+(x*7)%300)],6,hx('8A6A3A')) for x in range(60,1900,120)]; fleece(960,600,2.0,ease(u),t); [drop(620+i*110,330+((t*190+i*77)%170),.8) for i in range(7)]; label('MOJADA',960,160,140,(u-.3)*3,hx('8FD3F2')); label('SECA',1580,800,130,(u-1.6)*3,hx('F2B36A'))
def s25(t,d,P):
  if t<P[1]: campo(t,'alba'); sun(1500,560,90); fleece(960,G-100,2.0,1,t); q=ease(t); glow(960,G-110,500*q,(1,.95,.8),.5)
  else: u=t-P[1]; q=clamp((u-.5)/2.2); campo(t,'alba'); sun(300,520,80); ged(960,G+120,1.7,0,t,look=(0,.9),mouth='smile',L=(-74,80),R=(74,80),hl=False,hr=False); 
  if t>=P[1]:
   with T(0,112): [line([(790+a*0,560+a),(960,545+a+14*sin(a)),(1130,560+a)],40-abs(a)*.4,mix(hx('F7F1E2'),hx('BFD5E6'),.7)) for a in(-26,-6,14,34)]; blob([(800,520),(880,500+6*sin(t*9)),(960,516),(1040,500-6*sin(t*9)),(1120,520),(1130,590),(1040,606),(960,590),(880,606),(790,590)],mix(hx('F7F1E2'),hx('BFD5E6'),.7),8); [drop(960+a,614+((t*260+b)%100),.55) for a,b in((-26,0),(10,60),(34,100))] if u<3.2 else None
   bowl(960,G+84,1.15,q)
def s26(t,d,P):
  if t<P[1]: valle('dia',t); ged(960,G+110,1.6,0,t,mouth='talk',look=(0,-.8),brow=-1.2,R=(96,-90),ar=-1.5,L=(-60,100),tilt=.08); label('OTRA MÁS',1440,300,130,(t-.5)*3)
  elif t<P[2]: u=t-P[1]; c.set_source_rgb(*hx('D98A7A')); c.paint(); ground(hx('6F9A52'),560,marks=False); [drop(60+i*128,700+(i*97)%270,.75) for i in range(15) if not 560<60+i*128<1360 or (i*97)%270>140]; fleece(960,600,2.0,0,t); label('SECA',960,160,140,(u-.1)*3,hx('F2B36A')); label('MOJADA',1560,800,120,(u-1.)*3,hx('8FD3F2'))
  else: campo(t,'alba'); luz(960,.6,320); fleece(1400,G+20,1.0,0,t); ged(880,G+80,1.5,1,t,pose='kneel',eyes='closed',mouth='smile',L=(75,20),R=(92,16),al=-1.1,ar=-1.1); dust(t,40,(1,.95,.7),.7)
def s27(t,d,P):
  if t<P[1]: valle('dia',t); tropa('d',580,5,.44,.11,16,76,1,mouth='smile'); label('32.000',960,220,220,(t-.5)*3)
  elif t<P[2]: valle('dia',t); tropa('d2',700,2,.5,.12,14,80,0,mouth='smile'); ged(960,G+110,1.4,0,t,mouth='smile',L=(-120,40),R=(120,40),al=3,ar=0); dark(.05)
  else:
    u=t-P[2]; grad([(0,hx('20264E')),(1,hx('5A2A3A'))]); h=560*out((u-.9)*.9); rr(330,830-133,400,133,10,VD,9); text('32.000',530,620,110,WHT,12); text('ISRAEL',530,765,80,WHT,10)
    if h>20: rr(1130,830-h,440,h,10,hx('7A2F4A'),9)
    label('+130.000',1350,175,130,(u-1.9)*3,GOLD); text('ENEMIGOS',1350,765,78,WHT,10) if h>200 else None; line([(200,834),(1720,834)],14)
def s28(t,d,P):
  if t<P[1]: valle('tarde',t); dark(.3); luz(960,.65,320); ged(960,G+120,1.6,0,t,eyes='wide',look=(0,-1),mouth='o')
  elif t<P[2]: valle('tarde',t); tropa('e',590,5,.44,.11,16,76,1,eyes='wide'); dark(.2); luz(960,.6,400); label('DEMASIADA GENTE',960,220,160,(t-P[1])*3,GOLD)
  else: valle('dia',t); [isr(330+i*420,G+90,1.35,0,t+i,i=i+1,mouth='grin',eyes='happy',L=(-120,-60),R=(120,-60),al=-1.2,ar=-1.9,hl=False,hr=False) for i in range(4)]; bubble(960,220,900,190,back((t-P[2]-.9)*3),['¡FUIMOS NOSOTROS!'],100,(-80,90))
def s29(t,d,P):
  if t<P[1]: valle('tarde',t); blob([(520,1000),(600,830),(960,780),(1320,830),(1400,1000)],STONE,9); ged(960,G-40,1.5,0,t,mouth='yell' if (t*2)%1<.6 else 'talk',L=(-130,-70),R=(130,-70),al=-2.2,ar=-.9); capa('f',lambda:[isr(60+i*205,G+230,1.0,0,1,i=i,eyes='closed') for i in range(10)])
  else: u=t-P[1]; valle('tarde',t); sun(1420,560,80,.6); poly([(300,1100),(900,1100),(1390,770),(1330,770)],hx('E6CF9A')); rr(1270,640,190,130,8,hx('C9925A'),7); poly([(1250,645),(1365,560),(1480,645)],hx('8A4A30'),7); rr(1340,690,46,80,6,hx('FFD36A'),6); glow(1363,720,160,(1,.8,.4),.6); isr(700,G+80,1.35,1,t,0,look=(1,-.2),mouth='sad',brow=-1); label('A SU CASA',620,210,130,(u-.2)*3)
def s30(t,d,P):
  valle('tarde',t); sun(300,560,90,.7); tropa('g',620,4,.5,.13,13,82,-1,eyes='half',mouth='sad',lanzas=False,x0=-100,x1=2200,dx=-t*60,bob=8,t=t,pose='walk')
  if t<P[1]: label('−22.000',960,220,220,(t-.3)*3,hx('F2836A'))
  else: ged(1440,G+110,1.5,-1,t,eyes='wide',mouth='o',brow=-1.3); label('¡MÁS DE LA MITAD!',960,200,140,(t-P[1])*3)
def agua(y=800,t=0,m='dia'): c.new_path(); c.rectangle(-60,y,W+120,H); fs(hx('3F9CC0'),8); [line([(x+30*sin(t+x),y+40+(i%3)*50),(x+60+30*sin(t+x),y+32+(i%3)*50),(x+120+30*sin(t+x),y+40+(i%3)*50)],6,(1,1,1,.55)) for i,x in enumerate(range(-40,1900,170))]
def s31(t,d,P):
  if t<P[1]: valle('dia',t); tropa('h',700,3,.55,.13,10,84,0); label('10.000',960,220,220,(t-.3)*3)
  else: u=t-P[1]; valle('dia',t); blob([(1100,1000),(1160,640),(1420,520),(1760,560),(2000,500),(2000,1000)],STONE,9); ell(1440,800,120,100,hx('2A2430'),8); luz(520,.45,280); agua(850,t); blob([(1340,790),(1440,770),(1540,790),(1580,880),(1300,880)],hx('6FC3EC'),6); ged(520,G+10,1.35,0,t,look=(0,-1),eyes='wide',mouth='sad',brow=-1); label('TODAVÍA SON MUCHOS',960,180,130,(u-.9)*3,GOLD)
def s32(t,d,P):
  if t<P[1]: valle('dia',t); [isr(190+i*385,G+30,1.2,1,t+i*.5,i=i,pose='kneel',rot=.42,look=(.4,1),eyes='half',mouth='o',L=(70,110),R=(104,110),al=1.4,ar=1.4) for i in range(5)]; agua(850,t)
  else: u=t-P[1]; valle('dia',t); isr(960,G+190,1.95,0,t,5,eyes='open',look=(.8*sin(u*1.6),-.1),mouth='o',beard=None,L=(-32,-2),R=(32,-2),al=-1.2,ar=-1.95); ell(960,520,50,15,hx('8FD8F5'),5); [drop(960+a,560+((t*200+b)%220),.5) for a,b in((-34,0),(30,110))]; agua(930,t)
@cam(1.0,1.12)
def s33(t,d,P):
  if t<P[1]: valle('dia',t); dark(.35); text('¿CUÁNTOS?',960,480,230,WHT,18,0,back(t*4))
  else: valle('dia',t); [isr(170+i*198,G+50+(i%2)*40,.95,0,t+i,i=i+1,mouth='flat') for i in range(9)]; text('300',960,250,330,GOLD,22,0,back((t-P[1])*3))
def s34(t,d,P):
  valle('tarde',t)
  if t<P[1]: luz(960,.6,500); [isr(150+i*200,G+20+(i%2)*40,.92,0,t+i,i=i+1,look=(0,-.8),eyes='wide') for i in range(9) if i!=4]; ged(960,G+110,1.35,0,t,eyes='wide',look=(0,-1)); label('CON ESTOS 300',960,180,140,(t-.5)*3,GOLD)
  else: u=t-P[1]; tropa('i',640,3,.5,.13,13,86,1,eyes='half',lanzas=False,x0=-500,x1=1900,dx=u*70,bob=8,t=t,pose='walk'); ged(420,G+110,1.45,1,t,mouth='sad',eyes='wide',brow=-1.3); label('9.700 A CASA',960,200,150,(u-.4)*3)
def s35(t,d,P):
  if t<P[1]: valle('dia',t); [isr(330+i*420,G+70,1.25,0,t+i,i=i+1,look=(0,0)) for i in range(4)]; [text('?',330+i*420,210,190,GOLD,16,.1*sin(t*3+i),back((t-i*.15)*3)) for i in range(4)]
  elif t<P[2]: u=t-P[1]; valle('dia',t); glow(960,430,460,(1,.95,.7),.4); isr(960,G+170,1.9,0,t,1,eyes='wide',look=(sin(u*2.4),0),brow=.5,L=(-32,10),R=(32,10),al=-1.2,ar=-1.95); [line([(960+s*(190+i*50),300),(960+s*(230+i*50),350),(960+s*(190+i*50),400)],11,(1,1,1,.9-.25*i)) for s in(1,-1) for i in range(3) if (s>0)==(sin(u*2.4)>0)]; label('¿MÁS ATENTOS?',960,150,130,(u-.9)*3)
  else: u=t-P[2]; sky('oro',t,False); rr(420,220,1080,600,20,hx('5A2A22'),10); blob([(450,250),(700,222),(950,272),(950,792),(700,752),(450,780)],hx('F7EBC8')); blob([(970,272),(1220,222),(1470,250),(1470,780),(1220,752),(970,792)],hx('F7EBC8')); [line([(510,330+i*64),(890,338+i*64)],8,hx('B9A27A')) for i in range(7)]; text('?',1220,510,360,hx('B8322C'),0,0,back(u*3))
def s36(t,d,P):
  sky('noche',t)
  if t<P[1]: moon(960,320,110); hills(740,hx('232B52'),70,4); hills(850,hx('161C3E'),40,8)
  elif t<P[2]: moon(1560,200); hills(700,hx('232B52'),50,4); ground(hx('1E2546'),G-100); [isr(150+i*205,G+10+(i%2)*50,.82,(i%2)*2-1,t+i,i=i,pose='sit' if i%3 else 'stand') for i in range(9)]; fire(960,G+80,.8,t); label('300',960,230,200,(t-P[1]-.3)*3,GOLD); dark(.08)
  else: hills(560,hx('1A2148'),80,3); c.new_path(); c.rectangle(-60,545,W+120,700); fs(hx('222B4C'),0); tents('camp2',t,8,570,46,fires=34,seed=8); dust(t,30,(1,.7,.4),.5,y0=450)
def s37(t,d,P):
  if t<P[1]: sky('noche',t); moon(330,200); hills(740,hx('232B52'),50,4); ground(hx('28305A'),G-60); tent(1300,G+30,1.9,hx('8A6A4A')); luz(700,.5,240); ged(700,G+70,1.45,0,t,pose='sit',eyes='wide',look=(0,-1),L=(-20,70),R=(20,70))
  else: u=t-P[1]; sky('noche',t); moon(330,200); hills(740,hx('232B52'),50,4); ground(hx('28305A'),G-60); ged(720,G+90,1.5,1,t,eyes='wide',mouth='sad',brow=-1.3,look=(.6,-.6),R=(130,50)); pura(1180,G+90,1.25,-1,t,mouth='flat',eyes='open',L=(-50,110),R=(70,20),item=antorcha(t,.65)); label('SI TIENES MIEDO…',960,190,130,(u-.1)*3) if u<2.4 else label('BAJA Y ESCUCHA',960,190,130,(u-2.4)*3,GOLD)
def s38(t,d,P):
  if t<P[1]: 
    sky('noche',t); moon(300,180); tents('camp3',t,3,690,40,fires=10,x0=1000,x1=2000); poly([(-80,520),(500,600),(1100,830),(1400,1000),(1400,1200),(-80,1200)],hx('28305A'),8); u=t/P[1]; ged(560+u*210,720+u*90,1.1,1,t,pose='walk',eyes='wide',brow=-1,L=(40,50),R=(80,40),rot=.12); pura(330+u*210,650+u*80,1.0,1,t+.5,pose='walk',eyes='wide',brow=-1,L=(40,50),R=(80,40),rot=.12)
  else: grad([(0,hx('0A0F2E')),(1,hx('26336E'))]); ged(960,G+360,2.25,0,t,eyes='wide',mouth='sad',brow=-1.5,look=(sin(t*2.5),.1),L=(-60,50),R=(60,50)); [drop(960+a,400+((t*70+b)%110),.45) for a,b in((-176,0),(178,50))]; label('SÍ: TENÍA MIEDO',960,140,140,(t-P[1]-.2)*3)
def hoguera(t,y=G+40): sky('noche',t); tents('camp4',t,3,640,44,fires=6); ground(hx('2E2C50'),G-90); fire(1130,y+30,1.0,t)
def s39(t,d,P):
  if t<P[1]: sky('noche',t); tents('camp5',t,5,640,48,fires=14); ground(hx('232B52'),G-10); ged(820,G+80,1.3,1,t,pose='kneel',eyes='wide',L=(60,50),R=(90,40)); pura(560,G+80,1.15,1,t,pose='kneel',eyes='wide',L=(60,50),R=(90,40)); blob([(930,960),(960,760),(1120,700),(1290,760),(1330,960)],hx('4A4A68'),9); dark(.1)
  else: hoguera(t); mad(860,G+60,1.25,1,t,0,mouth='talk',R=(110,20)); mad(1420,G+60,1.25,-1,t,1,look=(-.8,0)); blob([(-40,1010),(20,760),(230,700),(420,790),(470,1010)],hx('3A3A5A'),9); c.save(); c.new_path(); c.rectangle(0,0,600,764); c.clip(); c.restore(); lib.SOMBRA=False; c.save(); c.new_path(); c.move_to(-60,0); c.line_to(600,0); c.line_to(600,770); c.line_to(420,785); c.line_to(230,700); c.line_to(20,760); c.line_to(-60,900); c.close_path(); c.clip(); ged(230,1060,1.2,1,t,eyes='wide',brow=-1,look=(1,0)); c.restore(); lib.SOMBRA=True; spot(1130,640,1150,.5)
def ladera(t): sky('oro',t,False); clouds(t,180,6,(1,1,1,.5)); poly([(-80,380),(1000,800),(2000,880),(2000,1200),(-80,1200)],hx('B99A5A'),9)
def s40(t,d,P):
  if t<P[1]: hoguera(t); mad(700,G+80,1.45,1,t,0,mouth='talk',eyes='wide',L=(-110,10),R=(120,-10),al=3); mad(1470,G+80,1.35,-1,t,1,look=(-.8,0)); [ell(820+i*46,360-i*50,16+i*8,14+i*7,WHT,6) for i in range(3)]; label('UN SUEÑO',1180,180,130,(t-.5)*3)
  elif t<P[2]:
    u=t-P[1]; q=clamp(u/max(.1,P[2]-P[1]-.3)); ladera(t); X=60+1230*q*q*.6+1230*q*.4; Y=(380+(X+80)*.389)-130 if X<1000 else 668+(X-1000)*.08; Y-=abs(sin(u*6))*50; tent(1560,870,1.35,hx('7A2F4A')); [line([(X-190-i*40,Y-50+i*50),(X-320-i*40,Y-90+i*50)],9,(1,1,1,.8)) for i in range(3)]; bread(X,Y,130,u*6)
  else:
    u=t-P[2]; q=ease(u*1.8); ladera(t)
    with T(1560,880,1,r=.0): tent(0,0,1.35*(1+.15*q),hx('7A2F4A')) if q<.05 else (poly([(-400,0),(-260,-90-120*(1-q)),(20,-60-200*(1-q)),(240,-110-90*(1-q)),(420,0)],hx('7A2F4A'),9),line([(-180,-20),(120,-190)],16),line([(-180,-20),(120,-190)],8,BROWN),line([(-60,-30),(-20,-70),(140,-30)],6,hx('4A1A2A')))
    bread(1290+40*q,690+40*q,130,8+u); [ell(1290+260*cos(i*.8)*(1+u),800-150*abs(sin(i*.8))*(1+u*.4),(50-i*2)*(1-u*.35),(40-i*2)*(1-u*.35),hx('E6D3A8'),5) for i in range(8) if u<2.3]
def s41(t,d,P):
  if t<P[1]: hoguera(t); mad(700,G+80,1.35,1,t,0,eyes='wide',mouth='o'); mad(1470,G+80,1.45,-1,t,1,mouth='talk',eyes='wide',brow=-1.3,L=(-130,-20),al=3.1,R=(50,110))
  else: u=t-P[1]; c.set_source_rgb(*hx('1A1020')); c.paint(); glow(960,520,900,(1,.5,.2),.55); sword(960,640,1.9*out(u*1.5),0); glow(960,420,420,(1,.8,.4),.4); mad(330,G+140,1.45,1,t,0,eyes='wide',mouth='sad',brow=-1.4); mad(1590,G+140,1.45,-1,t,1,eyes='wide',mouth='talk',brow=-1.4); label('GEDEÓN',960,160,150,(u-.9)*3,GOLD)
@cam(1.03,1.03)
def s42(t,d,P):
  c.save(); c.new_path(); c.rectangle(0,-60,956,1300); c.clip(); grad([(0,hx('0A0F2E')),(1,hx('2B3A7A'))]); ged(478,G+220,1.75,1,t,eyes='wide',mouth='sad',brow=-1.4,L=(-50,50),R=(50,50)); c.restore()
  c.save(); c.new_path(); c.rectangle(964,-60,956,1300); c.clip(); grad([(0,hx('2A0E1E')),(1,hx('7A3A2C'))]); mad(1270,G+220,1.5,-1,t,0,eyes='wide',mouth='sad',brow=-1.4,L=(-50,50),R=(50,50)); mad(1640,G+220,1.5,-1,t+.3,1,eyes='wide',mouth='o',brow=-1.4,L=(-50,50),R=(50,50)); dark(.5) if t<P[1] else None; c.restore(); line([(960,-60),(960,1200)],16)
  label('MIEDO',478,160,140,(t-.5)*3); label('MIEDO',1445,160,140,(t-P[1]-.5)*3,GOLD)
def s43(t,d,P):
  if t<P[1]: sky('noche',t); tents('camp6',t,3,700,40,fires=8,x0=900,x1=2000); ground(hx('232B52'),G-40); luz(800,.45,260); ged(800,G+90,1.5,1,t,pose='kneel',eyes='closed',mouth='smile',L=(75,20),R=(92,16),al=-1.1,ar=-1.1)
  else: u=t-P[1]; sky('noche',t); moon(1560,200); hills(700,hx('232B52'),50,4); ground(hx('28305A'),G-60); w=u>1.6; [isr(200+i*200,G+10+(i%2)*40,.85,(1 if i<4 else -1),t+i,i=i,pose='stand' if w else 'sit',eyes='wide' if w else 'closed',mouth='o' if w else 'flat') for i in range(9) if i!=4]; ged(960,G+110,1.4,0,t,mouth='yell' if w else 'talk',L=(-120,-90) if w else (-60,110),R=(120,-90) if w else (60,110),al=-2,ar=-1.1); label('¡ARRIBA!',960,190,170,(u-1.7)*3,GOLD)
def s44(t,d,P):
  if t<P[1]:
    sky('noche',t); hills(700,hx('232B52'),50,4); ground(hx('28305A'),G-60)
    for g in range(3): 
      if t>.25+g*.35: [isr(200+g*620+i*100,G+(i%2)*60,.8,0,t+i+g,i=i+g*3) for i in range(4)]; label('100',350+g*620,270,150,(t-.3-g*.35)*4,(hx('F2B632'),hx('8FD3F2'),hx('F2836A'))[g])
  else:
    grad([(0,hx('1A1A3E')),(1,hx('4A2A3A'))]); n=1+(t>P[2])+(t>P[3])
    for i in range(3):
      X=400+i*560; rr(X-230,240,460,560,34,hx('2E2C54') if i<n else hx('201E3C'),9)
      if i>=n: continue
      q=back((t-P[1+i])*3); glow(X,520,360,(1,.75,.4),.3)
      if i==0:
        with T(X,530,q): horn(1,1.7,-30,40)
      if i==1:
        with T(X,530,q): jar(0,200,1.9)
      if i==2:
        with T(X,530,q): torch(0,-40,t,1.15,False); jar(0,200,1.9)
        glow(X,450,330,(1,.65,.25),.7); ell(X,366,44,10,hx('FFD36A'),0)
      text(('CUERNO','CÁNTARO','ANTORCHA')[i],X,205 if 0 else 850,74,WHT,12)
def s45(t,d,P):
  if t<P[1]: grad([(0,hx('0A0F2E')),(1,hx('2B3A7A'))]); ged(960,G+190,1.9,0,t,look=(.5,-.8),mouth='flat',R=(40,6),ar=-1.6,L=(-40,90),al=.1)
  elif t<P[2]: u=t-P[1]; grad([(0,hx('0A0F2E')),(1,hx('2B3A7A'))]); w=u>2.0; ged(960,G+150,1.75,0,t,look=(0,0),R=(130,0),L=(-130,0),hl=False,hr=False,item=(lambda:horn(1,1.1,20,-8)) if w else None); torch(733,466,t,1.0) if u>.5 else None; label('ANTORCHA',380,640,100,(u-.5)*3,GOLD); label('CUERNO',1540,640,100,(u-2.0)*3)
  else: u=t-P[2]; sky('noche',t); ground(hx('2E3A5E'),640); c.save(); c.translate(960,800); c.scale(1,.8); sword(-250,0,2.0,pi/2); c.restore(); glow(960,760,600,(.6,.7,1),.3); label('SIN ESPADA EN LA MANO',960,300,130,(u-.3)*3)
def s46(t,d,P):
  if t<P[1]:
    c.set_source_rgb(*hx('18203F')); c.paint(); R=random.Random(3); [ell(R.uniform(0,W),R.uniform(0,H),R.uniform(30,90),R.uniform(14,40),hx('1E2850'),0) for _ in range(40)]; ell(960,500,430,300,hx('2A3260'),8)
    def dib():
      R=random.Random(6); P_=sorted(((960+400*math.sqrt(R.random())*cos(a),510+270*math.sqrt(R.random())*sin(a)) for a in (R.uniform(0,2*pi) for _ in range(70))),key=lambda p:p[1]); [tent(x,y,.17,hx(R.choice(('5A3A78','7A2F3A','3A4A86','6A3A5A')))) for x,y in P_]
    capa('circ',dib); [glow(960+a,500+b,90,(1,.6,.25),.7) for a,b in((-180,-90),(140,60),(0,150),(220,-110),(-60,-10))]; q=ease(t/2.2); [ell(960+(620-90*q)*cos(a),500+(450-80*q)*sin(a),11,13,GOLD,5) for a in(i*pi/24 for i in range(48)) if a<2*pi*q+.01]
  else: grad([(0,hx('060918')),(1,hx('131B3E'))]); stars(t,60,500); [isr(300+i*330,G+120,1.25,1 if i<2 else -1,t,i=i+1,eyes='wide',look=(.6 if i<2 else -.6,0),L=(-30,30),R=(40,20)) for i in range(5) if i!=2]; ged(960,G+170,1.5,0,t,eyes='wide',look=(0,0),R=(20,-2),ar=-1.57,L=(-50,90)); dark(.35)
@cam(1.0,1.1)
def s47(t,d,P):
  if t<P[1]: c.set_source_rgb(*hx('04050F')); c.paint(); stars(t,50,500)
  elif t<P[2]: u=t-P[1]; sky('noche',t); ground(hx('232B52'),G-60); [isr(210+i*300,G+70,1.15,1,t+i,i=i+1,R=(100,-34),L=(-30,90),hr=False,eyes='closed',item=lambda:horn(1,1.05)) for i in range(6)]; [line([(420+i*300,330-10*sin(t*20)),(450+i*300,400),(420+i*300,470+10*sin(t*20))],8,(1,1,1,.7)) for i in range(5)]
  elif t<P[3]: u=t-P[2]; c.set_source_rgb(*hx('1A1430')); c.paint(); [(jar(x,720,1.5) if u<.35 else (glow(x,560,420,(1,.7,.3),.7),torch(x,560,t+x,1.0),shards(x,560,u-.35,1.5,seed=x))) for x in(380,960,1540)]
  else: u=t-P[3]; sky('noche',t); hills(600,hx('1A2148'),60,3); c.new_path(); c.rectangle(-60,590,W+120,700); fs(hx('3A2A40'),0); tents('camp7',t,5,650,46,fires=8,x0=300,x1=1620); [torch(960+960*cos(a)*.95,640+230*sin(a),t+a,.42+.16*(sin(a)+1)) for a in(i*pi/13 for i in range(26)) if a<2*pi*clamp(u*1.3)]; glow(960,700,1000,(1,.6,.25),.45*clamp(u*2))
@cam(1.0,1.12)
def s48(t,d,P):
  sky('fuego',t,False); hills(760,hx('3A1620'),40,4); y=t>P[1]
  for i in range(7):
    if i!=3: isr(150+i*270,G+40+(i%2)*30,1.0,0,t+i,i=i+1,mouth='yell' if y else 'flat',eyes='open',brow=1,L=(-70,-150),al=-1.57,R=(66,90),hl=False); torch(150+i*270-70,G+40+(i%2)*30-410-50,t+i,.7)
  ged(960,G+120,1.5,0,t,mouth='yell' if y else 'flat',brow=1,L=(-118,-60),al=-1.57,hl=False,R=(90,20),hr=False,item=lambda:horn(1,1,20,-8)); torch(783,410,t,1.0)
  if y: label('¡LA ESPADA DE DIOS!',1010,130,130,(t-P[1])*4,GOLD)
def s49(t,d,P):
  if t<P[1]: c.set_source_rgb(*hx('3A1A2A')); c.paint(); poly([(960,-300),(-300,1100),(2220,1100)],hx('5A2A3A'),9); poly([(960,120),(560,1100),(1360,1100)],hx('E07A30'),9); glow(960,600,700,(1,.6,.25),.6); mad(560,G+110,1.5,1,t,0,head=None,eyes='wide',mouth='yell',brow=-1.5,L=(-120,-70),R=(120,-70),al=-2,ar=-1.1,rot=.04*sin(t*25)); mad(1380,G+110,1.5,-1,t,1,eyes='wide',mouth='yell',brow=-1.5,L=(-120,-70),R=(120,-70),al=-2,ar=-1.1,rot=.04*sin(t*23))
  elif t<P[2]:
    sky('fuego',t,False); ground(hx('4A2230'),G-90); [tent(x,G-60,.9,hx(q)) for x,q in((200,'5A3A78'),(1720,'3A4A86'))]; R=random.Random(5)
    Q=[(960+520*cos(i*.62)+14*sin(t*9+i),640+170*sin(i*.62)+10*cos(t*8+i),R.uniform(110,160)) for i in range(26)]; [ell(x,y,r,r*.74,K,16) for x,y,r in Q]; [ell(x,y,r,r*.74,hx('B58F74'),0) for x,y,r in Q]; [ell(x-r*.15,y-r*.2,r*.7,r*.45,hx('CDAA8C'),0) for x,y,r in Q]
    for i in range(7): a=i*.9+.5*sin(t*8+i); X=560+i*135; sword(X,560+90*(i%2),.85,a-2.2)
    Q=[(960+470*cos(i*.7)+14*sin(t*9+i),740+90*sin(i*.7),120) for i in range(18)]; [ell(x,y,r,r*.66,hx('BE987C'),0) for x,y,r in Q]; [ell(x-16,y-22,r*.66,r*.36,hx('DDBFA2'),0) for x,y,r in Q]; [mad(x,y,.62,f,t,i,rot=.25*sin(t*9+i),eyes='wide',mouth='yell',brow=2,L=(-110,-60),R=(110,-60)) for i,(x,y,f) in enumerate(((560,690,1),(960,640,-1),(1370,700,-1)))]; [ell(x,y+120,r,r*.5,hx('CDAA8C'),0) for x,y,r in Q]
    [line([(x,y),(x+50*cos(b),y+50*sin(b))],9,GOLD) for x,y in((700,430),(1230,400)) for b in(t*3+j*1.05 for j in range(6))]
  else: u=t-P[2]; sky('noche',t); glow(200,700,900,(1,.5,.2),.6); hills(760,hx('232B52'),40,4); ground(hx('2E2C50'),G-60); [mad(320+i*300+u*230,G+40+(i%2)*50,1.05,1,t+i*.3,i,pose='run',mouth='yell',eyes='wide',brow=-1.5,L=(-60,-120),R=(70,-120),al=-1.8,ar=-1.3) for i in range(5)]; dust(t,60,(1,.8,.6),.6,v=60,y0=700)
def s50(t,d,P):
  sky('noche',t); moon(960,250,90); hills(740,hx('232B52'),40,4); ground(hx('28305A'),G-60)
  for i in range(8):
    x=130+i*237
    if i in(3,4): continue
    isr(x,G+20+(i%2)*50,1.0,0,t+i,i=i+2,mouth='smile',L=(-76,20),hl=False,R=(56,110)); torch(x-76,G+20+(i%2)*50-320,t+i,.7)
  ged(960,G+110,1.45,0,t,mouth='smile',L=(-96,10),hl=False,R=(60,110)); torch(960-140,G+110-440,t,.95)
def s51(t,d,P):
  if t<P[1]: sky('oro',t,False); per(960,G+90,1.5,0,1,robe=hx('B9A06A'),sash=GOLD,cape=RED,head='casco',hair=hx('3A241C'),beard='corta',sk=hx('C9A06A'),R=(90,20),L=(-70,90),hr=False,item=lambda:sword(0,-30,.8)); dark(.35); cross(960,520,2.2*back((t-1.2)*3))
  elif t<P[2]: pozo(t,f=0,eyes='wide',look=(0,-.7),brow=-1.2,L=(-60,60),R=(60,60)); luz(960,.5,300)
  else: u=t-P[2]; sky('noche',t); halo(960,430,480,t); ged(960,G+140,1.7,0,t,mouth='smile',L=(-96,0),hl=False,R=(90,40),hr=False,item=lambda:horn(1,1,20,-8)); torch(960-163,G+140-530,t,1.05); label('VALIENTE',960,140,170,(u-.3)*3,GOLD)
def s52(t,d,P):
  if t<P[1]: sky('tarde',t); poly([(-80,960),(2000,560),(2000,1200),(-80,1200)],hx('6A4A5A'),9); u=t/P[1]; x=620+u*240; per(x,960-(x+80)*.192+30,1.3,1,t*.6,pose='walk',robe=hx('56607A'),sash=None,hair=hx('2A1A16'),mouth='sad',eyes='half',brow=-1.3,rot=.16,L=(-70,10),R=(50,0)); sack(x-120,960-(x+80)*.192-250,1.5,hx('8A7A6A'),-.3)
  else: u=t-P[1]; valle('alba',t); sun(1340,540,110,.9); poly([(500,1100),(1000,1100),(1360,770),(1310,770)],hx('E6CF9A')); per(760,G+80,1.35,1,t,pose='walk',robe=hx('56607A'),sash=None,hair=hx('2A1A16'),mouth='smile',look=(1,-.3)); label('CON LA FUERZA QUE TIENES',960,190,120,(u-2.6)*3,GOLD)
def s53(t,d,P):
  if t<P[2]:
    valle('tarde',t); poly([(760,1100),(1160,1100),(700,770),(240,770)],hx('E6CF9A'),0); poly([(760,1100),(1160,1100),(1680,770),(1220,770)],hx('E6CF9A'),0); rr(380,650,170,120,8,hx('C9925A'),7); poly([(360,655),(465,575),(570,655)],hx('8A4A30'),7); rr(442,700,42,70,6,hx('FFD36A'),6); [torch(1380+i*90,660+(i%2)*20,t+i,.5) for i in range(4)]; per(960,G+110,1.35,0,t,robe=hx('56607A'),sash=None,hair=hx('2A1A16'),look=(sin(t*1.6),0),brow=-.8,L=(-90,70),R=(90,70)); label('VOLVER',440,420,130,(t-2)*3,hx('F2836A')); label('QUEDARSE',1470,420,130,(t-P[1])*3,GOLD)
  else: valle('tarde',t); [torch(x,620,t+x,1.) for x in(260,1660)]; ged(960,G+140,1.55,0,t,mouth='smile',look=(0,0),L=(-60,110),R=(120,40),ar=-.2); bubble(960,200,640,200,back((t-P[2])*3),['¿Y TÚ?'],140,(60,90))
@cam(1.0,1.08)
def s54(t,d,P):
  valle('alba',t); sun(960,560,120,.9); ged(430,G+100,1.45,1,t,mouth='smile',R=(120,-40+14*sin(t*6)),ar=-1.2); isr(1420,G+90,1.15,-1,t,1,mouth='smile',L=(-100,-50+10*sin(t*5)),al=-1.9); pura(1680,G+100,1.1,-1,t,mouth='smile'); s=back((t-1.0)*2.5)*(1+.03*sin(t*5))
  if s>0:
    with T(960,300,s): rr(-390,-90,780,180,46,hx('D9302A'),10); text('SUSCRÍBETE',0,0,130,WHT,0)
  label('UNA HISTORIA CADA DÍA',960,460,62,(t-1.8)*2.5)
SC=[globals()[f's{i}'] for i in range(1,55)]
def miniatura():
  t=1.0; sky('noche',t); hills(600,hx('1A2148'),60,3); c.new_path(); c.rectangle(-60,560,W+120,700); fs(hx('2A2A50'),0); tents('mini',t,8,600,60,fires=40,seed=8); glow(1400,760,900,(1,.5,.2),.4)
  glow(470,420,900,(1,.7,.3),.5); glow(230,250,620,(1,.7,.3),.6); ged(560,1330,2.75,1,t,eyes='wide',mouth='o',look=(1,-.05),brow=-1.3,L=(-120,-40),hl=False,R=(60,90)); torch(230,330,t,2.1,False)
  text('300',1390,210,400,hx('FFD23A'),30); text('CONTRA 135.000',1370,480,165,WHT,22,maxw=1010)
