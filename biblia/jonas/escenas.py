from lib import *
import lib
def cam(*a,fade=.18):
  def d(f): f.cam=a if a else None; f.fade=fade; return f
  return d
KEY=set('jonás pez nínive dios tarsis huyendo huye tormenta duerme biblia tres secreto culpa rescate tumba oró escuchó oportunidad cuarenta creyeron rey compasivo perdonados planta compasión quieto suscríbete contraria huyó hermoso'.split())
RB=hx('D2572C'); CR=hx('F2E6C6')
def jon(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=RB,sash=hx('3E2A4A'),stripe=CR,hair=hx('3B2116'),beard='corta',sk=SK); o.update(a); per(x,y,k,f,t,**o)
def cap(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('27406B'),sash=GOLD,head='turbante',hcol=hx('F0E6D0'),hair=hx('8C8790'),beard='larga',sk=SK2); o.update(a); per(x,y,k,f,t,**o)
def m1(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('3F7F6E'),sash=BROWN,hair=hx('1F1412'),sk=SK3); o.update(a); per(x,y,k,f,t,**o)
def m2(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('D8B45A'),sash=hx('7A2E2A'),head='pano',hcol=hx('C4573A'),hair=hx('2A1A16'),beard='corta',sk=SK2); o.update(a); per(x,y,k,f,t,**o)
def m3(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('7B5A8C'),sash=BEIGE,hair=hx('A8632E'),beard='larga',sk=hx('E8B088')); o.update(a); per(x,y,k,f,t,**o)
def rey(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('1F6F6B'),sash=GOLD,cape=hx('7A2A55'),head='corona',hair=hx('17100F'),beard='larga',stripe=GOLD,sk=SK2); o.update(a); per(x,y,k,f,t,**o)
SAC=hx('8A7358')
def reysaco(x,y,k=1,f=1,t=0,**a): rey(x,y,k,f,t,**{**dict(robe=SAC,sash=hx('5A4632'),cape=None,head=None,stripe=None),**a})
def soldado(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('6A3A3A'),sash=GOLD,head='casco',hair=hx('17100F'),beard='larga',sk=SK2,R=(80,40),hr=False,item=lambda:spear(0,360)); o.update(a); per(x,y,k,f,t,**o)
def dormido(x,y,k,t):
  "Jonas acostado, cabeza a la izquierda, tapado"
  sack(x-395*k,y+10*k,1.15*k); lib.SOMBRA=False; jon(x,y-62*k,k,1,t,rot=-pi/2,eyes='closed',mouth='flat',L=(-30,110),R=(40,90)); lib.SOMBRA=True
  b=4*sin(t*1.6); blob([(x-235*k,y-118*k+b),(x-60*k,y-132*k+b),(x+70*k,y-100*k),(x+85*k,y+6*k),(x-240*k,y+8*k)],hx('4E6A8A'),7); line([(x-200*k,y-60*k),(x+50*k,y-50*k)],5,hx('3A5070')); line([(x-215*k,y-100*k+b),(x-222*k,y-4*k)],9,hx('E6D3A8'))
def zzz(x,y,t,k=1):
  for i in range(3): u=(t*.45+i/3)%1; text('Z',x+70*u*k+14*sin(u*6),y-190*u*k,(44+50*u)*k,(1,1,1,min(1,3*(1-u))),6*k,.15,1,(.05,.04,.09,min(1,3*(1-u))))
def tripu(t,eyes='wide',mouth='yell'):
  def g(): m1(-400,-90,.62,1,t,eyes=eyes,mouth=mouth,L=(-90,-130),R=(90,-130),al=-2,ar=-1.1); m2(-190,-85,.62,-1,t+1,eyes=eyes,mouth='o',L=(-70,70),R=(70,60)); cap(190,-85,.64,1,t+2,eyes=eyes,mouth=mouth,R=(130,-20)); m3(380,-95,.62,-1,t+3,eyes=eyes,mouth='o',L=(-100,-100),R=(80,40),al=-2.2)
  return g
def tormenta(t,f=None,amp=46,y=640):
  sea_back('tormenta',t,amp,y); q=t%2.6
  if .25<q<.5: bolt(360+int(t/2.6)*420%1400,a=1-(q-.25)*3,seed=int(t/2.6)+2)
  if f: f()
  sea_front('tormenta',t,amp,y+200); rain(t,150,.45)
def cubierta(t,m='tormenta',a=.022,rail=True):
  "sobre la cubierta. usar con T girado"
  sky(m,t); q=m in('tormenta','noche'); waves(t,520+30*sin(t*1.3),34 if q else 10,hx('2A3F5E') if q else hx('3E9CC0'),.9,1); waves(t,600+40*sin(t*1.3+.6),44 if q else 12,hx('1B3050') if q else hx('2F86AE'),1.,2)
  if rail: [rr(x-13,600,26,190,4,hx('7A4E2D'),7) for x in range(-60,2000,170)]; rr(-120,584,2200,34,8,hx('A8713F'),8)
  c.new_path(); c.rectangle(-120,780,2200,600); fs(hx('9A6A3E'),8); [line([(960+(x-960)*.75,784),(960+(x-960)*1.5,1180)],6,hx('6F4828')) for x in range(-400,2400,190)]
def gira(t,a=.022): return T(960-960*1.06+0,540-540*1.06,1.06,r=0) if not a else _G(t,a)
class _G:
  def __init__(s,t,a): s.t=t; s.a=a
  def __enter__(s): c.save(); c.translate(960,540); c.rotate(s.a*sin(s.t*1.3)); c.scale(1.09,1.09); c.translate(-960,-540)
  def __exit__(s,*a): c.restore()
def playa(m,t):
  sky(m,t); n=m=='noche'; waves(t,560,6,hx('3E9CC0') if not n else hx('22385A'),.6,1,True); waves(t,660,9,hx('57B3CE') if not n else hx('2A4A70'),.7,2); blob([(-80,820),(300,770),(800,790),(1300,740),(2000,770),(2000,1300),(-80,1300)],hx('EBCF92') if not n else hx('6A6A80')); line([(-80,806),(300,757),(800,777),(1300,727),(2000,757)],12,(1,1,1,.75))
def campo(t,m='dia'):
  sky(m,t); hills(640,hx('9DB36A'),80,4); hills(730,hx('7F9C55'),50,8); ground(hx('B9A95E'),G-50)
def cerro(m,t,s=.5,cx=1400):
  "Ninive vista desde fuera; suelo delante"
  sky(m,t); hills(650,mix(hx('C79A63'),hx('5A3A5A'),.3 if m!='dia' else 0),70,3)
  with T(cx-960,0): nineveh(740,s,t)
  c.new_path(); c.rectangle(-60,738,W+120,500); fs(hx('DDB470') if m in('dia','oro') else hx('C98F5A'),7); R=random.Random(5); [line([(x,y),(x+50,y)],5,hx('B58A4C')) for x,y in((R.uniform(0,W),R.uniform(780,1060)) for _ in range(22))]
def calle(t,m='dia'):
  sky(m,t); R=random.Random(8)
  for i in range(8): x=i*260+40; w=R.uniform(190,240); h=R.uniform(300,470); rr(x-w/2,G-60-h,w,h+40,4,mix(hx('D2A56C'),WHT,R.random()*.25),8); [rr(x-w/2-6+j*(w+12)/5,G-84-h,(w+12)/9,30,3,hx('D2A56C'),6) for j in range(5)]; rr(x-34,G-180,68,150,34,hx('4A2E22'),7); rr(x-16,G-30-h,32,52,14,hx('3A2A3A'),5)
  ground(hx('E0BC82'),G-60)
def luz(x,t,a=.5,w=500): beam(x,-60,w*.45,G+60,w*1.5,(1,.93,.65),a); glow(x,-20,600,(1,.9,.6),a*.9)
def duda(x,y,s,sz=300): text('?',x,y,sz,GOLD,18,.06,back(s))

@cam(1.0,1.1,0,10,fade=.5)
def s1(t,d,P):
  if t<P[1]: tormenta(t,lambda: ship(960,760,.92,t*1.15,.16,'torn',tripu(t),bob=34))
  else:
    u=t-P[1]
    with gira(t,.05): cubierta(t); rr(930,-100,70,900,10,hx('8C5A34'),8); m1(500,900,1.35,1,t,eyes='wide',mouth='yell',R=(150,-70),L=(90,-110),al=-.6,ar=-.6); m3(1400,900,1.35,-1,t,pose='kneel',eyes='closed',mouth='o',L=(-90,-20),R=(-70,-16),al=-2,ar=-2); m2(1700,930,1.3,-1,t,eyes='wide',mouth='yell',L=(-90,-150),R=(90,-150),al=-2,ar=-1)
    q=(u*.8)%1.5; crate(700+420*q,620-500*q+760*q*q,150,q*3); rain(t,160,.5)
    if .2<u%2<.35: c.set_source_rgba(.9,.92,1,.35); c.paint()
@cam(1.05,1.25,0,-60)
def s2(t,d,P): hold(t,.07); [jar(x,G-10,1.15,r=.05*sin(t*1.5)) for x in(210,330)]; crate(1600,G,170); crate(1760,G+10,140); dormido(1120,G+50,1.35,t); zzz(790,560,t,1.1); spot(880,760,1150,.72)
def s3(t,d,P):
  if t<P[1]:
    def dentro(): glow(0,10,300,(1,.7,.3),.8); dormido(95,60,.5,t)
    tormenta(t,lambda: ship(960,680,1.45,t,.07,None,None,cut=dentro,bob=12),44,660); glow(960,720,420,(1,.75,.35),.35)
  else:
    u=t-P[1]; sky('noche',t); moon(1500,210,70); hills(690,hx('2A2F55'),70,5); ground(hx('4A4560'),G-60); jon(1250-u*260,G+70,1.45,-1,t,pose='run',eyes='wide',mouth='o',look=(.9,0),brow=-1,L=(-60,60),R=(60,70)); [line([(1420-u*260+i*40,G-60-i*90),(1560-u*260+i*40,G-60-i*90)],8,(1,1,1,.7)) for i in range(4)]
@cam(1.0,1.2)
def s4(t,d,P): c.set_source_rgb(*hx('060A18')); c.paint(); glow(960,440,760,(.3,.6,1),.4); text('¿DE QUIÉN HUYE?',960,460,190,GOLD,18,0,.85+.15*out(t*2)); dust(t,40,(.7,.85,1),.6)
@cam(1.1,1.0,fade=.5)
def s5(t,d,P):
  sky('tarde',t); sun(960,600,130,.9); waves(t,640,10,hx('A85A5A'),.7,1); ship(1560,735,.42,t,.03,'full'); waves(t,760,16,hx('6A3F62'),.8,2); bigfish(470,900,.55,1,t,0,hx('3A3A66')); waves(t,890,18,hx('3E2A50'),.9,.5); q=out(t*1.2)
  text('JONÁS',960,300-(1-q)*60,290,GOLD,22,0,q)
  if t>P[1]:
    with T(960,520,back((t-P[1])*3)): rr(-340,-54,680,108,20,hx('F3E3B8')); text('LIBRO DE JONÁS',0,0,76,hx('6B2A20'),0,maxw=620)
def s6(t,d,P):
  if t<P[1]:
    u=t/P[1]; sky('dia',t); waves(t,600,12,hx('3E9CC0'),.8,1); x=500+900*u; y=900-1700*u*(1-u)
    with T(x,y,1,r=-.75+1.5*u): bigfish(0,0,.85,1,t)
    sea_front('dia',t,22,800); splash(480,830,t-.05,1.2); splash(1460,830,t-P[1]+.7,1.2)
  elif t<P[2]: u=t-P[1]; sky('oro',t,False); scroll(560,520,1.9,-.04,7,title='JONÁS'); text('3',1290,400,420,hx('B8322C'),22,0,back((u-.5)*3)); label('VERSÍCULOS',1290,690,130,(u-.9)*3)
  else: u=t-P[2]; cerro('tarde',t,.62,1180); sun(300,420,80,.7); jon(440,G+80,1.35,1,t,look=(1,-.2),mouth='o',brow=-.6); label('LO QUE VINO DESPUÉS',1120,150,100,(u-.3)*3,GOLD)
def s7(t,d,P):
  campo(t); tree(250,G,1.3,False,t); tree(1720,G-20,1.1,False,t); [sheep(x,G+y,.7,f,t+x) for x,y,f in((1300,0,-1),(1480,40,1),(1150,-20,1))]
  if t<P[1]: jon(780,G+70,1.45,1,t,mouth='smile',R=(80,60),hr=False,item=lambda:(line([(0,-90),(0,220)],20),line([(0,-90),(0,220)],9,BROWN))); label('PROFETA DE ISRAEL',1120,170,110,(t-.7)*3,GOLD)
  else: u=t-P[1]; dark(.28*ease(u*2)); luz(780,t,.7*ease(u*1.5)); jon(780,G+70,1.45,0,t,eyes='wide',mouth='flat',look=(0,-1),L=(-100,50),R=(100,50),al=2.5,ar=.6); dust(t,50,(1,.95,.7),.8,x0=400,x1=1160); label('VE A NÍNIVE',1380,270,130,(u-2.4)*3,GOLD)
@cam(1.0,1.12,0,10)
def s8(t,d,P):
  if t<P[1]: sky('oro',t,False); hills(600,hx('C79A63'),60,3); nineveh(G-40,.95,t); ground(hx('DDB470'),G-30); label('NÍNIVE',960,130,170,(t-.3)*3)
  else: sky('fuego',t,False); nineveh(G-60,1.2,t,hx('9A6A52')); dark(.25,(.2,.03,.03)); ground(hx('8A5A42'),G-40); [soldado(x,G+80,1.3,0,t+i,eyes='half',brow=1.2,look=(0,0)) for i,x in enumerate((330,750,1170,1590))]
def s9(t,d,P):
  campo(t,'alba')
  if t<P[1]: q=ease(t*1.6); tree(1560,G,1.4,False,t); jon(860,G+70,1.5,1,t,pose='kneel' if q<.5 else 'stand',look=(1,-.2),brow=-.4)
  else:
    u=t-P[1]; line([(960,G+40),(960,330)],40); line([(960,G+40),(960,330)],26,BROWN)
    poly([(980,350),(1380,350),(1450,410),(1380,470),(980,470)],hx('D9B06A'),9); text('NÍNIVE',1180,410,88,hx('4A2A1A'),0); poly([(940,500),(540,500),(470,560),(540,620),(940,620)],hx('D9B06A'),9); text('TARSIS',730,560,88,hx('4A2A1A'),0)
    jon(780-u*190,G+100,1.35,-1,t,pose='walk',look=(.9,-.2),mouth='flat',brow=-1,L=(-40,100),R=(40,100))
def s10(t,d,P):
  sky('dia',t); waves(t,600,8,hx('3E9CC0'),.7,1)
  if t<P[1]: ship(1240,720,.95,t,.015,'roll',bob=5); waves(t,800,9,hx('2F86AE'),.8,2); rr(-60,G-40,W+120,400,0,hx('B98550'),8); [line([(x,G-36),(x-60,1200)],6,hx('8F6238')) for x in range(60,2100,150)]; [rr(x,G-80,44,90,10,hx('7A4E2D'),7) for x in(820,1480)]; [jar(x,G+30,1.0) for x in(120,240)]; sack(1700,G+70,1.1); sack(1830,G+90,1.1); jon(330+t*130,G+90,1.3,1,t,pose='walk',look=(1,-.2)); label('JOPE',330,170,140,(t-.5)*3)
  else: ship(1000,690,1.3,t,.015,'roll',bob=5); waves(t,820,8,hx('2F86AE'),.8,2); rr(-60,G-20,W+120,400,0,hx('B98550'),8); [line([(x,G-16),(x-60,1200)],6,hx('8F6238')) for x in range(60,2100,150)]; u=t-P[1]; cap(1260,G+90,1.55,-1,t,mouth='smile',L=(-150,50),R=(50,110),al=2.9); jon(700,G+90,1.5,1,t,mouth='flat',look=(1,.5),R=(150,20+20*ease(u)),L=(-50,110)); [ell(978+i*17,620+(i%2)*14+10*ease(u),15,15,GOLD,5) for i in range(4)]
@cam(1.0,1.0)
def s11(t,d,P):
  mapa(t); S=[(1290,640),(1150,690),(1000,650),(850,690),(700,630),(560,625),(430,590)]
  ell(1305,635,18,18,RED,6); text('JOPE',1400,690,58,hx('4A2A1A'),0); ell(1560,440,18,18,RED,6); text('NÍNIVE',1560,500,62,hx('4A2A1A'),0)
  if t<P[1]: duda(620,300,(t-.5)*3,330); label('TARSIS',950,210,120,(t-1)*3)
  else:
    ell(400,470,150*back((t-P[1])*2),105*back((t-P[1])*2),None,12,0,RED); label('TARSIS',400,400,86,(t-P[1]-.3)*3); label('¿SUR DE ESPAÑA?',470,250,76,(t-P[1]-1.3)*3,GOLD)
  if t>P[2]:
    q=clamp((t-P[2])/1.8); n=int(1+q*40)
    def at(z): z=min(z,.9999)*(len(S)-1); i=int(z); a,b=S[i],S[i+1]; return a[0]+(b[0]-a[0])*(z-i),a[1]+(b[1]-a[1])*(z-i)
    [ell(*at(i/40),7,7,hx('B8322C'),0) for i in range(n)]; x,y=at(q); ship(x,y,.16,t,.05,'full',f=-1,bob=8)
def s12(t,d,P):
  if t<P[1]:
    with gira(t,.012): cubierta(t,'tarde'); sack(1250,G+60,1.4); crate(1480,G+60,190); jon(820,G+90,1.6,0,t,look=(-.9,-.1),mouth='flat',brow=-1,L=(-50,110),R=(50,110)); duda(1180,330,(t-.2)*3,260)
  else:
    c.set_source_rgb(*hx('231A33')); c.paint(); glow(960,480,900,(1,.75,.35),.45); u=t-P[1]; scroll(960,500,1.9,.03*sin(t),0,True); 
    if t<P[2]: duda(960,440,(u-.2)*3,300)
    else: v=t-P[2]; [line([(960-420,500-s*230),(960+420,500+s*230)],40) or line([(960-420,500-s*230),(960+420,500+s*230)],22,hx('C9A66B')) for s in(-1,1)]; ell(960,500,86,86,RED,9); ell(960,500,54,54,hx('8E211C'),5); text('?',960,500,80,hx('E8A08A'),0); label('SECRETO',960,150,140,(v-.1)*3,GOLD)
    dust(t,40,(1,.9,.6),.5)
def s13(t,d,P):
  if t<P[1]: q=ease(t/P[1]); sea_back('dia',t,14+30*q); dark(.5*q); clouds(t,190-60*(1-q),9,(.2,.22,.28,.95*q),4,90,1.9); ship(900,760,.85,t,.03+.07*q,'full',bob=10+14*q); sea_front('dia',t,18+30*q,830); dark(.3*q); wind(t,16,120,760,.8)
  else: u=t-P[1]; tormenta(t,lambda: ship(880,760,1.0,t*1.1,.17,'torn',tripu(t),bob=36),56); X=1650-260*ease(u/2); blob([(X+460,1180),(X+430,360),(X+210,190),(X-20,250),(X-120,400),(X+20,350),(X+110,440),(X+60,700),(X-80,1180)],hx('2C5478'),9); line([(X+210,196),(X-20,256),(X-116,396),(X+20,352)],22,WHT); [ell(X-60+i*34,300+40*sin(i*2+t*6),15,15,WHT,0) for i in range(8)]
def s14(t,d,P):
  if t<P[1]:
    with gira(t,.05): cubierta(t); m1(470,G+190,1.9,1,t,eyes='wide',mouth='o',brow=-1.3,L=(-60,40),R=(60,40)); cap(960,G+190,1.9,0,t,eyes='wide',mouth='sad',brow=-1.3,look=(0,-.8),L=(-70,50),R=(70,50)); m3(1450,G+190,1.9,-1,t,eyes='wide',mouth='o',brow=-1.3,L=(-60,40),R=(60,40))
    rain(t,150,.5)
  elif t<P[2]:
    with gira(t,.04): cubierta(t); m1(400,G+70,1.45,-1,t,pose='kneel',eyes='closed',mouth='talk',L=(-92,16),R=(-75,20),al=4.2,ar=4.2); m2(960,G+90,1.45,0,t,eyes='closed',mouth='talk',L=(-110,-140),R=(110,-140),al=-2,ar=-1.1); m3(1500,G+70,1.45,1,t,pose='kneel',eyes='closed',mouth='talk',L=(75,20),R=(92,16),al=-1.1,ar=-1.1)
    rain(t,150,.5)
  else:
    u=t-P[2]; tormenta(t,None,44,620)
    def g(): m2(-330,-80,.75,-1,t,eyes='wide',mouth='yell',L=(-120,-60),R=(-90,-90)); m1(-60,-80,.75,-1,t,eyes='wide',mouth='o',L=(-110,-20),R=(-80,-40)); m3(220,-80,.75,-1,t,eyes='wide',mouth='yell',L=(-120,-90),R=(-80,-110))
    ship(1180,760,1.25,t,.08,None,g,bob=20); sea_front('tormenta',t,44,860)
    for i in range(3):
      q=(u*.75+i*.5)%1.5; X,Y=880-430*q,470-300*q+620*q*q; (crate(X,Y+60,110,-q*3) if i==0 else jar(X,Y+70,.85,r=-q*4) if i==1 else sack(X,Y+60,.85,r=-q*3))
    splash(300,900,(u*.75)%1.5-.9,1); rain(t,120,.4)
def s15(t,d,P):
  if t<P[1]: hold(t,.07); beam(1290,-20,300,G,700,(.6,.72,1),.5); [rr(x,-60,26,G+70,5,hx('A8713F'),8) for x in(1150,1404)]; [rr(1150,60+i*100,280,22,5,hx('A8713F'),8) for i in range(9)]; crate(330,G+10,180); jar(560,G,1.2); q=ease(t/P[1]); jon(1290,470+440*q,1.25,-1,t,pose='walk',eyes='half',mouth='flat',L=(-95,-40+30*sin(t*7)),R=(95,-40-30*sin(t*7)),al=-1.6,ar=-1.6)
  else: hold(t,.07); glow(700,620,500,(1,.7,.35),.4); dormido(1400,G+110,2.2,t); zzz(880,500,t,1.6)
def lampara(): line([(0,0),(0,40)],8); rr(-26,40,52,64,12,hx('C98A3A'),6); ell(0,74,12,18,hx('FFE08A'),0); glow(0,74,330,(1,.7,.3),.5)
def s16(t,d,P):
  hold(t,.06)
  if t<P[1]: dormido(900,G+70,1.25,t); zzz(500,600,t,1.); cap(1420,G+80,1.55,-1,t,eyes='wide',mouth='o',brow=-1.3,look=(-.9,.5),L=(-130,-20),R=(90,40),item=lampara)
  else: u=t-P[1]; sack(420,G+70,1.5); jon(640,G+90,1.45,1,t,pose='sit',eyes='wide',mouth='o',brow=-1,look=(1,-.5),L=(-60,120),R=(60,90)); cap(1250,G+90,1.6,-1,t,mouth='yell' if u<3.4 else 'talk',eyes='wide',brow=1,L=(-170,-10+16*sin(t*8)),R=(100,-60),al=3,ar=-1.); bubble(760,200,660,160,back(u*3) if u<3.4 else 1,['¡LEVÁNTATE!'] if u<3.4 else ['QUIZÁ TU DIOS...'],92,(170,80),RED if u<3.4 else K)
def s17(t,d,P):
  with gira(t,.035):
    cubierta(t)
    if t<P[1]: cap(960,G+40,1.35,0,t,look=(0,.8),brow=-.5,L=(-50,40),R=(50,40)); m1(470,G+110,1.45,1,t,pose='kneel',look=(.8,.8),R=(110,70),L=(40,90)); m3(1450,G+110,1.45,-1,t,pose='kneel',look=(-.8,.8),L=(-110,70),R=(-40,90)); [ell(1120+i*50,870+14*(i%2)-(abs(sin(t*6+i))*70 if t<2.2 else 0),24,18,hx(q),6) for i,q in enumerate(('D9D2C4','8C8391','E6D3A8','6A6470'))]
    else: m1(330,G+90,1.35,1,t,eyes='wide',R=(150,10),L=(-50,110),mouth='o'); m2(610,G+60,1.25,1,t,eyes='wide',R=(140,10),L=(-50,110),hr=True); cap(1590,G+90,1.4,-1,t,eyes='wide',L=(-150,10),R=(50,110),al=3.1,mouth='o'); jon(1100,G+70,1.5,0,t,eyes='half',mouth='sad',brow=-1.2,look=(0,.7)); glow(1100,480,420,(1,.85,.5),.3); ell(880,870,44,30,RED,7); glow(880,870,150,(1,.6,.4),.5)
  rain(t,90,.3)
def s18(t,d,P):
  with gira(t,.03): cubierta(t); jon(960,G+100,1.3,0,t,eyes='wide',mouth='sad',brow=-1.1,look=(sin(t*1.6),0)); m1(230,G+130,1.5,1,t,mouth='talk',eyes='wide',brow=1,R=(130,30)); cap(1700,G+130,1.5,-1,t,mouth='talk',eyes='wide',brow=1,L=(-130,30),al=3.1)
  rain(t,80,.3); bubble(480,190,520,140,back(t*3.5),['¿QUIÉN ERES?'],76,(-90,90)); bubble(1430,190,600,140,back((t-P[1])*3.5),['¿DE DÓNDE VIENES?'],70,(90,90)); bubble(960,345,520,110,back((t-P[2])*3.5),['¿QUÉ HAS HECHO?'],66,(0,40),RED)
def s19(t,d,P):
  if t<P[1]:
    with gira(t,.03): cubierta(t); jon(960,G+170,1.95,0,t,mouth='talk',look=(0,0),L=(-90,60),R=(60,20)); m1(330,G+110,1.3,1,t,eyes='wide'); cap(1600,G+110,1.3,-1,t,eyes='wide')
    rain(t,70,.3)
  else: u=t-P[1]; sky('alba',t); [halo(960,420,430,t)]; hills(640,hx('8A6A8A'),170,6,1.3); hills(700,hx('6A8A5A'),90,2); waves(t,760,14,hx('3E8CB0'),.8,1); waves(t,860,18,hx('2A6A92'),.9,2); label('EL MAR Y LA TIERRA',960,150,120,(u-1.3)*3,GOLD)
def s20(t,d,P):
  if t<P[1]:
    with gira(t,.025): cubierta(t); jon(960,G+230,2.3,0,t,eyes='half',mouth='sad',brow=-1.2,look=(0,.5)); rain(t,70,.3)
  else:
    u=t-P[1]; c.set_source_rgb(*hx('1F5F88')); c.paint(); R=random.Random(4)
    for i in range(90): x,y=R.uniform(-60,W+60),R.uniform(-60,H+60); line([(x,y),(x+34,y-13-6*sin(t*2+i)),(x+68,y)],6,(1,1,1,.3))
    halo(960,480,300,t,(.7,.9,1)); z=.95-.45*ease(u/2.5)
    with T(960,500,z): blob([(-330,0),(-200,-110),(150,-110),(360,0),(150,110),(-200,110)],hx('8C5A34'),9); [line([(-240+i*80,-96),(-240+i*80,96)],6,hx('5E3A20')) for i in range(7)]; rr(-40,-210,60,420,20,hx('F1E3C2'),9); ell(-160,0,44,44,hx('3B2116'),7); ell(-160,0,70,40,None,0); [blob([(-340-i*90,-60-i*40),(-430-i*110,-120-i*60),(-400-i*100,-90-i*50)],WHT,0) or blob([(-340-i*90,60+i*40),(-430-i*110,120+i*60),(-400-i*100,90+i*50)],WHT,0) for i in range(3)]
    for i,(x,y) in enumerate(((960,140),(300,500),(1620,500),(960,850))): label('EL MAR',x,y,110,(u-.4-i*.35)*3,hx('BFE3F2'))
def s21(t,d,P):
  if t<P[1]: tormenta(t,lambda: ship(960,720,.6,t*1.2,.22,'torn',bob=50),90,560)
  else:
    with gira(t,.05):
      cubierta(t); m1(360,G+100,1.35,1,t,eyes='wide',mouth='o',brow=-1); cap(1600,G+100,1.35,-1,t,eyes='wide',mouth='o',brow=-1)
      if t<P[2]: jon(960,G+110,1.65,0,t,mouth='talk',look=(0,0),brow=-.8,L=(-80,90),R=(80,90))
      else: glow(960,430,520,(1,.85,.55),.35); jon(960,G+110,1.65,0,t,mouth='talk',look=(0,0),brow=-1,L=(-160,10) if t<P[2]+3 else (-20,60),R=(160,10) if t<P[2]+3 else (20,60),al=3 if t<P[2]+3 else -.6,ar=.1 if t<P[2]+3 else 3.7)
    rain(t,150,.5)
    label('POR MI CULPA',960,140,120,(t-P[2]-3.2)*3,GOLD) if t>P[2] else None
def remeros(t):
  def g(): [f(-380+i*200,-70,.62,-1,t,pose='stand',rot=.16*sin(t*3.2),eyes='closed' if i%2 else 'open',mouth='sad',brow=1,L=(-70,60),R=(-50,70)) for i,f in enumerate((m1,m2,cap,m3))]
  return g
def s22(t,d,P):
  if t<P[1]:
    with gira(t,.03): cubierta(t); glow(960,420,700,(1,.85,.55),.45); [f(x,G+130,1.55,ff,t+i,eyes='open',mouth='sad',brow=-1.2,look=(ff*.5,.2)) for i,(f,x,ff) in enumerate(((m1,360,1),(m2,760,1),(cap,1160,-1),(m3,1560,-1)))]
    rain(t,60,.25)
  elif t<P[2]:
    with gira(t,.03): cubierta(t); [f(x,G+130,1.6,0,t+i,eyes='wide',mouth='o',brow=-.6,look=(.8*sin(t*9),0),L=(-90,20),R=(90,20),al=-2,ar=-1.1,tilt=.07*sin(t*9)) for i,(f,x) in enumerate(((m1,420),(cap,960),(m3,1500)))]
    label('¡NO!',960,170,210,(t-P[1])*4,hx('FF8A6A'))
  else:
    def f(): hills(590,hx('3A4A44'),60,9); ship(900,760,1.05,t,.07,None,remeros(t),7,bob=18)
    sea_back('tormenta',t,36,640); blob([(1500,640),(1600,500),(1760,440),(2000,420),(2000,680)],hx('4A5A4A')); ship(840,770,1.05,t,.07,None,remeros(t),7,bob=18); sea_front('tormenta',t,40,880); rain(t,130,.45); label('TIERRA',1660,330,90,(t-P[2]-1.4)*3)
def s23(t,d,P):
  if t<P[1]:
    with gira(t,.05): cubierta(t); [f(x,G+110,1.5,ff,t,pose='sit',eyes='closed',mouth='o',brow=-1.3,tilt=.14*ff,L=(-60,110),R=(60,110)) for f,x,ff in((m1,420,1),(m2,960,0),(m3,1500,-1))]
    rain(t,160,.5)
  else: u=t-P[1]; sky('tormenta',t); q=ease(u/2.2); blob([(-100,1200),(-100,700),(300,640-120*q),(700,420-160*q),(1060,240-130*q),(1400,200-120*q),(1560,300-80*q),(1420,330-80*q),(1330,470-60*q),(1400,700),(1700,800),(2040,780),(2040,1200)],hx('234A6E'),10); line([(700,424-160*q),(1060,244-130*q),(1400,204-120*q),(1556,300-80*q),(1424,326-80*q)],24,WHT); [line([(300+i*190,720-i*50),(520+i*190,600-i*64-60*q)],7,(1,1,1,.3)) for i in range(5)]; ship(1560,800,.42,t*1.3,.2,None,bob=18); waves(t,880,40,hx('14263F')); rain(t,160,.5)
def s24(t,d,P):
  if t<P[1]:
    with gira(t,.03): cubierta(t); luz(960,t,.3); [f(x,G+80,1.4,ff,t,pose='kneel',eyes='closed',mouth='talk' if i==1 else 'sad',brow=-1.3,L=(75*ff,20) if ff>0 else (-92,16),R=(92*ff,16) if ff>0 else (-75,20),al=-1.1 if ff>0 else 4.2,ar=-1.1 if ff>0 else 4.2) for i,(f,x,ff) in enumerate(((m1,430,1),(cap,800,1),(m3,1480,-1)))]; jon(1130,G+60,1.35,0,t,mouth='flat',brow=-.8,eyes='closed')
    rain(t,120,.4)
  else:
    u=t-P[1]; sea_back('tormenta',t,44,620); ship(620,760,1.15,t,.08,None,lambda:(m1(60,-85,.66,1,t,eyes='wide',mouth='sad',brow=-1.3,R=(90,10)),cap(270,-85,.68,1,t,eyes='closed',mouth='sad',brow=-1.3,L=(-30,40),R=(30,40)),m3(-180,-85,.66,1,t,eyes='wide',mouth='sad',brow=-1.3)),bob=14)
    if u<.75: lib.SOMBRA=False; jon(1130+330*u,500+340*u*u*1.9,.8,1,t,rot=.35+u*.9,eyes='closed',mouth='flat',L=(-110,-20),R=(110,-20)); lib.SOMBRA=True
    sea_front('tormenta',t,44,860); splash(1420,850,u-.7,1.5); rain(t,120,.4)
@cam(1.12,1.0,fade=.3)
def s25(t,d,P): q=ease(t/1.6); sky('alba',t); sun(1380,470,90,.9*q+.1); waves(t,620,5*(1-q)+1.5,hx('8FB8C9'),.4,1); ship(800,740,.9,t,.01,None,lambda:(m1(-250,-85,.62,1,t,eyes='wide',mouth='o'),cap(20,-85,.64,1,t,eyes='wide',mouth='o'),m3(270,-85,.62,1,t,eyes='wide',mouth='o')),bob=3); waves(t,800,3,hx('6FA3BA'),.4,2); waves(t,930,3,hx('5A90AB'),.4,.5); line([(1330,880),(1430,880)],6,(1,1,1,.7)); dark(.35*(1-q))
def hundido(x,y,k,t,**a): lib.SOMBRA=False; jon(x,y,k,1,t,**{**dict(rot=.25+.06*sin(t),eyes='closed',L=(-110,-90),R=(100,-100),al=-2,ar=-1),**a}); lib.SOMBRA=True
def s26(t,d,P):
  q=t/d
  if t<P[1]: under(t,.15+.2*q); glow(960,-40,800,(.7,.95,1),.5); hundido(960,640+70*t,1.25,t,mouth='o'); bubbles(t,700,1240,26); [line([(880+i*60,250+70*t-i%2*40),(880+i*60,150+70*t)],6,(1,1,1,.35)) for i in range(4)]
  else: under(t,.55,True); [weed(x,1160,h,t+i,hx('2A6A4A')) for i,(x,h) in enumerate(((160,620),(330,820),(1560,800),(1740,600)))]; hundido(980,820,1.4,t,rot=.1+.05*sin(t),mouth='flat'); [weed(x,1180,h,t+i,hx('3A8A5A'),8) for i,(x,h) in enumerate(((700,800),(830,640),(1180,860)))]; line([(900,470),(960,440),(1040,452),(1090,500)],26); line([(900,470),(960,440),(1040,452),(1090,500)],15,hx('3A8A5A')); bubbles(t,500,1400,18,5)
def s27(t,d,P):
  under(t,.95,False)
  if t<P[1]: q=ease(t/1.4); glow(1350,500,420*q,(.5,.8,1),.5); ell(1350,500,44*q,46*q,WHT,0); ell(1332,502,20*q,24*q,K,0); hundido(520,720,.9,t); bubbles(t,300,800,12)
  else: u=t-P[1]; glow(960,420,1000,(.3,.6,.9),.4); q=out(u/1.6); bigfish(1900-650*q,500,1.35*(.7+.3*q),-1,t,.12,hx('345C86')); hundido(330,700,.72,t); bubbles(t,0,W,30)
def s28(t,d,P):
  if t<P[1]: sky('oro',t,False); dark(.15); 
  else: under(t,.6)
  if t<P[1]:
    blob([(420,520),(520,340),(860,270),(1180,360),(1380,500),(1520,420),(1620,330),(1640,450),(1560,560),(1400,620),(1000,720),(600,700)],hx('4A5A70'),10); line([(430,560),(600,600),(760,570)],9); ell(640,480,14,16,WHT,6); [line([(700,280),(690+s*70,180),(690+s*130,210)],12,hx('7DB9CF')) for s in(-1,1)]; label('¿BALLENA?',960,800,140,(t-.3)*3); cross(980,500,2.0*back((t-1.5)*3))
  elif t<P[2]: u=t-P[1]; luz(960,t,.55,800); bigfish(980,540,1.15,1,t,0); bubbles(t,100,1800,20); label('UN GRAN PEZ',960,140,140,(u-.5)*3,GOLD)
  else:
    u=t-P[2]; q=ease(u/1.0); bigfish(420+420*q,540,1.5,1,t,1-.95*ease((u-.75)*3),hx('345C86'))
    if u<.95: hundido(1640-150*q,660,.62,t,rot=.25)
    bubbles(t,1000,1900,26); dark(ease((u-1.0)*2.2)*.9) 
@cam(1.0,1.06)
def s29(t,d,P):
  under(t,.8,False); bigfish(960,560,.95,1,t,0,glowin=.7,inside=lambda:jon(-60,118,.44,0,t,pose='sit',eyes='half',mouth='sad',brow=-1)); bubbles(t,0,W,18); weed(150,1160,420,t); weed(1780,1160,520,t+1)
  for i in range(3):
    q=back((t-.15-i*.6)*3)
    if q>0:
      with T(560+i*400,170,q): ell(-46,0,46,46,hx('FFD257'),8); [line([(-46+62*cos(a*pi/4),62*sin(a*pi/4)),(-46+78*cos(a*pi/4),78*sin(a*pi/4))],8,hx('FFD257')) for a in range(8)]; c.new_path(); c.arc(80,0,46,.6,5.2); c.curve_to(62,-22,62,22,118,26); c.close_path(); fs(hx('DCE6FF'),8)
def s30(t,d,P):
  if t<P[1]: belly(t,.12); jon(960,G+70,1.35,0,t,pose='sit',eyes='wide',mouth='sad',brow=-1.3,look=(sin(t*2),-.6)); spot(960,620,900,.7)
  elif t<P[2]:
    u=t-P[1]; under(t,.6+.4*ease(u/4)); hundido(960,420+130*u,.55,t,rot=.5); bubbles(t,800,1120,10); [blob([(x,1200),(x+100,1000-h),(x+240,940-h),(x+420,1200)],hx('06101F'),6) for x,h in((-60,60),(300,0),(1300,30),(1600,90))]; spot(960,600,900,.5); label('SIN EL PEZ...',960,140,120,(u-1)*3)
  else:
    u=t-P[2]; under(t,.45); halo(960,520,420,t,(1,.85,.5)); bigfish(960,560,1.05,1,t,0,glowin=1,inside=lambda:jon(-60,122,.46,0,t,pose='sit',eyes='open',mouth='smile')); bubbles(t,0,W,20)
    if u<2.0: label('TUMBA',960,140,150,u*3,hx('C9C9D6')); line([(720,140),(720+480*ease((u-.8)*2),140)],20,RED) if u>.8 else None
    else: label('RESCATE',960,140,170,(u-2.0)*3,GOLD)
def s31(t,d,P):
  if t<P[1]: belly(t,.05); jon(960,G+70,1.3,0,t,pose='sit',eyes='half',mouth='sad',brow=-1.3,L=(-20,80),R=(20,80),look=(0,.7)); spot(960,620,700,.88)
  else: u=t-P[1]; belly(t,.2+.25*ease(u)); jon(860,G+80,1.65,1,t,pose='kneel',eyes='closed',mouth='talk',L=(75,20),R=(92,16),al=-1.1,ar=-1.1,tilt=-.1); glow(980,480,520,(1,.85,.5),.45*ease(u)); dust(t,40,(.8,.9,1),.6,x0=400,x1=1500)
@cam(1.0,1.14,0,20)
def s32(t,d,P):
  q=ease((t-P[1]+.2)*1.2) if t>P[1]-.2 else 0; belly(t,.12); luz(960,t,.75*q,700); jon(960,G+230,2.25,0,t,eyes='closed' if t<P[1] else 'open',mouth='talk' if t<P[1] else 'smile',brow=-1,look=(0,-1),L=(-14,60),R=(14,60),al=-1.5,ar=-1.6); dust(t,60,(1,.95,.7),.9*q)
def s33(t,d,P):
  if t<P[1]: under(t,.2); luz(1000,t,.7,900); bigfish(900,580,1.1,1,t,0,glowin=.8,inside=lambda:jon(-60,105,.5,1,t,pose='kneel',eyes='closed',L=(75,20),R=(92,16),al=-1.1,ar=-1.1)); bubbles(t,0,W,24)
  else:
    u=t-P[1]; playa('alba',t); sun(300,400,80,.8)
    c.save(); c.new_path(); c.rectangle(-100,-100,2200,860); c.clip(); bigfish(420,690,.9,1,t,.9*(1-ease((u-.9)*1.5)),eye=True); c.restore(); waves(t,770,8,hx('57B3CE'),.7,2) if 0 else None
    blob([(-80,800),(300,742),(800,772),(1300,730),(2000,760),(2000,1300),(-80,1300)],hx('EBCF92')); line([(-80,800),(300,742),(800,772),(1300,730),(2000,760)],16,(1,1,1,.85))
    q=out(u/.9); lib.SOMBRA=q>=1; jon(960+420*q,760+130*q-220*sin(pi*q),1.3,1 if q<1 else 0,t,pose='sit',rot=(1-q)*1.5,eyes='wide',mouth='o' if u<2 else 'smile',brow=-1,L=(-90,110),R=(90,110)); lib.SOMBRA=True; splash(960,760,u-.1,1)
def s34(t,d,P):
  playa('alba',t); luz(960,t,.65,600); jon(960,G+80,1.55,0,t,look=(0,-1),eyes='open',mouth='flat' if t<P[2] else 'smile',pose='kneel' if t<P[1] else 'stand',L=(-90,40),R=(90,40),al=2.6,ar=.5); dust(t,50,(1,.95,.7),.8)
  if t>P[2]: label('OTRA OPORTUNIDAD',960,150,130,(t-P[2]-1.5)*3,GOLD)
  elif t>P[1]: label('NÍNIVE',1470,330,150,(t-P[1]-.8)*3)
  else: label('SEGUNDA VEZ',1440,330,110,(t-1.2)*3)
@cam(1.0,1.03,-60,0)
def s35(t,d,P): desert('tarde',t); sun(1540,420,90,.8); tree(260,G-20,1.2,True,t); tree(1700,G-30,1.,True,t); camel(560+t*50,G+10,.85,1,t); jon(1100+t*60,G+80,1.45,1,t,pose='walk',mouth='flat',R=(80,40),hr=False,item=lambda:(line([(0,-90),(0,220)],20),line([(0,-90),(0,220)],9,BROWN)))
def s36(t,d,P):
  if t<P[1]: u=t/P[1]; q=(u*3)%1; sky('dia' if .15<q<.8 else 'tarde',t); sun(200+1520*q,520-360*sin(pi*q),80); hills(600,hx('C79A63'),50,3); nineveh(G-40,.85,t); ground(hx('DDB470'),G-30); label('DÍA '+str(min(3,int(u*3)+1)),960,190,170,1,GOLD)
  else: u=t-P[1]; calle(t); crowd(G+0,8,120,1800,.72,t,12,eyes='wide',mouth='o'); jon(960,G+100,1.5,0,t,mouth='yell' if (t*2)%1<.7 else 'talk',look=(sin(t*1.5),0),L=(-150,-60),R=(150,-60),al=-2.4,ar=-.7,eyes='open')
def s37(t,d,P):
  if t<P[1]: calle(t,'tarde'); dark(.25); jon(620,G+220,2.1,1,t,mouth='yell',look=(0,0),R=(120,-60),ar=-1.2,L=(-70,90)); text('40',1380,400,430,GOLD,24,0,back((t-.3)*3)); label('DÍAS',1380,690,160,(t-.7)*3)
  else: sky('tormenta',t); nineveh(G-40,1.05,t,hx('8A7466')); ground(hx('7A6654'),G-30); clouds(t,120,9,(.14,.14,.2,.95),4,50,2.); dark(.25); q=(t-P[1])%1.8; bolt(1300,y1=420,a=1-q*4,seed=5) if q<.22 else None
def s38(t,d,P):
  calle(t)
  if t<P[1]: crowd(G+10,8,130,1800,.95,t,21,0,eyes='wide',mouth='flat'); crowd(G+130,6,230,1700,1.15,t,22,0,eyes='wide',mouth='flat')
  else: glow(960,300,900,(1,.9,.6),.5); crowd(G+10,8,130,1800,.95,t,21,0,eyes='closed',mouth='sad',pose='kneel',L=(-12,30),R=(12,30)); crowd(G+130,6,230,1700,1.15,t,22,0,eyes='closed',mouth='sad',pose='kneel',L=(-12,30),R=(12,30)); label('LE CREYERON',960,190,170,(t-P[1])*3,GOLD)
def saco_gente(y,n,x0,x1,k,t,seed,pose='sit'):
  R=random.Random(seed)
  for i in range(n): b=R.choice([None,'corta','larga',None]); per(x0+(x1-x0)*i/max(1,n-1),y+R.uniform(-8,10),k*R.uniform(.94,1.06),0,t+i,pose,mix(SAC,WHT,R.uniform(0,.14)),hx('5A4632'),None,None,R.choice([SK,SK2,SK3]),hx(R.choice(['2A1A16','4A2E20','6B6068'])),b,None,False,None if b or R.random()<.4 else 'capucha',mix(SAC,WHT,.25),R.choice(['closed','half']),'sad',None,-1,(-14,50),(14,50))
def s39(t,d,P):
  if t<P[1]: calle(t,'tarde'); saco_gente(G-10,8,150,1780,.95,t,3); saco_gente(G+120,6,280,1650,1.2,t,4); ell(960,G+90,70,16,hx('4A2E22'),6); ell(960,G+80,70,16,hx('B9683E'),6)
  else:
    u=t-P[1]; calle(t,'tarde'); dark(.15); rich=u<1.5
    per(640,G+110,1.6,0,t,robe=hx('7A2A55') if rich else SAC,sash=GOLD if rich else hx('5A4632'),stripe=GOLD if rich else None,head='turbante' if rich else None,hcol=hx('F0E6D0'),hair=hx('2A1A16'),beard='larga',mouth='sad',brow=-1,eyes='open' if rich else 'closed',L=(-14,60),R=(14,60)); per(1280,G+110,1.5,0,t,robe=SAC,sash=hx('5A4632'),hair=hx('6B6068'),beard='corta',sk=SK3,mouth='sad',brow=-1,eyes='closed',L=(-14,60),R=(14,60)); label('TODOS IGUALES',960,170,140,(u-1.7)*3,GOLD)
def sala(t):
  col=hx('3E7A86'); c.set_source_rgb(*col); c.paint(); bricks(col,4,190,95,G); rr(-60,120,W+120,60,0,hx('C9923A'),7); [poly([(x,180),(x+60,180),(x+30,230)],GOLD,5) for x in range(-20,1960,90)]; [column(x,60,G-40,100,hx('D9B27C')) for x in(130,1790)]; c.new_path(); c.rectangle(-60,G-50,W+120,H); fs(hx('7A5A48'),7); torch(420,420,t); torch(1500,420,t)
def s40(t,d,P):
  sala(t)
  if t<P[1]: 
    throne(960,G,1.15); q=clamp((t-.9)/1.0); (rey(960,G+10,1.35,0,t,pose='sit',eyes='wide',mouth='o',brow=-1,L=(-105,100),R=(105,100)) if t<.9 else rey(960,G+40+40*q,1.45,0,t,mouth='sad',brow=-1.2,eyes='closed' if t>2.2 else 'open',cape=None if t>2.1 else hx('7A2A55'),head='corona' if t<2.9 else None,L=(-60,40),R=(60,40)))
    if t>2.1: w=ease((t-2.1)*2); blob([(1180,G+110),(1230,G+60-60*(1-w)),(1360,G+40-120*(1-w)),(1480,G+70),(1530,G+112)],hx('7A2A55')); line([(1240,G+84),(1360,G+64),(1470,G+90)],6,hx('5A1C40'))
    if t>2.9: 
      with T(700,G+110,1): poly([(-60,0),(-70,-62),(-36,-34),(0,-78),(36,-34),(70,-62),(60,0)],GOLD); rr(-63,-12,126,22,6,hx('D9921E'),6)
  else: dark(.3); throne(1500,G-20,.95); blob([(430,G+110),(560,G+20),(800,G-50),(1080,G-40),(1300,G+30),(1420,G+112)],hx('8A8590'),8); [ell(600+i*90,G+50+(i%3)*18,18,8,hx('6A6470'),0) for i in range(8)]; reysaco(940,G+30,1.6,0,t,pose='sit',eyes='closed',mouth='sad',brow=-1.3,L=(-20,90),R=(20,90),tilt=.06); spot(940,560,1100,.5); dust(t,40,(.8,.8,.85),.6)
def s41(t,d,P):
  if t<P[1]: 
    calle(t,'tarde'); u=t; soldado(430,G+90,1.4,1,t,item=None if u>1.2 else lambda:spear(0,360),R=(100,70),eyes='half',mouth='sad',brow=-1); soldado(1500,G+90,1.4,-1,t,item=None if u>1.9 else lambda:spear(0,360),R=(40,60),L=(-90,80),eyes='half',mouth='sad',brow=-1)
    for i,(x,r) in enumerate(((820,1.2),(900,1.75),(1000,1.35),(1100,1.9))[:2+(u>1.2)+(u>1.9)]):
      with T(x,G+60,1,r=r): spear(0,420)
    ell(960,G+50,90,80,hx('B9A06A'),8); ell(960,G+50,30,28,GOLD,6)
  else: sala(t); dark(.35); luz(960,t,.45); reysaco(960,G+200,2.1,0,t,mouth='talk',brow=-1.2,look=(0,-1),L=(-130,20),R=(130,20),al=2.6,ar=.5)
def s42(t,d,P):
  if t<P[1]: sky('tormenta',t); nineveh(G-40,1.,t); q=ease(t/2); halo(960,120,500*q,t); luz(960,t,.8*q,1100); ground(hx('B9925E'),G-30); saco_gente(G+90,9,160,1760,.75,t,6,'kneel')
  else: sky('dia',t); glow(960,200,1100,(1,.9,.6),.6); nineveh(G-40,1.05,t); ground(hx('DDB470'),G-30); crowd(G+70,9,140,1780,.8,t,31,0,eyes='happy',mouth='smile',L=(-90,-130),R=(90,-130)); [dove(300+i*330+t*120,230+70*(i%2),.8,1,t+i) for i in range(4)]
def s43(t,d,P):
  if t<P[1]: calle(t); crowd(G+20,8,130,1800,.95,t,33,0,eyes='happy',mouth='smile',L=(-90,-120),R=(90,-120)); text('FIN',960,260,330,GOLD,24,0,back((t-.9)*3)); 
  elif t<P[2]: cerro('dia',t,.55,1450); jon(660,G+150,1.85,0,t,eyes='half',mouth='sad',brow=1.5,look=(0,0),L=(40,70),R=(-40,70)); text('¿FIN?',1380,190,150,WHT,16,-.06,1)
  else: u=t-P[2]; c.set_source_rgb(*hx('5A1418')); c.paint(); [poly([(960,520),(960+1500*cos(i*pi/9+u*.2),520+1500*sin(i*pi/9+u*.2)),(960+1500*cos(i*pi/9+.17+u*.2),520+1500*sin(i*pi/9+.17+u*.2))],hx('8E211C'),0) for i in range(18)]; jon(960+5*sin(t*40),G+330,2.9,0,t,eyes='open',mouth='sad',brow=2.2,look=(0,0),L=(-60,60),R=(60,60),hl=False,hr=False)
def s44(t,d,P):
  if t<P[1]: c.set_source_rgb(*hx('231A33')); c.paint(); glow(960,480,1000,(1,.75,.35),.6); q=ease((t-.2)*1.6); scroll(960,520,1.9,0,int(7*q)); [ell(960+s*260*q,560+300*q*q,70,44,RED,8,s*.8*q) for s in(-1,1)] if q<1 else None; label('EL SECRETO',960,140,140,(t-.5)*3,GOLD)
  elif t<P[2]: cerro('tarde',t,.5,1500); luz(760,t,.5,600); jon(760,G+120,1.75,0,t,mouth='yell' if (t*2)%1<.6 else 'talk',brow=1.2,look=(0,-1),L=(-130,-40),R=(130,-40),al=-2.4,ar=-.7)
  else: calle(t); halo(1260,420,500,t); per(1180,G+90,1.3,1,t,robe=hx('5E8E8A'),head='capucha',hcol=BEIGE,eyes='happy',mouth='smile',R=(90,50)); per(1440,G+90,1.35,-1,t,robe=hx('A8553F'),hair=hx('2A1A16'),beard='larga',sk=SK2,eyes='happy',mouth='smile',L=(-90,50)); per(1310,G+110,.8,0,t,robe=hx('C7A05A'),hair=hx('2A1A16'),eyes='happy',mouth='smile',L=(-70,-120),R=(70,-120)); jon(430,G+130,1.65,-1,t,eyes='half',mouth='sad',brow=1.4,look=(.8,0),L=(40,70),R=(-40,70))
def s45(t,d,P):
  if t<P[1]: sky('tarde',t); nineveh(G-60,.8,t); ground(hx('C98F5A'),G-40); [soldado(x,G+50,1.15,0,t,eyes='half',brow=1,look=(0,0)) for x in(330,660,1260,1590)]; label('¿MIEDO?',960,200,190,(t-.4)*3); cross(960,560,2.0*back((t-1.7)*3))
  else: u=t-P[1]; calle(t); crowd(G-10,7,760,1840,.85,t,36,0,eyes='happy',mouth='smile',L=(-80,-110),R=(80,-110)); glow(1300,420,700,(1,.9,.6),.5); dark(.0); c.set_source_rgba(.05,.04,.14,.5); c.new_path(); c.rectangle(-60,-60,690,1300); c.fill(); jon(330,G+190,2.0,-1,t,eyes='half',mouth='sad',brow=1.5,look=(.9,0),L=(40,70),R=(-40,70)); label('PERDONADOS',1260,180,140,(u-1.5)*3,GOLD)
def s46(t,d,P):
  cerro('dia',t,.5,1480); sun(960,150,90,.9); y=G+60
  if t<P[1]: jon(620,y+20,1.5,1,t,pose='sit',eyes='half',mouth='sad',brow=1,look=(1,-.1),L=(-40,100),R=(80,90)); [line([(540+i*80,300),(530+i*80,360)],9,hx('BFE3F2')) for i in range(0)]
  else:
    g=ease((t-P[1]-.3)/2.0); h=t>P[2]; gourd(400,y,1.18,g,t); c.save(); c.set_source_rgba(0,0,.1,.18*g); ell(680,y+20,260,30,(0,0,.1,.25*g),0); c.restore(); jon(700,y+30,1.15 if 1 else 1,1,t,pose='sit',eyes='happy' if h else 'wide',mouth='smile' if h else 'o',look=(-.2,-1),L=(-70,100) if not h else (-100,-60),R=(80,90) if not h else (100,-60),al=1.2 if not h else -2.2,ar=1.2 if not h else -.9)
def s47(t,d,P):
  if t<P[1]:
    q=ease((t-1.9)/1.2); sky('alba',t); sun(1500,560,80,.7); hills(740,hx('B9775A'),50,4); ground(hx('D9A56A'),G-60); gourd(760,G+40,1.75,1,t,q*.9); worm(560+60*min(t,1.9),G+52,1.7,t)
  elif t<P[2]: cerro('oro',t,.5,1480); sun(900,190,130,1); glow(900,190,1100,(1,.6,.2),.6); gourd(330,G+40,1.1,1,t,1); wind(t,18,250,900,.7,1100,(1,.9,.65)); jon(840,G+80,1.5,1,t,pose='sit',eyes='half',mouth='o',brow=-1.3,look=(0,-.5),L=(-60,110),R=(50,-50),ar=-1.9); [ell(900+i*26-20,G-360+((t*130+i*70)%150),8,12,hx('BFE3F2'),4) for i in range(2)]
  else: cerro('oro',t,.5,1480); gourd(330,G+40,1.1,1,t,1); glow(960,200,1200,(1,.5,.2),.5); jon(960,G+190,2.0,0,t,eyes='open',mouth='yell',brow=2.2,look=(0,-.3),L=(-110,30),R=(110,30),hl=False,hr=False)
def s48(t,d,P):
  if t<P[1]: cerro('tarde',t,.5,1480); luz(760,t,.8,700); gourd(260,G+40,1.0,1,t,1); jon(760,G+80,1.5,0,t,pose='sit',look=(0,-1),mouth='flat',brow=-.8,L=(-60,110),R=(60,110)); dust(t,60,(1,.95,.7),.8)
  else:
    u=t-P[1]; n=u>2.9; sky('noche' if n else 'tarde',t); moon(1500,220,70) if n else None; hills(740,hx('3A3A60') if n else hx('B9775A'),50,4); ground(hx('5A5570') if n else hx('D9A56A'),G-60)
    if n: gourd(620,G+40,1.55,ease((u-3.0)/1.6),t); label('UNA NOCHE',1380,470,130,(u-3.5)*3,GOLD)
    else: jon(1180,G+110,1.6,-1,t,pose='kneel',mouth='sad',brow=-1.2,look=(-.9,.4),L=(-120,70),R=(-60,90),al=2.6); gourd(440,G+50,1.35,1,t,1)
def s49(t,d,P):
  if t<P[1]: cerro('tarde',t,.72,1120); halo(1120,200,520,t); luz(1120,t,.7,1100); jon(330,G+110,1.5,1,t,look=(1,-.5),mouth='flat',brow=-.7); dust(t,60,(1,.95,.7),.9)
  elif t<P[2]:
    calle(t); [crowd(y,n,90,1830,k,t,se,0,eyes='open',mouth='smile') for y,n,k,se in((G-50,12,.6,41),(G+20,10,.78,42))]; [per(x,G+120,.72,0,t+i,robe=hx(('C7A05A','6F93B0','A86F6F','7A8F4E','B98A3E','5E8E8A')[i]),hair=hx('2A1A16'),sk=(SK,SK2,SK3)[i%3],eyes='happy',mouth='smile',L=(-80,-100) if i%2 else (-50,110),R=(80,-100) if i%2 else (50,110)) for i,x in enumerate((240,530,820,1110,1400,1690))]
    label('+120.000',960,200,230,(t-P[1]-.9)*3,GOLD)
  else: calle(t); camel(430,G+70,1.15,1,t,False); [sheep(x,G+y,k,f,t+x) for x,y,k,f in((1000,50,1.3,1),(1330,90,1.4,-1),(1640,40,1.2,-1))]; [dove(800+i*260,300+60*(i%2),.8,1,t+i) for i in range(3)]; glow(960,200,900,(1,.9,.6),.4)
@cam(1.0,1.1)
def s50(t,d,P):
  if t<P[1]: sky('oro',t,False); dark(.12); scroll(960,500,2.2,0,0); text('?',960,500,430,hx('B8322C'),18,.05,back((t-1.6)*3) if t<2.6 else 1+.03*sin(t*4)); 
  else: sky('tarde',t); hills(700,hx('6A3F5A'),70,4); sun(1240,600,110,.9); hills(790,hx('4A2A48'),40,6); ground(hx('36203A'),G-20); jon(700,G+50,1.3,1,t,pose='sit',look=(1,-.2),mouth='flat',L=(-30,100),R=(90,90)); [ell(930+i*80,400,24,24,WHT,8) for i in range(3) if t-P[1]>.4+i*.5]
def hoy(x,y,k,f,t,col='56607A',**a): per(x,y,k,f,t,**{**dict(robe=hx(col),sash=None,hair=hx('2A1A16')),**a})
def s51(t,d,P):
  if t<P[1]: room(t,'tarde',1350); hoy(720,G+110,1.55,0,t,pose='sit',look=(0,0),mouth='flat',L=(-30,70),R=(30,70)); duda(720,200,(t-.5)*3,220)
  elif t<P[2]: sky('alba',t); sun(1420,600,120,1); hills(760,hx('B9775A'),40,4); ground(hx('C98F5A'),G-50); glow(900,500,700,(1,.9,.6),.4); hoy(640,G+80,1.45,1,t,pose='kneel',mouth='smile',look=(1,-.7),R=(150,-50),L=(-40,90),ar=-.3); hoy(1160,G+80,1.55,-1,t,'3F7F6E',hair=hx('6B4A32'),beard='corta',mouth='smile',look=(-1,.4),L=(-170,70),R=(50,110),al=2.9)
  else: u=t-P[2]; room(t,'dia',1000); glow(1330,480,560,(1,.9,.6),.55); hoy(1220,G+90,1.4,1,t,'3F7F6E',hair=hx('6B4A32'),eyes='happy',mouth='smile',R=(100,40),L=(40,60)); hoy(1470,G+90,1.4,-1,t,'B98A3E',beard='corta',eyes='happy',mouth='smile',L=(-100,50),R=(-40,70)); q=u>3.0; c.set_source_rgba(.05,.04,.14,.35*(1-ease((u-3)*1.5))); c.new_path(); c.rectangle(-60,-60,760,1300); c.fill(); hoy(430,G+120,1.55,1,t,eyes='open',mouth='smile' if q else 'sad',brow=-.4 if q else .6,look=(1,0),L=(-50,110),R=(50,110))
def s52(t,d,P):
  c.save(); c.new_path(); c.rectangle(0,-60,956,1300); c.clip(); cerro('tarde',t,.3,720); jon(430,G+80,1.55,-1,t,pose='sit',eyes='half',mouth='sad',brow=1.4,look=(-.8,.3),L=(-60,100),R=(-10,70)); c.restore()
  c.save(); c.new_path(); c.rectangle(964,-60,956,1300); c.clip(); c.translate(480,0); sky('dia',t); nineveh(G-60,1.25,t); ground(hx('DDB470'),G-40); jon(960,G+70,1.3,1,t,pose='walk',mouth='smile',look=(0,0),R=(110,-70),ar=-1.1,L=(-40,100)); c.restore(); line([(960,-60),(960,1200)],16)
  label('¿ENFADADO?',480,150,120,(t-P[1])*3,hx('FF9A7A')); label('¿ENTRÓ?',1440,150,130,(t-P[1]-1.3)*3,GOLD)
  if t>P[2]: bubble(960,330,700,210,back((t-P[2])*3),['¿Y TÚ?'],140,(60,90))
@cam(1.0,1.06)
def s53(t,d,P):
  sky('alba',t); sun(960,560,120,.9); waves(t,640,10,hx('5FA6BE'),.7,1); bigfish(1480,800,.62,-1,t,.0); waves(t,830,12,hx('3E8CB0'),.8,2); blob([(-80,860),(300,830),(760,870),(980,960),(1100,1300),(-80,1300)],hx('EBCF92')); jon(320,G+70,1.45,1,t,mouth='smile',R=(110,-50+14*sin(t*6)),ar=-1.2); s=back((t-1.0)*2.5)*(1+.03*sin(t*5))
  if s>0:
    with T(960,300,s): rr(-390,-90,780,180,46,hx('D9302A'),10); text('SUSCRÍBETE',0,0,130,WHT,0)
  label('UNA HISTORIA CADA DÍA',1010,450,62,(t-1.8)*2.5)
SC=[globals()[f's{i}'] for i in range(1,54)]
def miniatura():
  t=1.0; under(t,.25); glow(760,420,1000,(.6,.95,1),.6); bigfish(640,640,1.5,1,t,1.,hx('2F5F94')); hundido(1560,1000,1.35,t,rot=.12,eyes='wide',mouth='yell',brow=-1.3,look=(-1,0)); bubbles(t,1150,1900,14)
  text('¿DE QUIÉN HUÍA?',960,145,188,hx('FFD23A'),24,maxw=1780)
