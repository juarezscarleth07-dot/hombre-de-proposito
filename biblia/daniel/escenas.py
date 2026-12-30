from lib import *
import lib
def cam(*a,fade=.18):
  def d(f): f.cam=a if a else None; f.fade=fade; return f
  return d
KEY=set('daniel leones foso dios vivo envidia fe trampa firmó rey ventana rodillas jerusalén ángel darío solo ochenta silencio babilonia biblia confiado suscríbete amanezca valiente'.split())
WHB=hx('F2EEE6'); BL=hx('3F78B8')
def dan(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=BL,sash=hx('E6D3A8'),hair=WHB,bcol=WHB,beard='larga',old=True,stripe=hx('E6D3A8')); o.update(a); per(x,y,k,f,t,**o)
def joven(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=BL,sash=hx('E6D3A8'),hair=hx('2E1B16'),stripe=hx('E6D3A8')); o.update(a); per(x,y,k,f,t,**o)
def dar(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('6B3FA0'),sash=GOLD,cape=RED,head='corona',hair=hx('2A1A16'),beard='corta',stripe=GOLD); o.update(a); per(x,y,k,f,t,**o)
def e1(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('4F7A3E'),sash=hx('D9921E'),head='turbante',hcol=hx('E8C25A'),hair=hx('1F1412'),beard='corta',sk=SK2); o.update(a); per(x,y,k,f,t,**o)
def e2(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('A23B2E'),sash=hx('2A1A16'),head='turbante',hcol=hx('F0E6D0'),hair=hx('4A2E20'),beard='larga',sk=SK); o.update(a); per(x,y,k,f,t,**o)
def e3(x,y,k=1,f=1,t=0,**a):
  o=dict(robe=hx('B9772E'),sash=RED,head='turbante',hcol=hx('6F93B0'),hair=hx('1F1412'),sk=SK3); o.update(a); per(x,y,k,f,t,**o)
def ojos(L,t):
  for i,(x,y,r) in enumerate(L):
    if (t+i*1.3)%4<.15: continue
    glow(x,y,r*7,(1,.8,.2),.35)
    for q in(-1,1): ell(x+q*r*1.7,y,r,r*.8,hx('FFD84A'),0); ell(x+q*r*1.7,y,r*.28,r*.7,K,0)
def exterior(m,t):
  sky(m,t,m!='noche'); hills(700,mix(hx('B98A55'),hx('1C2350'),{'noche':.7,'alba':.3,'tarde':.3}.get(m,0)),80,5); ground(mix(hx('D9B26A'),hx('1C2350'),{'noche':.65,'alba':.2,'tarde':.2}.get(m,0)),G-90)
def boca(x=1060,y=850): ell(x,y,300,86,hx('6E6673'),9); ell(x,y,235,60,hx('0E0B14'),7)
@cam(1.0,1.12,0,20,fade=.5)
def s1(t,d,P):
  if t<P[1]: exterior('noche',t); moon(420,190); boulder(1060,700+(1-back(t*1.6))*-500,230,seal=1); dust(t,30,(.8,.85,1),.3); spot(1060,700,900,.55)
  else: cave(t,False); ojos([(420,560,15),(760,680,19),(1240,600,16),(1560,700,20),(980,470,11)],t); dark(.55); ojos([(420,560,15),(760,680,19),(1240,600,16),(1560,700,20),(980,470,11)],t)
@cam(1.15,1.0)
def s2(t,d,P): cave(t,True,(.6,.7,1),.5); dan(960,G+20,1.25,0,t,look=(0,-1),L=(-40,110),R=(40,110),mouth='flat'); dust(t,40,(.8,.9,1),.5,x0=700,x1=1220); spot(960,560,760,.8); ojos([(300,650,16),(1620,640,18)],t)
def s3(t,d,P):
  if t<P[1]: palace(t,True); dark(.35); throne(960,G,1); dar(960,G+6,1.12,0,t,pose='sit',eyes='wide',mouth='sad',look=(sin(t),.3),brow=-1,L=(-90,110),R=(90,110)); glow(340,400,400,(1,.6,.2),.4)
  else: u=t-P[1]; exterior('alba',t); hills(660,hx('8A5A5A'),40,9); dar(260+u*330,G+30,1.15,1,t,pose='run',eyes='wide',mouth='o',brow=-1,L=(70,60),R=(-60,70)); [line([(200+u*330-i*40,G-40-i*70),(100+u*330-i*40,G-40-i*70)],7,WHT) for i in range(4)]
@cam(1.0,1.2)
def s4(t,d,P): c.set_source_rgb(*hx('08070F')); c.paint(); glow(960,440,700,(1,.7,.3),.35); text('¿SIGUE VIVO?',960,460,210,GOLD,18,0,.85+.15*out(t*2)); dust(t,40,(1,.8,.5),.6)
@cam(1.1,1.0,fade=.5)
def s5(t,d,P):
  sky('tarde',t); city(G-10,'babilonia',1,1.05); dark(.25); q=out(t*1.2)
  text('DANIEL',960,330-(1-q)*60,250,GOLD,20,0,q); text('EN EL FOSO DE LOS LEONES',960,530,104,WHT,14,0,out((t-.5)*1.4))
  if t>P[1]: 
    with T(960,720,back((t-P[1])*3)): rr(-230,-52,460,104,20,hx('F3E3B8')); text('DANIEL 6',0,0,70,hx('6B2A20'),0)
  lion(300,G+30,.75,1,t); lion(1620,G+30,.75,-1,t)
def s6(t,d,P):
  if t<P[1]: sky('oro',t,False); [line([(960+900*cos(i*.7+t*.5)*(q/9),520+420*sin(i*.7+t*.5)*(q/9)) for q in range(2,10)],5,(1,1,1,.4)) for i in range(9)]; scroll(960,520,1.7,.05*sin(t),6,title='MUCHOS AÑOS ANTES')
  else:
    u=t-P[1]; sky('fuego',t,False); city(G-30,'jerusalen',3,1.05); [glow(x,560,300,(1,.45,.15),.35+.15*sin(t*7+x)) for x in(300,980,1600)]
    for x,k in((330,1.2),(1000,1.5),(1560,1.2)): fire(x,G-250,k,t)
    clouds(t,170,8,(.12,.08,.1,.75),5,40,1.6); ground(hx('7A4A35'),G); joven(960,G+110,1.0,0,t,eyes='wide',mouth='sad',brow=-1.2,look=(0,-.5)); dust(t,60,(1,.6,.2),.8,v=40)
@cam(1.0,1.04,-60,0)
def s7(t,d,P):
  desert('tarde',t); city(690,'jerusalen',3,.42); 
  for i,(x,ff) in enumerate(((1530,0),(1290,1),(1040,2),(800,3))):
    if i==2: joven(x,G+50,.95,1,t,pose='walk',eyes='open',mouth='sad',look=(-1,-.2),brow=-1,L=(-20,105),R=(30,105),tilt=-.05)
    else: per(x,G+50,.95,1,t+i,pose='walk',robe=hx(('8A6A4A','7B5A8C','','A86F6F')[i]),hair=hx('2A1A16'),beard=('corta',None,None,'larga')[i],mouth='sad',eyes='half',L=(-20,105),R=(30,105))
  line([(1500,G-90),(1300,G-70),(1040,G-90),(800,G-70)],9,hx('6A5A4A')); per(480,G+60,1.05,1,t,pose='walk',robe=hx('5A5F6B'),head='casco',hair=hx('1F1412'),beard='corta',R=(80,30),item=lambda:(line([(0,90),(0,-260)],16),line([(0,90),(0,-260)],7,BROWN),poly([(-16,-250),(0,-310),(16,-250)],hx('C9CED6'))))
def s8(t,d,P):
  sky('dia' if t<P[1] else 'tarde',t); city(G-20,'babilonia',2,1.0); ground(hx('D9B26A'),G)
  if t<P[1]: 
    q=t/P[1]; [joven(500,G+80,1.1,1,t,pose='walk'),per(960,G+80,1.1,1,t,pose='walk',robe=BL,sash=BEIGE,hair=hx('2E1B16'),beard='corta',stripe=BEIGE) if q>.4 else 0,dan(1420,G+80,1.1,1,t,pose='walk') if q>.75 else 0]
  elif t<P[2]:
    u=(t-P[1])/max(.1,P[2]-P[1])
    for i in range(3): 
      x=460+i*500; per(x,G+60,1.1,0,t,robe=hx(('A23B2E','2F7A6B','B9772E')[i]),cape=hx('5A2A3A'),head='corona',hair=hx('2A1A16'),beard=('larga','corta','larga')[i]); 
      if u>.2+i*.25: cross(x,G-170,.8*back((u-.2-i*.25)*6))
  else: rr(880,G-90,420,34,8,BROWN); [rr(q,G-60,24,150,4,BROWN) for q in(910,1240)]; scroll(1090,G-130,.55,pi/2,4); dan(720,G+80,1.25,1,t,R=(150,70),item=lambda:line([(0,10),(26,-60)],9,WHT),mouth='smile',look=(1,.6)); glow(1000,300,600,(1,.85,.5),.35)
def s9(t,d,P):
  if t<P[1]: sky('tormenta',t); dy=ease(t/2.2)*150; city(G-10+dy,'babilonia',2,1.0); ground(hx('8A6A4A'),G); clouds(t,G-60,9,(.6,.5,.42,.8),8,60,1.3)
  else: u=t-P[1]; palace(t); throne(960,G,1.15); dar(960,G+6,1.3,0,t,pose='sit',mouth='flat',L=(-105,100),R=(105,100)); [beam(960,-20,200,G,900,(1,.9,.6),.4)]; label('DARÍO',960,170,150,(u-.8)*3,GOLD)
@cam(1.0,1.16,0,40)
def s10(t,d,P):
  room(t,'dia',1420); beam(1420,180,340,G+80,900,(1,.92,.65),.4,-500); dan(760,G+90,1.6,1,t,mouth='smile',R=(70,40),L=(-55,120),item=lambda:(line([(0,-60),(0,250)],20),line([(0,-60),(0,250)],9,BROWN)),hr=False)
  if t>P[1]: label('¿+80 AÑOS?',1330,760,110,(t-P[1]-2.6)*3,GOLD,-.04)
def s11(t,d,P):
  palace(t)
  if t<P[1]: crowd(G-10,13,80,1840,.62,t,5); crowd(G+70,12,130,1790,.7,t,9); label('120 GOBERNADORES',960,250,130,(t-.8)*3)
  else:
    e1(480,G+60,1.25,0,t,look=(0,0)); e2(1440,G+60,1.25,0,t,look=(0,0)); dan(960,G+60,1.35,0,t,mouth='smile' if t>P[2] else 'flat',look=(0,0))
    if t<P[2]: [label(str(i+1),x,250,150,(t-P[1]-i*.35)*4,GOLD) for i,x in enumerate((480,960,1440))]
    else: halo(960,G-280,260,t); dan(960,G+60,1.35,0,t,mouth='smile',look=(0,0)); label('DANIEL',960,170,140,(t-P[2])*3,GOLD)
def s12(t,d,P):
  palace(t); throne(1400,G,1.05); dar(1240,G+50,1.25,-1,t,mouth='talk',eyes='open',L=(-150,30),R=(60,110)); dan(720,G+60,1.2,1,t,mouth='smile',look=(1,-.1),L=(-30,110),R=(30,110),tilt=.05)
  bubble(1000,210,560,170,back((t-1.6)*3),['TODO EL REINO'],70,(120,90),hx('6B3FA0'))
def s13(t,d,P):
  palace(t); dan(1500,G-20,.85,-1,t,mouth='smile')
  g=ease((t-P[1]+.4)*1.5); dark(.35*g,(.05,.18,.05)); glow(560,500,700*g,(.4,.9,.3),.3)
  e1(420,G+90,1.5,1,t,eyes='half',mouth='sad',brow=1,L=(-60,120),R=(40,90)); e2(780,G+90,1.45,1,t,eyes='half',mouth='flat',brow=1.2,L=(-40,90),R=(50,110)); label('ENVIDIA',1230,250,200,(t-P[1])*3,hx('9BE36B'),-.04)
def s14(t,d,P):
  c.set_source_rgb(*hx('8A5F3C')); c.paint(); bricks(hx('8A5F3C'),4,190,95); torch(150,300,t); torch(1770,300,t)
  for i in range(18): 
    R=random.Random(i); x=300+(i%9)*165; y=300+(i//9)*180; rr(x-60,y-24,120,48,20,mix(hx('F3E3B8'),BROWN,R.random()*.3)); ell(x+58,y,12,22,hx('D9BB7A'))
  rr(-60,400,W+120,16,2,BROWN); rr(-60,580,W+120,16,2,BROWN); rr(200,G-120,1520,60,8,BROWN); 
  for i in range(7): scroll(380+i*200,G-170,.42,.4*sin(i*2),4)
  e1(520,G+130,1.35,1,t,eyes='wide',mouth='o',look=(.5,.9),R=(90,10+20*sin(t*5)),L=(-20,50),item=lambda:scroll(30,-20,.45,.1,5)); e3(980,G+130,1.35,0,t,eyes='wide',mouth='talk',look=(sin(t*3),.8),L=(-110,-10+20*sin(t*6)),R=(110,-10+20*cos(t*6))); e2(1440,G+130,1.35,-1,t,eyes='half',brow=1,look=(-.5,.8),L=(-90,20),R=(40,60))
def s15(t,d,P):
  if t<P[1]: sky('oro',t,False); scroll(960,480,2.3,0,6); per(500,G+170,1.3,1,t,robe=hx('4F7A3E'),head='turbante',hcol=hx('E8C25A'),beard='corta',hair=hx('1F1412'),sk=SK2,eyes='wide',mouth='o',R=(150,-60),item=lambda:(ell(0,-50,60,60,(.8,.95,1,.5),12),line([(0,8),(0,60)],16))); 
  else:
    sky('oro',t,False); 
    for i,(s,q) in enumerate((('ROBO',P[1]+.4),('MENTIRA',P[1]+1.4),('DESCUIDO',P[1]+2.6))):
      x=400+i*560; rr(x-220,300,440,330,30,hx('F3E3B8'),9); text(s,x,400,84,hx('6B2A20'),0,maxw=390); cross(x,530,.8*back((t-q)*4))
def s16(t,d,P):
  c.set_source_rgb(*hx('2A2030')); c.paint(); bricks(hx('2A2030'),4,190,95,G); ground(hx('3A2A38'),G-40,marks=False); rr(700,G-150,520,44,10,BROWN); [rr(q,G-110,26,150,4,BROWN) for q in(740,1150)]; torch(960,G-270,t,.8)
  e2(600,G+80,1.35,1,t,mouth='talk' if t<P[1] else 'flat',eyes='half',brow=1.2,R=(120,40)); e3(1320,G+80,1.35,-1,t,eyes='half',brow=1,L=(-100,50)); e1(960,G+150,1.3,0,t,eyes='half',brow=1.3,mouth='talk' if t>P[1] else 'flat',L=(-50,60),R=(50,60),look=(0,0)); glow(960,G-300,700,(1,.55,.2),.45); spot(960,560,980,.7)
  if t>P[1]: label('SU FE',960,200,200,(t-P[1]-2.6)*3,GOLD)
@cam(1.0,1.15)
def s17(t,d,P): c.set_source_rgb(*hx('14101C')); c.paint(); glow(960,560,800,(1,.5,.2),.4); scroll(960,560,1.8,-.03,6,title='LEY'); a=.35+.25*(1-out(t*1.5)); [line([(960+s*(700-430*out(t*1.4)),1000-i*150),(960+s*(860-430*out(t*1.4)),940-i*150),(960+s*(700-430*out(t*1.4)),880-i*150)],30,hx('9AA0AC')) for s in(-1,1) for i in range(6)]; e1(260,G+160,1.2,1,t,eyes='half',brow=1.4,mouth='smile'); e2(1660,G+160,1.2,-1,t,eyes='half',brow=1.4,mouth='smile')
def s18(t,d,P):
  palace(t); throne(1450,G,1.05); dar(1450,G+6,1.2,-1,t,pose='sit',mouth='flat'); 
  bow=.32*ease(t*1.5) if t<P[1] else .1
  e3(380,G+60,1.15,1,t,rot=bow,mouth='smile',R=(70,70),L=(20,80)); e2(640,G+60,1.15,1,t,rot=bow,mouth='smile',R=(70,70),L=(20,80)); e1(920,G+70,1.25,1,t,rot=bow,mouth='talk',eyes='happy' if t<P[1] else 'half',R=(120,20),L=(30,60))
  if t>P[1]: bubble(860,230,640,190,back((t-P[1])*3),['¡TODOS DE','ACUERDO!'],72,(60,110)); 
def s19(t,d,P):
  if t<P[1]:
    sky('oro',t,False); q=t/P[1]; rr(360,130,1200,640,30,hx('F3E3B8'),10); n=int(30*clamp((q-.08)*1.7)); text('30 DÍAS',960,210,110,hx('8E211C'),0)
    for i in range(30): x,y=450+(i%10)*113,330+(i//10)*140; rr(x-44,y-50,88,100,12,hx('E6D3A8'),6); text(str(i+1),x,y,46,hx('6B4A32'),0); (line([(x-28,y-28),(x+28,y+28)],11,RED),line([(x+28,y-28),(x-28,y+28)],11,RED)) if i<n else None
  else: palace(t); throne(960,G,1.25); halo(960,440,300,t,(1,.75,.4)); dar(960,G+6,1.45,0,t,pose='sit',look=(0,0),mouth='smile',L=(-115,100),R=(115,100)); crowd(G+190,12,100,1820,.75,t,7,0,pose='kneel'); label('SOLO A USTED',960,170,130,(t-P[1])*3,GOLD)
@cam(1.0,1.18,0,30)
def s20(t,d,P):
  cave(t,True,(1,.6,.35),.4); lion(500,G+40,1.1,1,t,'stand',eyes='angry'); lion(1430,G+60,1.25,-1,t,'stand',eyes='angry',mouth='roar' if t>P[1] else 'closed'); lion(960,G+110,.95,1,t,'lie'); spot(960,560,1100,.7)
def s21(t,d,P):
  if t<P[1]: palace(t); throne(960,G,1.2); dar(960,G+6,1.4,0,t,pose='sit',eyes='half',mouth='flat',look=(.6,.5),L=(-60,60),R=(100,40),item=lambda:scroll(20,-10,.42,.15,5)); e1(330,G+90,1.2,1,t,mouth='smile',eyes='half'); e2(1600,G+90,1.2,-1,t,mouth='smile',eyes='half')
  else:
    u=t-P[1]; c.set_source_rgb(*hx('6E4327')); c.paint(); [line([(0,q*120),(W,q*120+20)],5,hx('5A3520')) for q in range(10)]; scroll(860,520,2.6,-.04,6,title='LEY'); q=clamp((u-.4)/1.1); X=700+430*q; Y=790+26*sin(q*22); 
    S=[(700+430*j/30,790+26*sin(j/30*22)) for j in range(int(30*q)+1)]
    if len(S)>1: line(S,13,hx('1F1A3A'))
    with T(X,Y,1): line([(0,0),(120,-230)],22); line([(0,0),(120,-230)],10,WHT); limb([(420,120),(200,40),(90,-90)],70,hx('6B3FA0')); ell(76,-100,56,50,SK); [line([(76-40,-120+j*22),(70,-116+j*22)],6) for j in range(3)]
    if u>1.7: ell(1080,830,64*back((u-1.7)*4),64*back((u-1.7)*4),RED); ell(1080,830,38*back((u-1.7)*4),38*back((u-1.7)*4),hx('8E211C'),5)
def s22(t,d,P):
  if t<P[1]: sky('oro',t,False); scroll(960,500,2.0,.02*sin(t),6,True,'LEY')
  elif t<P[2]: 
    c.set_source_rgb(*hx('3A3140')); c.paint(); glow(960,480,800,(1,.8,.4),.4); scroll(960,500,2.1,0,6,True,'LEY'); q=out((t-P[1])*.8); 
    for s in(-1,1): line([(960-560*q,520-s*250*q),(960+560*q,520+s*250*q)],46); line([(960-560*q,520-s*250*q),(960+560*q,520+s*250*q)],24,hx('9AA0AC'))
    rr(870,430,180,170,20,GOLD,9); ell(960,500,20,20,K,0); rr(950,500,20,56,4,K,0); label('NO SE PUEDE CAMBIAR',960,170,110,(t-P[1]-2.8)*3)
  else: palace(t); scroll(1120,560,1.6,0,6,True,'LEY'); dar(700+10*sin(t*20),G+80,1.5,1,t,eyes='wide',mouth='teeth' if 0 else 'sad',brow=-1.2,L=(120,20),R=(170,70))
def s23(t,d,P):
  if t<P[1]: sky('dia',t); city(G-20,'babilonia',2,1); ground(hx('D9B26A'),G); joven(1300,G+80,1.15,-1,t,mouth='talk',eyes='wide',robe=hx('7A8F4E'),L=(-120,20),brow=-1); dan(760,G+80,1.35,1,t,mouth='flat',brow=-.6)
  else:
    c.set_source_rgb(*hx('C9A06A')); c.paint(); bricks(hx('C9A06A'),4,190,95,G); ground(hx('9A6F48'),G-50,marks=False); 
    for i,x in enumerate((400,960,1520)): rr(x-150,290,300,520,150,hx('2A2030'),10); glow(x,560,260*out((t-P[1]-i*.3)*2),(1,.85,.5),.7); text('?',x,540,220,WHT,14,0,back((t-P[1]-i*.3)*3))
    dan(960,G+170,1.15,0,t,look=(sin(t*2),-.5),brow=-.5)
def s24(t,d,P):
  if t<P[1]: room(t,'dia',1400); dan(700,G+100,1.5,1,t,mouth='flat',look=(.4,.8),L=(-60,120),R=(60,120),brow=-1); label('1 MES SIN ORAR',820,170,110,(t-.6)*3)
  elif t<P[2]: o=1-ease((t-P[1]-.3)*1.0); room(t,'dia',960,o); dan(560,G+100,1.45,1,t,R=(170,-20),look=(1,-.3)); dark(.35*(1-o))
  else: room(t,'noche',1500,0); dark(.5); blob([(520,G+110),(560,520),(860,430),(1160,520),(1200,G+110)],hx('6F5A86'),9); dan(860,G+60,1.0,0,t,pose='kneel',eyes='closed',L=(-10,70),R=(10,70)); glow(860,640,300,(1,.8,.4),.35); label('EN SECRETO',860,220,120,(t-P[2]-.4)*3)
@cam(1.0,1.1,-30,20)
def s25(t,d,P):
  if t<P[1]: 
    c.set_source_rgb(*hx('D8B27C')); c.paint(); bricks(hx('D8B27C'),4,170,85); q=t/P[1]
    for i in range(9): rr(300+i*150,G+60-i*80,1700,90,4,mix(hx('B98A55'),WHT,i*.03),7)
    i=q*5.5; dan(420+i*150,G+62-int(i)*80-20,1.2,1,t,pose='walk'); beam(1500,-20,300,G,900,(1,.9,.6),.5,-300)
  elif t<P[2]: 
    sky('dia',t); hills(700,hx('C9A66B'),70,5); q=ease((t-P[1])/2); glow(960,470,420*q,(1,.85,.5),.6); 
    c.save(); c.translate(960,560); c.scale(.36,.36); c.translate(-960,-G); city(G,'jerusalen',3,1.0); c.restore(); rr(-80,-80,500,1300,0,hx('B98A55'),12); rr(1500,-80,500,1300,0,hx('B98A55'),12); rr(-80,-80,2100,190,0,hx('B98A55'),12); rr(-80,800,2100,400,0,hx('9A6F48'),12); label('JERUSALÉN',960,240,120,(t-P[1]-.7)*3,GOLD)
  else: room(t,'dia',1300); beam(1300,190,380,G+120,1100,(1,.93,.65),.6,-480); dan(800,G+80,1.7,1,t,pose='kneel',eyes='closed',mouth='talk',look=(1,-.4),L=(75,20),R=(92,16),al=-1.1,ar=-1.1,tilt=-.12); dust(t,40,(1,.95,.7),.7,x0=500,x1=1400)
def s26(t,d,P):
  if t<P[1]+.3:
    for i,(m,n) in enumerate((('alba','MAÑANA'),('dia','MEDIODÍA'),('noche','NOCHE'))):
      c.save(); c.new_path(); c.rectangle(i*640,-60,640,1300); c.clip(); c.translate(i*640-640,0)
      if t>i*.45: room(t,m,1080); dark(.28) if m=='noche' else None; dan(880,G+60,1.0,1,t,pose='kneel',eyes='closed',L=(70,24),R=(84,20),al=-1.1,ar=-1.1); text(n,960,110,80,WHT,12)
      else: c.set_source_rgb(*K); c.paint()
      c.restore(); line([(i*640,-60),(i*640,1200)],14)
  else: room(t,'tarde',1300); beam(1300,190,380,G+120,1100,(1,.75,.45),.5,-480); [joven,dan][1](820,G+80,1.6,1,t,pose='kneel',eyes='closed',mouth='smile',L=(75,20),R=(92,16),al=-1.1,ar=-1.1)
def s27(t,d,P):
  if t<P[1]: sky('dia',t); city(G-20,'babilonia',2,1); ground(hx('D9B26A'),G); crowd(G+20,9,80,1840,.62,t,4); dan(960,G+110,1.3,1,t,pose='walk',mouth='smile')
  else: grad([(0,hx('1B2C5A')),(1,hx('3F6FA8'))]); halo(960,430,420,t); dan(960,G+130,2.0,0,t,look=(0,0),mouth='smile',L=(-30,60),R=(30,60)); label('DANIEL',960,130,130,(t-P[1])*3,GOLD)
def s28(t,d,P):
  if t<P[1]:
    sky('dia',t); c.set_source_rgb(*hx('C9925A')); c.new_path(); c.rectangle(900,-60,1200,1300); fs(hx('C9925A'),9); c.save(); c.new_path(); c.rectangle(1240,170,400,400); c.clip(); room(t,'dia',2300); dan(1430,640,.85,-1,t,pose='kneel',eyes='closed',L=(-84,20),R=(-70,24),al=4.2,ar=4.2); c.restore(); rr(1240,170,400,400,10,None,20,hx('7A4E2D')); ground(hx('D9B26A'),G-20)
    tree(180,G,1.5,False); e1(360,G+90,1.3,1,t,eyes='wide',look=(1,-.7),mouth='smile'); e2(640,G+110,1.3,1,t,eyes='wide',look=(1,-.7),mouth='grin',R=(120,-50)); e3(110,G+110,1.2,1,t,eyes='wide',look=(1,-.7))
  else: u=t-P[1]; desert('dia',t,False); city(740,'babilonia',2,.6); [f(500+i*330+u*160,G+80,1.2,1,t+i*.2,pose='run',mouth='yell',L=(60,60),R=(-50,60)) for i,f in enumerate((e3,e2,e1))]
def s29(t,d,P):
  palace(t); throne(1460,G,1.05); w=t>P[1]; dar(1460,G+6,1.2,-1,t,pose='sit',eyes='wide' if w else 'open',mouth='o' if w else 'flat',brow=-1 if w else 0); e2(330,G+60,1.15,1,t,eyes='half',mouth='smile'); e3(580,G+60,1.15,1,t,eyes='half',mouth='smile'); e1(900,G+80,1.35,1,t,mouth='talk',eyes='half',brow=1,R=(150,10),L=(-50,110),item=lambda:scroll(20,-30,.42,.1,5,True))
  if t>P[2]: bubble(900,210,560,190,back((t-P[2])*3),['¡TRES VECES','AL DÍA!'],70,(50,110)) 
  elif w: bubble(900,210,560,170,back((t-P[1])*3),['¡DANIEL!'],100,(50,110),RED)
@cam(1.0,1.25,0,40)
def s30(t,d,P):
  c.set_source_rgb(*hx('1A1428')); c.paint(); glow(960,480,900,(.6,.3,.9),.35); dar(960,G+230,2.3,0,t,eyes='wide',mouth='o' if t<P[1] else 'sad',brow=-1.3,look=(0,.1),L=(-80,60),R=(80,60))
  if t>P[1]: q=out((t-P[1])*1.4); [line([(x,-40),(x,-40+1160*q)],36) or line([(x,-40),(x,-40+1160*q)],20,hx('8A90A0')) for x in range(160,1900,230)]
def s31(t,d,P):
  if t<P[1]: palace(t); throne(1500,G,1); dar(860,G+80,1.55,1,t,pose='walk',eyes='closed',mouth='sad',brow=-1.4,L=(-46,-30),R=(46,-30),al=-1.6,ar=-1.6)
  else: q=clamp((t-P[1])/(d-P[1])); sky('tarde',t); sun(1500,300+430*q,90); hills(760,hx('6B3A4A'),50,6); c.new_path(); c.rectangle(-60,G-60,W+120,400); fs(hx('5A3040'),7); rr(420,G-120,760,50,10,BROWN); [scroll(520+i*180,G-160-14*(i%2),.5,.3*sin(i*3),5) for i in range(4)]; dar(800,G+130,1.45,1,t,eyes='wide',mouth='sad',brow=-1.2,look=(.3,.9),L=(-110,40+14*sin(t*7)),R=(120,40+14*cos(t*7)))
def s32(t,d,P):
  if t<P[1]: palace(t,True); dark(.4); dar(960,G+60,1.45,0,t,pose='sit',eyes='closed',mouth='sad',brow=-1.4,L=(-40,40),R=(40,40),tilt=.12); [scroll(400+i*190,G+90,.4,i*1.3,4) for i in range(7) if i not in(2,3)]; spot(960,560,800,.6)
  else: c.set_source_rgb(*hx('201828')); c.paint(); glow(960,430,800,(1,.6,.3),.4); scroll(960,470,1.9,0,5,True,'LEY'); [line([(960-560+i*160,-40),(960-560+i*160,1140)],34) or line([(960-560+i*160,-40),(960-560+i*160,1140)],18,hx('8A90A0')) for i in range(8)]; dar(960,G+230,1.2,0,t,eyes='open',mouth='sad',brow=-1.2,look=(0,-1))
@cam(1.0,1.05,-50,0)
def s33(t,d,P):
  exterior('tarde',t); sun(300,560,80,.7); boca(1580,850); X=700+t*70; g=dict(robe=hx('5A5F6B'),head='casco',hair=hx('1F1412'),beard='corta',pose='walk')
  per(X-260,G+50,1.15,1,t,R=(80,30),item=lambda:(line([(0,120),(0,-250)],16),line([(0,120),(0,-250)],7,BROWN),poly([(-16,-240),(0,-300),(16,-240)],hx('C9CED6'))),**g); dan(X,G+50,1.15,1,t,pose='walk',mouth='flat',L=(-10,105),R=(20,105)); per(X+260,G+50,1.15,1,t+.4,R=(80,30),item=lambda:(line([(0,120),(0,-250)],16),line([(0,120),(0,-250)],7,BROWN),poly([(-16,-240),(0,-300),(16,-240)],hx('C9CED6'))),**g)
def s34(t,d,P):
  exterior('tarde',t); sun(960,520,100,.8); dan(1240,G+80,1.5,-1,t,mouth='flat' if t<P[1]+3 else 'smile',L=(-90,60),R=(50,110)); dar(700,G+80,1.55,1,t,mouth='talk' if t>P[1] else 'sad',brow=-1.3,R=(150,20),L=(-50,110)); 
  if t>P[1]: glow(960,430,500,(1,.85,.5),.35*ease(t-P[1]))
def s35(t,d,P):
  if t<P[1]: q=ease(t/P[1]); cave(t,True,(1,.75,.5),.55); line([(960,-60),(960,200+q*330)],14,hx('C9A66B')); dan(960,300+q*520,1.1,0,t,L=(-20,-190),R=(20,-190),al=-1.57,ar=-1.57,look=(0,1)); ojos([(300,690,16),(1640,680,18),(560,780,14)],t); spot(960,500,900,.6)
  elif t<P[2]: u=t-P[1]; exterior('noche',t); moon(300,180,60); boca(1060,850); boulder(560+500*ease(u/1.4),690,230,rot=ease(u/1.4)*2.2); per(300+500*ease(u/1.4),G+60,1.2,1,t,pose='walk',robe=hx('5A5F6B'),head='casco',hair=hx('1F1412'),beard='corta',R=(110,40),L=(100,20))
  else:
    exterior('noche',t); boulder(960,560,470,seal=0); u=t-P[2]; q=back((u-.5)*3); line([(400,560),(1520,560)],22,hx('D9BB7A')); 
    if u>.5: ell(960,560,120*q,120*q,RED,9); ell(960,560,76*q,76*q,hx('8E211C'),6); text('D',960,560,100*q,hx('E8A08A'),0)
    hy=560+max(0,1-u*2.2)*300+ease((u-1.1)*1.5)*420; limb([(1500,hy+560),(1180,hy+220),(1010,hy+70)],90,hx('6B3FA0')); ell(990,hy+50,66,58,SK); ell(968,hy+14,26,20,GOLD); glow(960,560,500,(1,.7,.4),.25)
@cam(1.03,1.03)
def s36(t,d,P):
  c.save(); c.new_path(); c.rectangle(0,-60,956,1300); c.clip(); c.translate(-480,0); cave(t,True,(.6,.7,1),.45); dan(960,G+50,1.2,0,t,pose='sit',look=(0,-.6)); ojos([(620,640,14),(1330,620,14)],t); dark(.55) if not P[1]<=t<P[2] else None; c.restore()
  c.save(); c.new_path(); c.rectangle(964,-60,956,1300); c.clip(); c.translate(480,0); palace(t,True); throne(960,G,1); dar(960,G+6,1.15,0,t,pose='sit',eyes='open',mouth='sad',brow=-1); dark(.55 if t<P[2] else .12); c.restore(); line([(960,-60),(960,1200)],16)
  label('EL FOSO',480,150,110,(t-P[1])*3); label('EL PALACIO',1440,150,110,(t-P[2])*3)
def s37(t,d,P):
  palace(t,True); dark(.25)
  if t<P[1]: rr(420,G-120,1080,54,12,BROWN); [rr(q,G-70,34,170,4,BROWN) for q in(470,1410)]; ell(960,G-142,170,34,GOLD); [ell(960+a,G-172-b,34,32,hx(q)) for a,b,q in((-80,0,'B8322C'),(-20,8,'7A8F4E'),(44,0,'8E4FA0'),(96,-4,'E8A93A'))]; dar(960,G-10,1.2,0,t,mouth='sad',brow=-1,look=(.9,-.2),L=(-120,60),R=(80,50),tilt=.06) if 0 else dar(1240,G+110,1.4,1,t,mouth='sad',brow=-1.2,eyes='closed',L=(-120,40),R=(60,110),al=3.1)
  elif t<P[2]: per(560,G+50,1.2,1,t,robe=hx('2F7A6B'),head='pano',hair=hx('2A1A16'),R=(40,40),L=(70,80),mouth='o',item=lambda:(blob([(-60,60),(-80,-40),(-40,-110),(50,-100),(40,-30),(60,60)],None,16,GOLD),[line([(-40+q*22,-90),(-40+q*22,60)],4,WHT) for q in range(4)])); dar(1240,G+80,1.4,1,t,mouth='sad',brow=-1.2,L=(-150,10),R=(50,110),al=3.1,look=(1,0))
  else: moon(960,300,60); rr(420,G-150,1080,150,20,BROWN); rr(440,G-210,1040,90,40,hx('8E4F9A')); ell(620,G-220,130,50,WHT); dar(1080,G-130,1.15,1,t,pose='sit',eyes='wide',mouth='sad',brow=-1.2,look=(0,-1),cape=None,L=(-60,60),R=(60,60)); dark(.22)
def s38(t,d,P):
  if t<P[1]: cave(t,True,(.55,.65,1),.5); dan(960,G+40,1.25,0,t,pose='sit',eyes='closed',L=(-20,70),R=(20,70)); lion(460,G+60,.95,1,t,'lie',eyes='closed'); lion(1480,G+60,1,-1,t,'lie'); spot(960,540,950,.65)
  elif t<P[2]: sky('oro',t,False); dark(.25); rr(420,240,1080,560,20,hx('5A2A22'),10); blob([(450,270),(700,240),(950,290),(950,770),(700,730),(450,760)],hx('F7EBC8')); blob([(970,290),(1220,240),(1470,270),(1470,760),(1220,730),(970,770)],hx('F7EBC8')); [line([(510,340+i*56),(890,350+i*56)],7,hx('B9A27A')) for i in range(6)]; text('...',1220,480,200,hx('B9A27A'),0)
  else: c.set_source_rgb(*hx('0B0A14')); c.paint(); stars(t,120,900); boulder(960,G+40,300,mix(STONE,hx('10142E'),.45),1); glow(960,480,500,(.6,.7,1),.25)
def s39(t,d,P):
  if t<P[1]: palace(t,True); q=ease(t/2); glow(960,380,900*q,(1,.7,.45),.7); dar(700+t*40,G+80,1.45,1,t,eyes='wide',mouth='o',R=(130,-20),brow=-1)
  else: u=t-P[1]; sky('alba',t); sun(1500,560,90); city(720,'babilonia',2,.45); hills(780,hx('B9775A'),40,8); ground(hx('D9A56A'),G-60); dar(380+u*260,G+70,1.4,1,t,pose='run',eyes='wide',mouth='o',brow=-1.2,L=(70,60),R=(-60,70)); [line([(260+u*260-i*30,G-60-i*90),(120+u*260-i*30,G-60-i*90)],8,WHT) for i in range(4)]
def s40(t,d,P):
  exterior('alba',t); sun(1560,560,90,.8); boca(1080,860); boulder(1560,740,180); y=t>P[1]; dar(700,G+60,1.4,1,t,pose='kneel',eyes='wide' if y else 'open',mouth='yell' if y and (t*3)%1<.75 else 'sad',brow=-1.4,look=(.8,.8),L=(100,40),R=(130,0),tilt=.12); 
  if y: [line([(930+i*46,640+i*34-i*i*2),(960+i*46,680+i*30),(930+i*40,720+i*26)],9,(1,1,1,.8-.2*i)) for i in range(3)]
@cam(1.0,1.3,0,0,fade=.35)
def s41(t,d,P): cave(t,False); dark(.86); dust(t,50,(.8,.85,1),.35)
@cam(1.0,1.15)
def s42(t,d,P): cave(t,True,(1,.85,.55),.35+.35*ease(t/2)); dark(.35); 
def s43(t,d,P):
  if t<P[1]: cave(t,True,(1,.88,.6),.65); dan(960,G+50,1.5,0,t,mouth='talk',look=(0,-1),L=(-140,-60),R=(140,-60),al=-2.2,ar=-.9); lion(380,G+60,1,1,t,'lie'); lion(1560,G+60,1,-1,t,'sit'); dust(t,60,(1,.95,.7),.7)
  elif t<P[2]: cave(t,False); angel(960,G+20,1.35,t,0,L=(-230,40),R=(230,40),look=(0,0),mouth='smile'); lion(470,G+90,1.15,1,t,'sit'); lion(1450,G+90,1.15,-1,t,'sit'); dust(t,70,(1,.95,.7),.8)
  else: cave(t,True,(1,.88,.6),.6); lion(1260,G+80,1.35,-1,t,'lie',eyes='closed',mouth='smile'); dan(760,G+70,1.45,1,t,mouth='smile',R=(200,120),L=(-60,120),look=(1,.5)); lion(300,G+60,.95,1,t,'lie',eyes='closed')
def s44(t,d,P):
  if t<P[1]: exterior('alba',t); sun(300,480,100,.9); boca(960,860); q=ease(t/3); 
  if t<P[1]: 
    c.save(); c.new_path(); c.rectangle(0,-60,W,920); c.clip(); dan(960,1260-q*380,1.25,0,t,L=(-20,-190),R=(20,-190),al=-1.57,ar=-1.57,mouth='smile',look=(-.6,0)); line([(960,-60),(960,860-q*330)],12,hx('C9A66B')); c.restore(); dar(520,G+80,1.4,1,t,eyes='happy',mouth='grin',L=(-120,-60),R=(120,-60),al=-2.1,ar=-1)
  elif t<P[2]: exterior('dia',t); dan(1040,G+90,1.6,-1,t,mouth='smile',L=(-120,10),R=(120,10),al=3.1,ar=0); dar(600,G+90,1.4,1,t,eyes='wide',mouth='smile',R=(100,50),look=(1,.3)); label('NI UN RASGUÑO',1040,130,110,(t-P[1])*3,GOLD)
  else: sky('oro',t,False); halo(960,450,460,t); dan(960,G+110,1.7,0,t,pose='kneel',eyes='closed',mouth='smile',L=(-12,10),R=(12,10),al=-1.5,ar=-1.6); label('HABÍA CONFIADO',960,130,130,(t-P[2]-2.0)*3)
def s45(t,d,P):
  if t<P[1]: sky('tormenta',t); hills(720,hx('4A4048'),70,5); ground(hx('6A5A58'),G-60); boca(960,850); rain(t,90,.3)
  elif t<P[2]: sky('tormenta',t); hills(720,hx('4A4048'),70,5); ground(hx('6A5A58'),G-60); boca(1580,860); e1(520,G+50,1.15,1,t,pose='walk',eyes='wide',mouth='sad',brow=-1.4); e2(800,G+50,1.15,1,t+.3,pose='walk',eyes='wide',mouth='sad',brow=-1.4); e3(1080,G+50,1.15,1,t+.6,pose='walk',eyes='wide',mouth='sad',brow=-1.4); per(230,G+50,1.15,1,t,pose='walk',robe=hx('5A5F6B'),head='casco',hair=hx('1F1412'),beard='corta',R=(80,30),item=lambda:(line([(0,120),(0,-250)],16),line([(0,120),(0,-250)],7,BROWN),poly([(-16,-240),(0,-300),(16,-240)],hx('C9CED6')))); rain(t,120,.4)
  else: c.set_source_rgb(*hx('08070F')); c.paint(); ojos([(420,420,20),(820,560,26),(1300,440,22),(1560,640,26),(560,690,24),(1060,720,20)],t)
def s46(t,d,P):
  if t<P[1]: palace(t); rr(560,G-110,900,54,12,BROWN); scroll(1040,G-150,.7,pi/2,6); dar(760,G+130,1.45,1,t,mouth='smile',R=(170,50+6*sin(t*9)),look=(1,.8),item=lambda:line([(0,6),(30,-80)],10,WHT))
  else: sky('alba',t); hills(660,hx('9A6F7A'),80,3); hills(740,hx('C99A6A'),60,7); [((lambda x,y,k: (camel(x,y,k,1,t),per(x-10*k,y-190*k,k*.62,1,t,pose='sit',robe=hx('B8322C'),head='turbante',beard='corta',R=(90,-20),item=lambda:scroll(0,-10,.35,.1,4)))) (((i*620+t*70)%2300)-200,G+(0,70,30)[i%3],(.7,.95,.8)[i%3])) for i in range(3)]
def s47(t,d,P):
  if t<P[1]: cave(t,True,(1,.8,.5),.4); lion(600,G+60,1.25,1,t,'stand',mouth='roar',eyes='angry'); lion(1400,G+60,1.2,-1,t,'sit')
  elif t<P[2]: cave(t,True,(.6,.7,1),.4); dark(.3); cross(960,470,2.2*back((t-P[1]-2.2)*3))
  else: room(t,'dia',960); glow(960,390,700,(1,.9,.6),.6*ease((t-P[2])*2)); beam(960,190,380,G+100,1300,(1,.93,.65),.5); dan(960,G+110,1.3,0,t,pose='kneel',eyes='closed',L=(-10,10),R=(10,10),al=-1.5,ar=-1.6,mouth='smile'); 
def s48(t,d,P):
  if t<P[1]: cave(t,True,(.6,.7,1),.4); dan(960,G+50,1.35,0,t,look=(0,-.8)); [line([(x,-60),(x,1200)],40) or line([(x,-60),(x,1200)],22,hx('6A7080')) for x in range(330,1700,250)]; dark(.2)
  else:
    room(t,'dia',960); beam(960,190,380,G+100,1300,(1,.93,.65),.5); dan(960,G+120,1.5,0,t,look=(0,-.6),mouth='smile'); u=t-P[1]
    label('CERRAR',380,430,120,(u-.1)*3,hx('E88A7A')); label('ABRIR',1530,430,130,(u-.4)*3,GOLD)
def s49(t,d,P):
  if t<P[1]: exterior('noche',t); moon(400,200); boulder(1060,700,230,seal=1)
  else:
    u=(t-P[1])/(d-P[1]); q=int(u*7)
    m=('alba','dia','tarde','noche')[int(u*11)%4]; room(t,m,1300); beam(1300,190,380,G+120,1000,(1,.9,.65),.45 if m!='noche' else .1,-480); age=[joven,lambda *a,**k: per(*a,robe=BL,sash=BEIGE,hair=hx('2E1B16'),beard='corta',stripe=BEIGE,**k),dan][min(2,int(u*3))]; age(820,G+90,1.55,1,t,pose='kneel',eyes='closed',L=(75,20),R=(92,16),al=-1.1,ar=-1.1); label('DÍA '+f'{int(1+u*u*20000):,}'.replace(',','.'),760,160,120,1,GOLD)
def s50(t,d,P):
  if t<P[1]: grad([(0,hx('0A0F2E')),(1,hx('1D2A5E'))]); stars(t,120,600); rr(-60,G-60,W+120,400,0,hx('12152E'),7); per(960,G+30,1.35,0,t,pose='sit',robe=hx('56607A'),sash=None,hair=hx('2A1A16'),mouth='sad',look=(0,.8),L=(20,70),R=(-20,70),brow=-1); spot(960,600,900,.6)
  else: q=ease((t-P[1])/2.2); sky('alba',t); sun(1300,820-300*q,100,.4+.6*q); hills(760,hx('8A5A6A'),60,4); ground(hx('B9775A'),G-40); per(760,G+60,1.4,1,t,pose='sit',robe=hx('56607A'),sash=None,hair=hx('2A1A16'),mouth='smile',look=(1,-.4),L=(-20,70),R=(20,70)); dark(.45*(1-q))
def s51(t,d,P):
  if t<P[1]: desert('tarde',t); lion(500,G+20,.95,1,t,'walk'); lion(1400,G+30,1.05,-1,t,'stand'); per(960,G+90,1.2,0,t,robe=hx('56607A'),sash=None,hair=hx('2A1A16'),brow=-1,mouth='flat')
  else: cave(t,True,(1,.88,.6),.6); lion(420,G+70,1.05,1,t,'lie',eyes='closed',mouth='smile'); lion(1520,G+70,1.05,-1,t,'lie',eyes='closed',mouth='smile'); glow(960,330,600,(1,.92,.65),.6); angel(960,G-250,.95,t,0,look=(0,.6),mouth='smile',L=(-150,30),R=(150,30)); dan(960,G+120,1.05,0,t,pose='sit',mouth='smile',look=(0,0)); dust(t,60,(1,.95,.7),.8)
def s52(t,d,P):
  c.save(); c.new_path(); c.rectangle(0,-60,956,1300); c.clip(); c.translate(-480,0); room(t,'noche',960,0); dark(.3); c.restore(); c.save(); c.new_path(); c.rectangle(964,-60,956,1300); c.clip(); c.translate(480,0); room(t,'dia',960,1); beam(960,190,380,G+100,1000,(1,.93,.65),.5); c.restore(); line([(960,-60),(960,1200)],16)
  label('CERRAR',480,740,130,(t-1.2)*3,hx('E88A7A')); label('ABRIR',1440,740,140,(t-P[1])*3,GOLD)
  if t>P[2]: bubble(960,300,700,220,back((t-P[2])*3),['¿Y TÚ?'],140,(60,110))
@cam(1.0,1.08)
def s53(t,d,P):
  sky('alba',t); sun(960,560,120,.9); hills(720,hx('8A5A6A'),70,4); city(790,'jerusalen',3,.4) if 0 else None; ground(hx('B9775A'),G-60); dan(430,G+90,1.4,1,t,mouth='smile',R=(120,-40+14*sin(t*6)),ar=-1.2); lion(1520,G+90,1.1,-1,t,'sit',mouth='smile'); s=back((t-1.0)*2.5)*(1+.03*sin(t*5)); 
  if s>0:
    with T(960,330,s): rr(-390,-90,780,180,46,hx('D9302A'),10); text('SUSCRÍBETE',0,0,130,WHT,0)
  label('UNA HISTORIA CADA DÍA',960,490,62,(t-1.8)*2.5)
SC=[globals()[f's{i}'] for i in range(1,54)]
def miniatura():
  "1280x720; dibujar en coordenadas 1920x1080. Poco texto, muy grande."
  t=1.0; cave(t,False); glow(620,420,900,(1,.75,.35),.8); beam(620,-20,420,1080,1200,(1,.9,.6),.7)
  lion(1560,1290,2.35,-1,t,'stand',eyes='angry',mouth='roar'); dan(470,1260,2.75,1,t,eyes='wide',mouth='o',look=(1,-.1),brow=-1.2,L=(-40,60),R=(60,50)); glow(560,560,520,(1,.8,.5),.25)
  text('¿POR QUÉ NO',1270,130,170,WHT,20); text('LO ATACARON?',1270,310,185,hx('FFD23A'),22,maxw=1180)
