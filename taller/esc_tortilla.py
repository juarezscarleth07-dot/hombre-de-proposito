from kit import *
import kit
from esc import floor,G
KEY=set('tortilla desastre noticia eusebio cocinar techo negra perro encargado sartén valgo dos bueno malo planta diez primera cocinero perfecto quemadas primero permiso mal principiante duele segundo poco días quince mando tercero cosa fuego sal plato cuarto pregunta madre receta bronca nueve mapa veinte domingo repitió siguió tú atreverte'.split())
SH=hx('56B89A');HR=hx('2E2A33');SK=hx('F2B48C');WOOD=hx('9A5A30');DW=hx('6E3C1E');EGG=hx('FFCB3A');TOP=hx('F4B62F');SIDE=hx('D98E1F');BURN=hx('2C2527');MINT=hx('CFEFE2')
_poly=kit.poly;_head=kit.head
# Eusebio: gorro de cocina, bigote, jersey menta y delantal blanco con lunares rojos (en lugar de la corbata)
def _del(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        for e in(-1,1):line(c,[(e*46,-140),(e*40,-214)],24);line(c,[(e*46,-140),(e*40,-214)],10,RED)
        c.new_path();c.move_to(-56,-150);c.line_to(56,-150);c.curve_to(60,-90,92,-90,97,-70);c.line_to(97,30);c.curve_to(60,48,-60,48,-97,30);c.line_to(-97,-70);c.curve_to(-92,-90,-60,-90,-56,-150);c.close_path();fs(c,WHITE,9)
        for x,y in((-30,-125),(28,-118),(0,-92),(-66,-55),(68,-52),(-34,-50),(34,-48)):el(c,x,y,8,None,RED,0)
        rr(c,-46,-26,92,48,14,RED,7);return
    _poly(c,p,f,lw,st,close)
def gorro(c,x=0,y=-128,k=1,r=0):
    with at(c,x,y,k,r):
        B=[(-78,-92,56),(-28,-128,62),(38,-128,62),(84,-88,54),(0,-80,70)]
        for a in B:el(c,*a,None,INK,20)
        for a in B:el(c,*a,None,WHITE,0)
        rr(c,-104,-58,208,66,16,WHITE,10)
        for i in(-40,8,54):line(c,[(i,-76),(i-6,-112)],7,hx('C9D3DE'))
def eus(c,x,y,t,k=1,hat=True,apron=True,burnt=False,**h):
    def hd(c,x,y,t,k=1,r=0,**q):
        _head(c,x,y,t,k=k,r=r,**q)
        with at(c,x,y,k,r):
            if burnt:
                for a,b,m in((-80,40,26),(66,60,20),(20,-90,22)):el(c,a,b,m,m*.6,(.1,.08,.1,.5),0)
            if hat:
                for e in(-1,1):rr(c,e*112-14,-85,28,70,12,HR,8)
                gorro(c)
    kit.poly=_del if apron else _poly;kit.head=hd
    try:guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('4A5478'),skin=SK,hair=HR,style='none' if hat else 'flat',must=True,tie=apron),**h})
    finally:kit.poly=_poly;kit.head=_head
def ojos(c,x,y,r,look=(0,0),t=0,seed=0,w=1.1):
    b=((t+seed*.7)%2.9)<.12
    for e in(-1,1):
        if b:line(c,[(x+e*r*w-r*.7,y),(x+e*r*w+r*.7,y)],7)
        else:el(c,x+e*r*w,y,r,r*1.15,WHITE,6);el(c,x+e*r*w+look[0]*r*.45,y+look[1]*r*.5,r*.42,None,INK,0)
def boca(c,x,y,r,m='s',lw=8,col=INK):
    c.new_path()
    if m=='s':c.arc(x,y-r*.5,r,pi*.12,pi*.88)
    else:c.arc(x,y+r*.8,r,pi*1.18,pi*1.82)
    fs(c,None,lw,col)
def plato(c,x,y,k=1,f=WHITE):
    with at(c,x,y,k):el(c,0,8,250,58,f);el(c,0,0,170,34,hx('E3EAF2'),6)
def tort(c,x,y,k=1,kind='ok',t=0,r=0,face=None,look=(0,0)):
    """tortilla en 3/4; ok, negra, fea"""
    with at(c,x,y,k,r):
        if kind=='fea':
            c.new_path();c.move_to(-180,0);c.curve_to(-210,-70,-130,-60,-120,-105);c.curve_to(-60,-70,-30,-150,30,-105);c.curve_to(70,-140,100,-70,150,-90);c.curve_to(240,-50,150,-10,190,40);c.curve_to(110,30,110,90,40,50);c.curve_to(0,100,-50,40,-90,75);c.curve_to(-140,70,-120,20,-180,0);c.close_path();fs(c,TOP,12)
            for a,b,m in((-90,-20,36),(60,-40,30),(110,10,22),(-10,20,26)):el(c,a,b,m,m*.6,hx('7A4A1C'),0)
            for a,b in((-40,-60),(20,-10),(100,-55)):el(c,a,b,22,14,hx('FFE9A0'),6)
        else:
            f,sd=(TOP,SIDE) if kind=='ok' else (BURN,hx('171216'))
            c.new_path();c.move_to(-180,-60);c.line_to(-180,-5);c.curve_to(-180,60,180,60,180,-5);c.line_to(180,-60);c.close_path();fs(c,sd,12);el(c,0,-60,180,56,f,12)
            if kind=='ok':
                for a,b,m in((-90,-66,30),(40,-84,24),(80,-46,34),(-20,-40,26)):el(c,a,b,m,m*.4,hx('E0922A'),0)
                el(c,-60,-88,44,8,(1,1,1,.5),0)
            else:
                for a,b in((-90,-70),(60,-80),(0,-45)):line(c,[(a-26,b),(a,b+10),(a+24,b-4)],6,hx('5A4A4C'))
        if face:
            yy=-30 if kind=='fea' else 0
            ojos(c,0,yy-20,26,look,t);boca(c,0,yy+30,24,face)
def sarten(c,x,y,k=1,r=0,f=hx('4A505E')):
    with at(c,x,y,k,r):
        rr(c,150,-28,260,40,18,hx('8A4B2A'));c.new_path();c.move_to(-190,-30);c.curve_to(-180,60,180,60,190,-30);c.close_path();fs(c,f,12);el(c,0,-30,190,38,tuple(v*.7 for v in f),12)
def humo(c,x,y,k,t,n=4,col=(.25,.24,.28)):
    for i in range(n):
        q=(t*.55+i/n)%1;el(c,x+40*sin(i*2.1+t*1.5)*q*k,y-330*q*k,(26+56*q)*k,None,(*col,.75*(1-q)),0)
def perro(c,x,y,k,t,look=(0,0),brow=0,mouth='line',nap=True,tail=True,belly=1,flip=1,eyes='open'):
    F=hx('A9673A');D=hx('6E3C1E')
    with at(c,x,y,k*flip,0,k):
        if tail:a=.6*sin(t*14);curve(c,(-120,-70),(-200,-110),(-215+30*a,-190),22,F,9)
        for e in(-1,1):rr(c,e*95-45,-46,90,46,22,F)
        c.new_path();c.move_to(-95,-250);c.curve_to(-170*belly,-150,-160*belly,-10,0,-8);c.curve_to(160*belly,-10,170*belly,-150,95,-250);c.close_path();fs(c,F);el(c,0,-95,74*belly,72,hx('E9C49A'),0)
        for e in(-1,1):rr(c,e*46-26,-150,52,150,24,F) if belly<1.2 else el(c,e*70,-20,44,26,F)
        rr(c,-86,-262,172,34,16,RED,9)
        if nap:poly(c,[(-84,-240),(84,-240),(0,-110)],WHITE,9)
        el(c,0,-345,118,108,F)
        for e in(-1,1):
            c.new_path();c.move_to(e*88,-430);c.curve_to(e*190,-430,e*205,-280,e*160,-235);c.curve_to(e*115,-240,e*105,-330,e*88,-430);c.close_path();fs(c,D)
        el(c,0,-298,76,56,hx('E9C49A'),9)
        if eyes=='happy':
            for e in(-1,1):c.new_path();c.arc(e*46,-372,24,pi*1.1,pi*1.9);fs(c,None,10)
        else:ojos(c,0,-380,27,look,t,2,1.65)
        for e in(-1,1):b=brow if e>0 else 0;line(c,[(e*24,-430-b),(e*68,-436-b*1.5)],13,D)
        el(c,0,-326,32,22,INK,0);el(c,-10,-333,9,5,(1,1,1,.8),0)
        if mouth=='talk':el(c,0,-272,24,8+14*abs(sin(t*11)),hx('7A1F2B'),8)
        elif mouth=='smile':boca(c,0,-278,30,'s',9);el(c,8,-250,16,20,hx('F27B8A'),7)
        else:line(c,[(-24,-272),(24,-272)],9)
def tiles(c,a,b,y=1200):
    bg(c,a)
    for i in range(8):
        for j in range(9):rr(c,i*145-10,j*140-10,137,132,12,b,0)
def cocina(c,t,a=hx('F7D9A8'),b=hx('FBE6C4'),fl=hx('C77B45'),shelf=True):
    tiles(c,a,b);floor(c,fl)
    if shelf:
        rr(c,60,640,300,26,8,WOOD)
        for i,f in enumerate((RED,GRN,YEL)):rr(c,85+i*88,560,66,80,10,f,8);rr(c,80+i*88,540,76,26,8,CREAM,7)
def fuego(c,x,y,k,t):
    with at(c,x,y,k,0,k*(1+.12*sin(t*17+x))):
        for m,f in((1,ORG),(.55,YEL)):c.new_path();c.move_to(-90*m,0);c.curve_to(-130*m,-120*m,-40*m,-150*m,-40*m,-260*m);c.curve_to(30*m,-200*m,60*m,-150*m,70*m,-190*m);c.curve_to(130*m,-110*m,120*m,-40*m,90*m,0);c.close_path();fs(c,f,10 if m==1 else 0)
def cocinilla(c,x,y,t,w=520):
    rr(c,x-w/2,y,w,G-y+10,24,hx('E9EEF4'));rr(c,x-w/2+40,y+110,w-80,max(40,G-y-150),18,hx('3A4152'));rr(c,x-w/2-14,y-20,w+28,46,14,hx('8892A4'))
    for i in range(4):el(c,x-w/2+80+i*(w-160)/3,y+68,20,None,RED,7)
def s1(c,t,s):
    if t<s[1]:
        cocina(c,t,hx('FF9A5A'),hx('FFB27A'),hx('B4512A'),False);cocinilla(c,800,1080,t,440);humo(c,800,1000,1.3,t)
        fuego(c,730,1066,.45,t);fuego(c,870,1066,.5,t+1);q=cl((t-.35)/.9);land=t>1.25
        eus(c,370,G,t,1.15,L=(-150,-120),R=(170,-190) if not land else (175,-60),bR=30,eyes='wide',mouth='grin' if t<.6 else 'o',look=(.2,-1 if not land else 0),burnt=True)
        sarten(c,640,G-1.15*(340 if not land else 210),.62,-.05 if not land else .2)
        if t>.3:
            if not land:tort(c,lerp(640,372,q),980-500*sin(q*pi*.93)-60*q,.62,'fea',t,q*9)
            else:
                tort(c,372,G-1.15*470+min(60,(t-1.25)*34),.85,'fea',t,.08)
                for i in range(9):
                    a=i*.7;w=t-1.25;el(c,372+cos(a)*560*w,820+sin(a)*560*w+900*w*w,17,None,EGG,6) if w<.8 else None
        for x,y,m in((140,560,50),(960,620,60),(900,760,30),(210,730,26)):el(c,x,y,m,m*.7,EGG,8);line(c,[(x,y),(x,y+m+50*cl(t*.5))],16,EGG)
        label(c,'TU PRIMERA TORTILLA',540,215,1,86,INK,WHITE,-.03);label(c,'¡UN DESASTRE!',540,365,1,108,YEL,RED,.02)
    else:
        u=t-s[1];bg(c,hx('2F6FE0'),hx('9CC8FF'));rays(c,540,900,YEL,t,16,.4,.4);k=pop(u,.05,.5)
        with at(c,540,900,k,-.05+(1-cl(u/.5))*7):
            rr(c,-400,-540,800,1080,8,(0,0,0,.25),0);rr(c,-415,-560,800,1080,8,hx('FBF6E6'),12);text(c,'EL SARTENAZO',-15,-480,104,INK);line(c,[(-380,-410),(350,-410)],8)
            text(c,'¡QUÉ DESASTRE',-15,-330,92,RED);text(c,'TAN BUENO!',-15,-225,92,RED)
            rr(c,-370,-150,710,400,10,hx('8FD3F5'),9);rays_=None;tort(c,-15,70,1.35,'fea',t,.05*sin(t*8),'s')
            for i in range(4):[line(c,[(x,300+i*44),(x+320-(i==3)*110,300+i*44)],12,hx('A9A595')) for x in(-370,20)]
        for i in range(16):q=(t*.6+i*.13)%1;x=(i*211)%1040+20;poly(c,[(x,q*1500),(x+24,q*1500+12),(x+8,q*1500+34)],[RED,YEL,GRN,WHITE][i%4],5)
def huevo(c,x,y,k,t,look,seed=0,m='f'):
    with at(c,x,y,k):
        c.new_path();c.move_to(0,-190);c.curve_to(95,-190,110,0,0,0);c.curve_to(-110,0,-95,-190,0,-190);c.close_path();fs(c,hx('FBE3C6'),11);ojos(c,0,-100,22,look,t,seed);boca(c,0,-50,18,m)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('F0506E'),hx('FFB9A6'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('A02A48'));shadow(c,540,G,220);eus(c,540,G,t,1.25,L=(-120,-50),R=(170,-260+22*sin(t*13)),bR=50,eyes='open',mouth='grin');label(c,'EUSEBIO',540,300,pop(t,.12),150,YEL,INK,-.04)
        x,y=540+1.25*170,G-1.25*(410-22*sin(t*13));line(c,[(x,y+30),(x,y-110)],30);line(c,[(x,y+30),(x,y-110)],13,WOOD);el(c,x,y-140,40,54,WOOD)
    elif t<s[2]:
        u=t-s[1];cocina(c,t);eus(c,540,G-20,t,1.15,L=(-120,-150),R=(120,-150),bL=50,bR=-50,eyes='open',mouth='line' if u<2 else 'smile',look=(0,.8))
        with at(c,540,1010+5*sin(t*3)):
            poly(c,[(0,-90),(-210,-125),(-210,90),(0,125),(210,90),(210,-125)],RED,13);text(c,'COCINA',-105,-35,66,WHITE,maxw=180);text(c,'FÁCIL',-105,42,66,YEL,maxw=180);tort(c,105,20,.42)
        rr(c,-30,1240,1140,60,14,WOOD);rr(c,0,1290,1080,220,0,DW)
        for i,x in enumerate((150,300,780,930)):huevo(c,x,1244-abs(sin(t*6+i))*10,.95,t,(.5 if x<540 else -.5,-.9),i)
        bubble(c,250,850,390,130,(-40,150),'¿Este quién es?',pop(u,1.0),52);bubble(c,850,860,330,130,(50,140),'¡Corred!',pop(u,1.9),70)
        label(c,'45 AÑOS',540,250,pop(u,.25),124,GRN,WHITE,-.03)
    else:
        u=t-s[2];tiles(c,hx('6FC3E8'),hx('8AD0EF'));floor(c,hx('2E7FA6'));c.new_path();c.rectangle(-20,-20,1120,330);fs(c,CREAM,12)
        line(c,[(860,310),(860,430)],12);poly(c,[(780,520),(940,520),(900,425),(820,425)],YEL);el(c,860,525,30,24,WHITE,8)
        st=ease(u,.0,.18);w=1+.12*sin(u*22)*math.exp(-u*4)
        with at(c,470,lerp(900,322,st),1.15*w,pi):tort(c,0,0,1,'fea',t)
        if u>.3:
            for i,(x,p) in enumerate(((360,.0),(455,.35),(560,.7))):
                q=((u-.4)*.8+p)%1;el(c,x,390+q*(560 if i==1 else 960),13,20,EGG,6)
            line(c,[(455,385),(455,430+20*sin(t*2))],16,EGG)
        eus(c,460,G,t,1.1,L=(-150,-170),R=(150,-170),bL=-30,bR=30,eyes='wide',mouth='wavy',look=(0,-1),hr=-.04);plato(c,460,G-1.1*325,.8)
        k=pop(u,1.5);bubble(c,800,800,400,150,(-170,110),'Ya bajará...',k,66)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('FFB13D'),hx('FFE3A0'));rays(c,540,980,WHITE,t,al=.2);floor(c,hx('B8651E'),1240);plato(c,540,1190,1.55);tort(c,540,1190,1.4,'negra',t);humo(c,440,1060,1.5,t);humo(c,650,1060,1.5,t+.7)
        for i in range(4):el(c,360+i*110,1190+9*sin(i*3),10,7,hx('FF6A2A'),0)
        label(c,'TORTILLA Nº 2',540,300,pop(t,.1),112,INK,WHITE,-.03);label(c,'AL PUNTO DE CARBÓN',540,440,pop(t,.55),70,RED,WHITE,.02)
    else:
        u=t-s[1];cocina(c,t,hx('9C7BE0'),hx('AD90E8'),hx('5A3E9E'),False)
        eus(c,850,G-60,t,.85,L=(-60,-120),R=(60,-120),bL=40,bR=-40,eyes='half' if u>1 else 'wide',mouth='wavy',look=(-.8,.2),sweat=True)
        sn=u<1.1;perro(c,380+(26*ease(u,0,.4) if sn else 0),G,1.45,t*(0.15 if u>1.1 else 1),(.7,.8) if sn else (.9,-.4),0 if sn else 12,'line' if sn else 'talk')
        plato(c,690,G+20,.62);tort(c,690,G+18,.6,'negra',t);humo(c,690,G-40,.6,t,3)
        if sn:text(c,'snif snif',590,690+8*sin(t*20),76,WHITE,9)
        bubble(c,480,470,700,210,(-60,190),'¿Está el encargado?',pop(u,1.15),86)
def s4(c,t,s):
    if t<s[1]:
        cocina(c,t,hx('8FB7C9'),hx('9FC4D4'),hx('4E7485'),False);rr(c,470,860,540,540,20,WOOD,13);rr(c,510,900,460,190,14,hx('B87440'))
        q=ease(t,.15,.7);sh=ease(t,.95,.25);d=130*(1-sh);rr(c,490,1110+0*d,500,40+d,10,DW)
        if sh<1:
            with at(c,lerp(480,740,q),lerp(800,1165,q),.95):sarten(c,-60,0,.85);ojos(c,-60,10,22,(-.6,-.8),t);boca(c,-60,52,16,'f')
        rr(c,470,1120+d,540,220,16,hx('B87440'),13);el(c,740,1230+d,28,None,YEL)
        if t>1.2:
            for e in(-1,1):
                k=ease(t,1.2,.3)
                for i in range(7):x=740-e*250+e*i*82*k;y=1120+(i*36);el(c,x if k>.98 else 740-e*250+e*i*82*k,y+5,34,20,None,18);el(c,x,y+5,34,20,None,8,GREY)
            with at(c,740,1235,pop(t,1.5)):c.new_path();c.arc(0,-50,42,pi,0);fs(c,None,30);c.new_path();c.arc(0,-50,42,pi,0);fs(c,None,12,GREY);rr(c,-66,-50,132,110,18,YEL);el(c,0,0,13,None,INK,0);line(c,[(0,0),(0,30)],11)
        eus(c,250,G,t,1.05,L=(-120,-40),R=(150+30*q,-150),eyes='half',mouth='frown',look=(.8,.1))
        label(c,'ADIÓS, SARTÉN',540,300,pop(t,.3),110,INK,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('241A38'),hx('3E2A55'));poly(c,[(430,-20),(650,-20),(980,1420),(100,1420)],(1,.95,.7,.28),0);floor(c,hx('57283A'),1330);el(c,540,1400,430,70,(1,.95,.7,.45),0)
        for e in(-1,1):
            for i in range(3):x=540+e*(560-i*85);c.new_path();c.move_to(x-e*0,-20);c.line_to(x-e*85,-20);c.curve_to(x-e*70,500,x-e*110,900,x-e*60,1500);c.line_to(x+e*40,1500);c.close_path();fs(c,[hx('B3263A'),hx('CF3448')][i%2],10)
        eus(c,540,G,t,1.1,L=(-150,-60),R=(40,-392),bL=30,bR=75,eyes='closed',mouth='talk',hr=.12,lean=.08,look=(0,-1));bubble(c,540,440,740,190,(20,150),'¡YO NO VALGO!',pop(u,.05),104)
    else:
        u=t-s[2];bg(c,hx('1D8A5B'),hx('6CD19A'));floor(c,hx('0F5B3A'));rr(c,110,430,860,600,40,INK,14);rr(c,300,1030,60,360,8,GREY);rr(c,720,1030,60,360,8,GREY)
        for i in range(12):el(c,150+i*71,470,14,None,YEL if (i+int(t*8))%2 else hx('8A5A10'),0);el(c,150+i*71,992,14,None,YEL if (i+int(t*8))%2 else hx('8A5A10'),0)
        text(c,'TORTILLAS',540,570,120,WHITE);j=1+.12*max(0,sin((u-1.15)*pi/.35)) if 1.15<u<1.5 else 1
        with at(c,540,800,j):text(c,'0002' if u>.3 else '0001',0,0,300,hx('FF5A3C'))
        perro(c,540,G+20,.72,t*.4,(0,-.9),20,'line');X_(c,0,0,1,0)
        label(c,'¿YA ESTÁ?',540,270,pop(u,1.1),130,YEL,INK,-.03)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('F9C43A'),hx('FFEDB0'));rays(c,540,900,WHITE,t,al=.3);eus(c,540,1950,t,2.0,L=(-150,-40),R=(60,-250),bR=60,eyes='open',mouth='wavy',look=(.3,-.8));label(c,'¿QUÉ LE PASÓ?',540,330,pop(t,.02,.25),116,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('86D4F2'),hx('E4F8FF'));el(c,880,900,420,300,hx('6CC45C'));c.new_path();c.rectangle(-20,1090,1140,900);fs(c,hx('8ED36F'))
        poly(c,[(-20,1200),(700,1200),(850,760),(930,760),(1000,1240),(1100,1420),(-20,1420)],hx('E8C98A'),11)
        with at(c,890,600):
            spark(c,0,-250,46+6*sin(t*6),YEL);[rr(c,x,-70,90,240,8,hx('F6D96B')) for x in(-150,60)];rr(c,-90,-20,180,190,8,YEL);[poly(c,[(x-10,-70),(x+100,-70),(x+45,-170)],RED) for x in(-150,60)];rr(c,-34,60,68,110,30,DW);text(c,'BUENO',0,16,54,INK)
        g=ease(u,.4,1.4);eus(c,lerp(140,330,g),1420,t,.85,legs='walk' if u<1.6 else 'stand',L=(-90,-80),R=(130,-150),eyes='wide' if u>1.6 else 'happy',mouth='o' if u>1.6 else 'smile',look=(.8,-.2))
        rr(c,560,1010,150,400,14,hx('F47C5A'),12);rr(c,540,960,190,60,14,RED);rr(c,585,1070,100,110,10,hx('CDEBFA'),9);ojos(c,635,1130,18,(-.8,0),t)
        for i in range(7):poly(c,[(545-i*62,1210),(545-(i+1)*62,1210),(545-(i+1)*62,1250),(545-i*62,1250)],RED if i%2==0 else WHITE,7)
        label(c,'PASO OBLIGATORIO:',440,300,pop(u,.35),68,WHITE,INK,-.03);label(c,'SER MALO',400,440,pop(u,1.0),120,RED,WHITE,.02)
def s6(c,t,s):
    m=t>=s[1];bg(c,hx('FF9EB5'),hx('FFE1D2'));cloud(c,160+t*14,520,.7,WHITE,8);floor(c,hx('8C6A86'))
    rr(c,480,190,520,1200,14,hx('5C7FD6'),14);rr(c,450,160,580,50,12,hx('34488A'))
    for i in range(10):
        y=1390-(i+1)*114;f=10==i+1
        for j in range(3):lit=f or(m and i==0);rr(c,590+j*130,y-6+18,86,74,8,YEL if lit else hx('A9C4F5'),8) if not(i==0 and j==0) else rr(c,575,y+8,100,106,8,DW,9)
        text(c,str(i+1),535,y+48,54,WHITE,6)
    if not m:
        for i in range(3):spark(c,520+i*220,250+20*sin(t*5+i),34*abs(sin(t*5+i*2)),WHITE,6)
    p=(t*1.25)%1;h=430*4*p*(1-p);sq=max(0,1-min(p,1-p)*9)
    c.new_path();el(c,250,1385,190,30,INK);[line(c,[(e*150+250,1390),(e*170+250,1440)],16) for e in(-1,1)];el(c,250,1375+12*sq,170,20,hx('8C5BD6'),8)
    eus(c,250,1375-h,t,.72,L=(-120,-300),R=(130,-310),bL=-40,bR=40,eyes='wide' if not m else 'angry',mouth='talk',look=(.8,-.9),sweat=m)
    if not m:label(c,'¡A LA DIEZ!',245,290,pop(t,.3),70,RED,WHITE,-.05)
    else:
        u=t-s[1];q=12*sin(t*9);poly(c,[(400+q,1290),(490+q,1290),(490+q,1255),(560+q,1320),(490+q,1385),(490+q,1350),(400+q,1350)],GRN,10)
        rr(c,560,1130,160,56,12,WHITE,8);text(c,'ENTRADA',640,1158,36,RED);label(c,'EMPIEZA AQUÍ',735,1010,pop(u,.15),76,GRN,WHITE,-.03)
def famoso(c,x,y,t,k,**h):
    guy(c,x,y,t,k,**{**dict(shirt=hx('8C2FC4'),skin=hx('C98A5E'),hair=hx('F4F0E4'),style='curly',beard=True,tie=False,eyes='half',mouth='grin'),**h})
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('3B4A8F'),hx('7E90DA'));floor(c,hx('28336A'));rr(c,210,430,800,640,40,INK,14);c.save();c.new_path();c.rectangle(245,465,730,570);c.clip();c.set_source_rgb(*hx('FFD84D'));c.paint();rays(c,610,800,WHITE,t,14,.5,.5)
        famoso(c,610,1290,t,1.05,L=(-120,-50),R=(170,-250),bR=40);c.restore();rr(c,245,465,730,570,10,None,8);plato(c,800,G-1.05*400-93,.5);tort(c,800,G-1.05*400-93,.44)
        for i in range(4):spark(c,700+i*70,740+30*sin(i*4),34*abs(sin(t*6+i)),WHITE,6)
        rr(c,380,1070,460,40,10,GREY);rr(c,330,1105,560,290,18,WOOD)
        eus(c,215,G+20,t,.95,L=(-60,-120),R=(140,-170),bR=40,eyes='half',mouth='frown',look=(.8,-.6));plato(c,215+133,G-.95*320+20,.42);tort(c,215+133,G-.95*320+12,.42,'fea')
        label(c,'EL FAMOSO',610,290,pop(t,.2),116,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('FFD84D'),hx('FFF2B8'));rays(c,290,900,WHITE,t,14,.3,.5);floor(c,hx('C98A1E'))
        o=ease(u,1.55,.6)
        c.save();c.new_path();c.rectangle(500,0,600,H);c.clip();c.set_source_rgb(*hx('A79AA8'));c.paint();c.new_path();c.rectangle(480,1350,700,700);fs(c,hx('6A5A68'))
        P=[(640,1340),(930,1350),(780,1270),(660,1200),(900,1190),(780,1110),(700,1030),(870,1010),(770,920),(810,830),(770,745)]
        for i,(x,y) in enumerate(P):
            with at(c,x,y+4*sin(t*9+i),-.56 if i%2 else .56,0,.56):sarten(c,0,0,1,[.1,-.15,.2,-.1,.3,-.25][i%6],[hx('4A4248'),hx('6E6268'),hx('3A3438')][i%3])
        for i in range(3):humo(c,640+i*150,900-i*60,1.0,t+i,3,(.35,.32,.38))
        c.restore()
        w=600*(1-o);
        for i in range(6):x=500+w*0+(1100-500)*o+i*w/6;rr(c,x,-20,w/6+6,1420,4,[hx('B3263A'),hx('D23C50')][i%2],9)
        line(c,[(500,-10),(500,1395)],16)
        poly(c,[(180,G),(180,1120),(400,1120),(400,G)],WHITE);plato(c,290,1120,.8);tort(c,290,1100,.75)
        for i in range(5):a=i*1.25+t;spark(c,290+190*cos(a),1000+130*sin(a),30*abs(sin(t*5+i)),WHITE,6)
        label(c,'LO QUE VES',270,300 if o<.1 else 300,pop(u,.1),76,GRN,WHITE,-.03);label(c,'LO QUE NO',790,430,pop(u,2.0),82,INK,WHITE,.03)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('27A6A0'),hx('A9E8DC'));rays(c,540,900,WHITE,t,al=.15);k=pop(t,1.2)
        with at(c,540,910,k,-.03):
            rr(c,-385,-420,800,900,14,(0,0,0,.25),0);rr(c,-400,-440,800,900,14,hx('FFF8E4'),13);rr(c,-365,-405,730,830,8,None,7,hx('D9A83A'));text(c,'PERMISO',0,-310,140,INK);text(c,'para hacerlo MAL',0,-190,78,RED)
            tort(c,0,-10,.95,'fea',t);text(c,'Titular: Eusebio',0,130,60,INK);text(c,'Caduca: cuando salga bien',0,205,50,hx('5A6070'),maxw=660)
            line(c,[(-300,350),(-40,350)],7);n=ease(t,1.6,.6);c.new_path();c.move_to(-290,335)
            for i in range(int(24*n)):c.line_to(-290+i*10,325+26*sin(i*1.3))
            fs(c,None,8,hx('2F5FD0'))
        v=t-2.75
        if v>0:stamp(c,'VÁLIDO',760,1240,1+.9*(1-ease(v,0,.18)),94)
        label(c,'1. DATE PERMISO',540,270,pop(t,1.15),104,GRN,WHITE,-.03)
        if t<1.15:eus(c,540,G+120,t,1.45,L=(-150,-240),R=(150,-240),bL=-40,bR=40,eyes='open',mouth='talk')
    else:
        u=t-s[1];bg(c,hx('E8506A'),hx('FFC1A8'));rays(c,440,850,WHITE,t,18,.2,.2);floor(c,hx('8E2A44'))
        a=u<2.4;eus(c,430 if a else 330,G,t,1.1,L=(-150,-300) if a else (-130,-50),R=(60,-250) if a else (130,-60),bL=-40,bR=60 if a else -30,eyes='closed' if a and u<2 else 'open',mouth='talk' if a else 'smile',hr=.05*sin(t*9) if a else 0,look=(.7,.1))
        if a:
            X,Y=430+66,G-1.1*400;line(c,[(X,Y+40),(X,Y-10)],34);el(c,X+4,Y-30,40,None,GREY)
            perro(c,860,G,.8,t,(-.8,-.6),0,'smile');bubble(c,560,440,860,210,(-90,190),'¡SOY PRINCIPIANTE!',pop(u,.95),104)
        else:
            w=u-2.4
            with at(c,765,900,pop(w,0),.03):
                rr(c,-250,-330,500,700,16,WOOD,13);rr(c,-215,-280,430,610,8,WHITE,8);rr(c,-90,-365,180,70,16,GREY);text(c,'REVISIÓN',0,-215,78,INK)
                for i,q in enumerate(('Brazos','Piernas','Orgullo')):text(c,q,-185,-90+i*140,70,INK,al=0);tick(c,150,-90+i*140,34,pop(w,.15+i*.2,.25),34)
            label(c,'NO DUELE',540,330,pop(w,.5),130,YEL,INK,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('4E8BEA'),hx('C5DEFF'));dots(c,hx('6A9EF0'));rr(c,80,470,920,600,30,WHITE,14);rr(c,80,470,920,130,30,RED,14);text(c,'ESTA SEMANA',540,535,92,WHITE)
        for i,d in enumerate('LMXJVSD'):
            x=80+i*131.4
            if i:line(c,[(x,605),(x,1065)],7,hx('B9C6D8'))
            text(c,d,x+66,680,84,INK);k=pop(t,1.35+i*.17,.25);tort(c,x+66,860+6*sin(t*5+i),.3*k,'fea' if i<4 else 'ok',t,(-1)**i*.1) if k>0 else None
            if k>0:text(c,"15'",x+66,985,60,hx('2F5FD0'))
        floor(c,hx('2B5AB0'));eus(c,800,1430,t,.5,L=(-150,-290),R=(110,-60),bL=-40,eyes='happy',mouth='grin')
        clock(c,330,1250,130,0,t*3,WHITE,YEL);label(c,'2. POCO, PERO DIARIO',540,290,pop(t,.15),88,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F5A15C'),hx('FFDDB5'));floor(c,hx('A55A2A'));rr(c,90,820,820,330,70,hx('6B4BC0'),13)
        for e in(0,1):rr(c,60+e*770,940,130,420,55,hx('7D5CD6'),13)
        rr(c,150,1120,720,220,40,hx('8F70E6'),13)
        with at(c,470,1130,1,.05*sin(t*12)):
            for e in(-1,1):p=sin(t*11+(e>0)*2);limb(c,(e*40,-110),(e*70+30*p,-330-30*p),10*e,42,hx('4A5478'));rr(c,e*70+30*p-44,-385-30*p,88,50,22,hx('3A2A2A'),9)
            rr(c,-105,-190,210,215,60,hx('4A5478'),11)
            for x in(-40,45):rr(c,x-26,-120,52,46,8,None,7)
        rr(c,150,1120,720,40,20,hx('8F70E6'),11)
        for i in range(8):
            q=((u*1.1+i/8)%1);x=470+(-1)**i*(90+q*430);y=1050-760*q+720*q*q;a=q*7+i
            with at(c,x,y,.85,a):
                if i%4==0:rr(c,-70,-60,140,120,34,[RED,YEL][i%8//4],10)
                elif i%4==1:coin(c,0,0,36,.3)
                elif i%4==2:poly(c,[(-50,-30),(40,-50),(60,10),(-30,40)],hx('F2D08F'),9)
                else:line(c,[(-60,0),(60,0)],26);line(c,[(-60,0),(60,0)],11,hx('8FD3F5'))
        perro(c,880,G+40,.8,t,(-.9,-.5 if (u%1.6)<.8 else .3),14,'line',nap=False)
        with at(c,880,G+40-.8*272,1,.05):rr(c,-105,-24,210,56,16,INK,8);[el(c,-70+i*34,4,9,None,[RED,WHITE,WHITE,GRN,YEL][i],0) for i in range(5)]
        label(c,'15 MINUTOS',540,240,pop(u,.05),124,YEL,INK,-.03);label(c,'¿DÓNDE ESTÁ?',400,430,pop(u,1.4),84,WHITE,INK,.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('3FB57A'),hx('C6F2C9'));rays(c,540,900,WHITE,t,al=.15);rr(c,90,560,900,760,40,hx('4A5478'),14)
        N=('FUEGO','SAL','VUELTA','PLATO')
        for i,n in enumerate(N):
            x=205+i*223;on=i==0 and t>1.1;rr(c,x-20,680,40,430,20,INK,0);y=lerp(760,1010,ease(t,1.6,.8)) if i==0 else 800+i*60+0
            rr(c,x-66,y-36,132,72,20,YEL if on else hx('8E97AB'),11);line(c,[(x-36,y),(x+36,y)],8);text(c,n,x,625,54,YEL if on else hx('AEB7CB'));el(c,x,1210,24,None,GRN if on and (t*5)%1<.7 else hx('2C3350'),8)
        x,y=205,lerp(760,1010,ease(t,1.6,.8))
        limb(c,(90,1500),(x+20,y+90),-40,60,SH);el(c,x+20,y+70,48,None,SK);line(c,[(x+18,y+50),(x+8,y+8)],42);line(c,[(x+18,y+50),(x+8,y+8)],24,SK)
        label(c,'3. UNA SOLA COSA',540,290,pop(t,.15),104,GRN,WHITE,-.03);label(c,'CADA VEZ',540,445,pop(t,1.7),84,WHITE,INK,.02)
    elif t<s[2]:
        u=t-s[1]
        if u<1.2:
            cocina(c,t,hx('F7C36A'),hx('FBD287'),hx('B0662A'),False);cocinilla(c,540,1100,t,620);q=ease(u,.3,.5);fuego(c,540,1095,lerp(2.3,.55,q),t);sarten(c,540,lerp(560,960,q),1.0)
            eus(c,160,G,t,.8,L=(-60,-100),R=(150,-150),eyes='wide',mouth='o' if q<.5 else 'smile',look=(.9,-.2));label(c,'MENOS FUEGO',540,290,pop(u,.05),116,RED,WHITE,-.03)
        else:
            v=u-1.2;bg(c,hx('2D4C9E'),hx('9FBCF2'));floor(c,hx('1D3478'));poly(c,[(240,1395),(430,1010),(540,930),(650,1010),(840,1395)],WHITE,13);[el(c,330+(i*83)%430,1330-(i*37)%180,8,None,hx('C5D2E6'),0) for i in range(12)]
            with at(c,560,560,1.05,2.5+.12*sin(t*20)):rr(c,-75,-90,150,210,24,hx('DDF1FA'),12);rr(c,-84,-170,168,90,30,GREY,12);[el(c,-36+i*36,-130,9,None,INK,0) for i in range(3)];text(c,'SAL',0,20,80,RED)
            [el(c,650+20*sin(i*5),700+((t*700+i*47)%300),7,None,WHITE,0) for i in range(10)]
            tort(c,540,1395,.5,'ok',t,0,'f',(0,-1));label(c,'MENOS SAL',540,290,pop(v,.02),120,hx('3FA7D6'),WHITE,.03)
    else:
        u=t-s[2];bg(c,hx('F2647E'),hx('FFCFC2'));dots(c,hx('F57C92'));floor(c,hx('A83350'))
        for r,f in((330,WHITE),(245,RED),(160,WHITE)):el(c,620,820,r,None,f,12)
        el(c,620,820,85,None,YEL,10)
        for x,y,r in((190,560,.3),(960,1210,-.4),(280,1130,.8)):tort(c,x,y,.55,'fea',t,r);line(c,[(x,y+20),(x,y+80+25*sin(t+x))],16,EGG)
        q=cl((u-.35)/.55);x,y=lerp(200,620,q),lerp(1200,850,q)-420*sin(q*pi)
        if u>.3:tort(c,x,y,.62+.2*sin(q*pi),'ok',t,q*6.28)
        eus(c,170,G+60,t,.85,L=(-90,-60),R=(130,-230) if u>.35 else (120,-90),eyes='open' if q<1 else 'happy',mouth='line' if q<1 else 'grin',look=(.9,-.6))
        if q>=1:label(c,'¡AL PLATO!',540,290,pop(u,.9,.2),130,GRN,WHITE,-.03)
        else:label(c,'APUNTAR...',540,290,1,120,INK,WHITE,-.03)
def madre(c,x,y,t,k,**h):
    guy(c,x,y,t,k,**{**dict(shirt=hx('C06BD6'),skin=hx('F0B794'),hair=hx('D5D3DE'),style='melena',glasses=True,tie=False,pants=hx('6B4BC0')),**h})
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('FFB84A'),hx('FFEBC0'));rays(c,540,900,WHITE,t,al=.25);floor(c,hx('C27A20'));eus(c,470,G,t,1.15,L=(-130,-50),R=(150,-370),bR=30,eyes='open',mouth='talk',look=(.5,-.5));bubble(c,820,580,330,190,(-90,140),'¿Hola?\n¿Alguien?',pop(t,.5),66)
        label(c,'4. PREGUNTA',540,290,pop(t,.15),120,GRN,WHITE,-.03)
    else:
        u=t-s[1];ang=u>2.75;bg(c,hx('5BC0DE'),hx('CDF0FA'))
        c.save();c.new_path();c.move_to(600,-10);c.line_to(1100,-10);c.line_to(1100,1950);c.line_to(440,1950);c.close_path();c.clip();c.set_source_rgb(*(hx('F0506E') if ang else hx('F7A8C4')));c.paint();rays(c,820,900,WHITE,t*(5 if ang else 1),16,.2,.25);c.restore();line(c,[(600,-10),(440,1950)],18)
        sh=9*sin(t*45) if ang else 0
        madre(c,800+sh,1500,t,1.05,L=(-128,-330) ,R=(150,-250) if ang else(110,-60),bL=-20,bR=40,eyes='angry' if ang else 'open',mouth='talk',look=(-.7,0));rr(c,800+sh-160,1500-1.05*545,46,150,14,INK,9)
        bl=ease(u,2.8,.3);eus(c,235-30*bl,1500,t,.95,hat=not ang,L=(-90,-60),R=(118,-320),bR=20,eyes='open' if not ang else 'wide',mouth='smile' if not ang else 'wavy',look=(.7,0),lean=-.12*bl,sweat=ang);rr(c,235-30*bl+112-(40*bl),1500-.95*545,42,140,14,INK,9)
        if ang:gorro(c,170-140*bl,760-240*ease(u,2.8,.7),.95,-2.4*ease(u,2.8,.9))
        if not ang:
            q=ease(u,1.0,.9);L=60+620*q
            if u>.9:rr(c,350,470,400,L*.62,10,hx('FFF8E4'),10);c.save();c.new_path();c.rectangle(350,470,400,L*.62-12);c.clip();text(c,'RECETA',550,530,80,RED);[(text(c,q_,390,620+i*62,52,INK,al=0)) for i,q_ in enumerate(('Huevos','Patatas','Paciencia','Más patatas'))];c.restore()
            label(c,'LLAMA A TU MADRE',540,290,pop(u,.05),96,YEL,INK,-.03)
        else:bubble(c,560,420,900,310,(210,250),'¡¿Y TÚ POR QUÉ\nNO LLAMAS NUNCA?!',pop(u,2.8,.25)*(1+.015*sin(t*40)),100,WHITE,RED)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('F2743B'),hx('FFD98A'));rays(c,540,900,YEL,t,18,.5,.5);floor(c,hx('A83E1E'));eus(c,540,G,t,1.25,L=(-130,-40),R=(140,-330),bR=30,eyes='angry',mouth='smile',brow=8);sarten(c,540+1.25*140,G-1.25*500,.7,-pi/2+.05*sin(t*8));label(c,'¡EL REGRESO!',540,270,pop(t,.2),130,INK,YEL,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('2C8FB8'),hx('A8E0EE'));dots(c,hx('3C9FC6'));rr(c,90,480,900,720,20,hx('F3DDA6'),16);[line(c,[(90+i*150,490),(90+i*150,1190)],5,hx('D9BC78')) for i in range(1,6)];[line(c,[(100,480+i*144),(980,480+i*144)],5,hx('D9BC78')) for i in range(1,5)]
        tort(c,560,860,2.0*pop(u,.1),'fea',t,-.06)
        c.set_dash([24,20]);n=ease(u,.7,1.2);P=[(290,900),(400,800),(520,870),(640,760),(760,830)];m=max(2,int(1+4*n)+0);line(c,P[:m],13,RED);c.set_dash([])
        if n>.95:X_(c,770,830,34,1,30)
        with at(c,880,1090,1,.3*sin(t*2)):el(c,0,0,62,None,WHITE,9);poly(c,[(-15,0),(0,-48),(15,0)],RED,5);poly(c,[(-15,0),(0,48),(15,0)],GREY,5)
        perro(c,240,G+70,.95,t,(.6,-.8),16,'line',nap=False)
        with at(c,240,G+70-.95*440):el(c,0,0,150,26,hx('D9B36A'),10);c.new_path();c.arc(0,-4,86,pi,0);c.close_path();fs(c,hx('E9C888'),10);line(c,[(-84,-14),(84,-14)],16,DW)
        label(c,'TORTILLA Nº 9',540,290,pop(u,.05),112,INK,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('F27BA5'),hx('FFE0EA'));rays(c,640,1010,YEL,t,16,.3,.6);floor(c,hx('B04A75'));eus(c,300,G,t,1.1,L=(-80,-290),R=(80,-290),bL=-70,bR=70,eyes='wide' if u<1.3 else 'happy',mouth='o' if u<1.3 else 'grin',look=(.8,.3))
        for e in(-1,1):
            if u>1.3:q=(t*1.4+(e>0)*.5)%1;el(c,300+e*105,860+q*190,13,20,hx('6EC8F5'),6)
        rr(c,600,1150,360,250,14,WHITE);plato(c,780,1140,1.0);tort(c,780,1130-20*abs(sin(t*4)),1.0*pop(u,.15),'ok',t,0,'s' if u>1.3 else None)
        for i in range(6):a=i*1.05+t;spark(c,780+280*cos(a),1000+190*sin(a),36*abs(sin(t*5+i)),WHITE,7)
        label(c,'TORTILLA Nº 20',540,290,pop(u,.05),112,GRN,WHITE,-.03)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('FFD36B'),hx('FFF0C8'));floor(c,hx('C98A3A'),1300)
        for i in range(12):poly(c,[(i*96-20,450+30*sin(i)),(i*96+60,450+30*sin(i+1)),(i*96+20,530)],[RED,TEAL,YEL,hx('8C5BD6')][i%4],7)
        eus(c,540,1330,t,1.0,L=(-110,-215),R=(110,-215),bL=-40,bR=40,eyes='happy',mouth='grin')
        madre(c,205,1390,t,.85,L=(-60,-100),R=(90,-280+20*sin(t*14)),bR=40,eyes='happy',mouth='grin')
        guy(c,880,1390,t,.85,L=(-90,-280+20*sin(t*14+1)),R=(60,-100),bL=-40,shirt=hx('F58A2B'),tie=False,skin=hx('8A5638'),hair=INK,style='curly',eyes='happy',mouth='talk',seed=2)
        rr(c,-30,1190,1140,60,10,WHITE,12);rr(c,-10,1240,1100,300,0,RED,12)
        for i in range(8):rr(c,i*150,1246,74,290,0,WHITE,0)
        plato(c,540,1165,1.05);tort(c,540,1155,1.05);[humo(c,470+i*140,1070,.4,t+i,3,(1,1,1)) for i in range(2)]
        label(c,'¡DOMINGO!',540,260,pop(t,.15),130,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('4FBF8B'),hx('D3F5DD'));rays(c,540,1000,WHITE,t,al=.25);floor(c,hx('1F7A52'));perro(c,430,G+10,1.4,t,(.5,0),0,'smile',belly=1.3,eyes='happy')
        for i in range(2):
            k=pop(u,.15+i*.3,.25)
            if k>0:plato(c,850,G+10-i*46,.72*k)
        bubble(c,560,470,860,210,(-90,170),'Felicite al encargado',pop(u,.55),88)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('5B6FE0'),hx('C9D3FF'));rays(c,900,500,YEL,t,14,.2,.35)
        for i in range(4):
            x=20+i*265;y=1290-i*170;rr(c,x,y,300,1960-y,8,[hx('E8413C'),hx('F58A2B'),hx('FFC928'),hx('3DB865')][i],12);text(c,('MALO','REGULAR','MEJOR','BUENO')[i],x+135,y+70,62,WHITE,7,maxw=230)
        for i in range(4):
            x=155+i*265;y=1290-i*170
            tort(c,x,y+185,.5,('negra','fea','fea','ok')[i],t) if y+185<1500 or True else None
        p=cl((t-.3)/2.5)*3;i=min(2,int(p));f=p-i if p<3 else 1;f=cl(f*1.4);x=155+(i+f)*265;y=1290-(i+f)*170-110*sin(f*pi)
        eus(c,min(x,930),y,t,.62,L=(-120,-250) if p>=3 else(-110,-90),R=(120,-250) if p>=3 else (110,-90),bL=-40,bR=40,eyes='happy' if p>=3 else 'open',mouth='grin' if p>=3 else 'line',look=(.8,-.4))
        label(c,'ANTES FUE MALO',430,250,pop(t,.9),96,INK,WHITE,-.03);label(c,'Y SIGUIÓ',330,400,pop(t,1.95),110,GRN,WHITE,.02)
    else:
        u=t-s[1];bg(c,hx('E8413C'),hx('FFB08A'));rays(c,540,1000,YEL,t,16,.25,.35);floor(c,hx('8E1F2A'));fall=u>1.75;eus(c,540,G,t,1.15,L=(-150,-60),R=(170,-250) if not fall else (150,-60),bR=30,eyes='open' if not fall else ('closed' if u<2.1 else 'half'),mouth='smile' if u<1.75 else 'line',look=(0,-.2),hr=0)
        label(c,'¿Y TÚ?',540,260,pop(u,.05)*(1+.02*sin(t*6)),180,YEL,INK,-.04);label(c,'¿A QUÉ TE ATREVES?',540,1440,pop(u,.6),88,WHITE,INK,.02)
        if u>1.35:
            q=cl((u-1.35)/.4);sq=1+.25*math.exp(-(u-1.75)*7)*cos((u-1.75)*22) if fall else 1
            with at(c,540,lerp(-150,640,q*q),1,0):tort(c,0,0,.95*sq,'fea',t,.03)
            if fall:
                for i in range(8):a=i*.8;w=u-1.75;el(c,540+cos(a)*520*w,660+sin(a)*400*w+900*w*w,15,None,EGG,6) if w<.7 else None
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
