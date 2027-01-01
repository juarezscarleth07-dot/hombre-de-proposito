from kit import *
import kit
from esc import floor,G
KEY=set('cocina qué quédate final ibas nicanor nevera tampoco huevo mamá teléfono sal basura llaves cabeza cuarenta pestañas música doble mitades rana salto cae primero alta martillo raro segundo sola mesa vista tercero papel apúntala espera cuarto cuesta veinte minutos probó mejor madre enfermo gafas frente tú cuántas'.split())
SK=hx('F2B48C');HR=hx('2C3350');ROBE=hx('C23A78');LAP=hx('FFC4D6');PAN=hx('7FB2E5');FR=hx('FFC928');WOOD=hx('A5653A');ICE=hx('DDF3FA');MINT=hx('9BE3D0')
_poly=kit.poly;_head=kit.head
def _bata(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        _poly(c,[(-46,-216),(46,-216),(0,-62)],WHITE,8)
        for e in(-1,1):_poly(c,[(e*34,-222),(e*86,-210),(e*70,-140),(0,-40),(0,-66)],LAP,8)
        line(c,[(0,-40),(0,10)],8);rr(c,-104,-40,208,34,10,LAP,8)
        for e in(-1,1):line(c,[(6,-22),(6+e*24,32)],24);line(c,[(6,-22),(6+e*24,32)],11,LAP)
        el(c,6,-23,17,None,LAP,7);return
    _poly(c,p,f,lw,st,close)
def gafas(c,x,y,k=1,r=0,al=.85):
    if k<=0:return
    with at(c,x,y,k,r):
        for e in(-1,1):
            line(c,[(e*100,-4),(e*124,10)],22);line(c,[(e*100,-4),(e*124,10)],9,FR)
            rr(c,e*56-46,-38,92,76,32,(.72,.94,1,al),26);rr(c,e*56-46,-38,92,76,32,None,13,FR);line(c,[(e*56-20,-14),(e*56-4,-24)],8,WHITE)
        line(c,[(-12,-4),(12,-4)],22);line(c,[(-12,-4),(12,-4)],10,FR)
def nhead(c,x,y,t,k=1,r=0,gaf=True,gr=0,**q):
    q={**dict(skin=SK,hair=HR,must=True),**q,'style':'none'}
    with at(c,x,y,k,r):
        for e in(-1,1):
            for a,b,d in((132,-44,44),(146,8,42),(128,52,34)):el(c,e*a,b,d,None,HR,10)
    _head(c,x,y,t,k=k,r=r,**q)
    with at(c,x,y,k,r):
        curve(c,(0,-160),(-10,-225),(34+6*sin(t*6),-215),8,HR);curve(c,(-14,-160),(-44,-215),(-46+6*sin(t*5),-222),8,HR)
        if gaf:gafas(c,0,-118,.92,gr)
def nic(c,x,y,t,k=1,**h):
    kit.poly=_bata;kit.head=nhead
    try:guy(c,x,y,t,k,**{**dict(shirt=ROBE,pants=PAN,skin=SK,hair=HR),**h})
    finally:kit.poly=_poly;kit.head=_head
def busto(c,x,y,w,f=ROBE,l=LAP):
    c.new_path();c.move_to(x-w*.28,y);c.curve_to(x-w*.62,y+10,x-w*.55,y+250,x-w*.55,2100);c.line_to(x+w*.55,2100);c.curve_to(x+w*.55,y+250,x+w*.62,y+10,x+w*.28,y);c.close_path();fs(c,f,14)
    poly(c,[(x-w*.24,y+4),(x+w*.24,y+4),(x,y+w*.62)],WHITE,9)
    for e in(-1,1):poly(c,[(x+e*w*.2,y+2),(x+e*w*.42,y+14),(x+e*w*.32,y+w*.34),(x,y+w*.78),(x,y+w*.62)],l,10)
    line(c,[(x,y+w*.78),(x,2100)],10)
def ojos(c,x,y,k=1,look=(0,0),d=30,t=0,tr=False):
    for e in(-1,1):
        el(c,x+e*d*k,y,22*k,26*k,WHITE,7);el(c,x+e*d*k+look[0]*9*k,y+look[1]*10*k,10*k,None,INK,0)
        if tr:line(c,[(x+e*d*k-e*20*k,y-38*k),(x+e*d*k+e*18*k,y-30*k)],8)
def cocina(c,t,a='FFD27A',b='FFF0C4',y=1240):
    bg(c,hx(a),hx(b))
    for i in range(8):
        for j in range(9):rr(c,i*145-20,j*145-20,133,133,12,(1,1,1,.28),0)
    rr(c,-30,y,1140,800,0,hx('3FA69A'),12);rr(c,-40,y-34,1160,54,14,hx('FFF5DC'),12)
    for i in range(3):rr(c,30+i*350,y+60,320,500,22,hx('58BFB2'),10);line(c,[(150+i*350,y+100),(230+i*350,y+100)],16)
def nevera(c,x,y,k,t,cara='normal',look=(0,0),r=0):
    """(x,y)=base centro"""
    with at(c,x,y,k,r):
        for e in(-1,1):rr(c,e*110-26,-20,52,30,6,INK,0)
        rr(c,-170,-640,340,625,46,MINT,14);line(c,[(-170,-240),(170,-240)],11);line(c,[(128,-400),(128,-280)],24);line(c,[(128,-400),(128,-280)],10,GREY);line(c,[(128,-205),(128,-130)],24);line(c,[(128,-205),(128,-130)],10,GREY)
        ojos(c,-10,-500,1.35,look,38)
        c.new_path()
        if cara=='o':el(c,-10,-405,20,24,hx('7A1F2B'),9)
        elif cara=='mal':c.arc(-10,-370,40,1.2*pi,1.8*pi);fs(c,None,11)
        else:c.arc(-10,-440,44,.15*pi,.85*pi);fs(c,None,11)
        rr(c,-120,-180,70,80,4,YEL,7,INK);line(c,[(-105,-150),(-66,-150)],6);line(c,[(-105,-128),(-80,-128)],6)
def huevo(c,x,y,k=1,t=0,cara='feliz',r=0):
    if k<=0:return
    with at(c,x,y,k,r):
        c.new_path();c.move_to(-170,10);c.curve_to(-190,-90,-70,-110,-10,-85);c.curve_to(60,-130,190,-70,165,10);c.curve_to(190,90,60,90,10,75);c.curve_to(-70,110,-170,90,-170,10);c.close_path();fs(c,WHITE,12)
        el(c,0,-8,78,66,hx('FFB81F'),10);el(c,-34,-42,15,10,WHITE,0)
        for e in(-1,1):
            if cara=='amor':
                with at(c,e*28,-12,.34+.04*sin(t*12)):corazon(c)
            elif cara=='feliz':c.new_path();c.arc(e*28,-8,14,1.1*pi,1.9*pi);fs(c,None,8)
            else:el(c,e*28,-14,13,16,WHITE,6);el(c,e*28,-12,6,None,INK,0)
        c.new_path();c.arc(0,6,20,.12*pi,.88*pi);fs(c,None,8)
        for e in(-1,1):el(c,e*54,12,11,8,(1,.35,.3,.6),0)
def corazon(c,f=RED):
    c.new_path();c.move_to(0,50);c.curve_to(-90,-10,-50,-70,0,-28);c.curve_to(50,-70,90,-10,0,50);c.close_path();fs(c,f,18)
def sarten(c,x,y,k,t,cara=None,r=0,flip=1):
    with at(c,x,y,k*flip,r*flip,k):
        line(c,[(200,0),(430,-50)],58);line(c,[(200,0),(430,-50)],32,hx('7A3B22'))
        el(c,0,8,240,96,hx('2F3340'),14);el(c,0,-6,212,76,hx('555B6E'),8)
        if cara:huevo(c,0,-22,.95,t,cara)
def martillo(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):
        line(c,[(0,140),(0,-110)],50);line(c,[(0,140),(0,-110)],28,hx('D08A45'));rr(c,-110,-180,170,92,18,GREY,12);poly(c,[(58,-172),(130,-150),(152,-96),(58,-100)],GREY,12);rr(c,-132,-190,36,112,10,hx('6E7688'),10)
def bolsa(c,x,y,k,t,cara=True,r=0):
    with at(c,x,y,k,r):
        c.new_path();c.move_to(-30,-150);c.curve_to(-160,-110,-150,60,-110,80);c.line_to(110,80);c.curve_to(150,60,160,-110,30,-150);c.close_path();fs(c,hx('4B5570'),12)
        poly(c,[(-30,-150),(-62,-205),(0,-180),(60,-208),(30,-150)],hx('4B5570'),11);line(c,[(-32,-150),(32,-150)],18,RED)
        if cara:ojos(c,0,-40,1,(-.4,-.6));line(c,[(-20,22),(22,22)],9)
def llaves(c,x,y,k=1,r=0,ojo=True):
    with at(c,x,y,k,r):
        el(c,0,0,46,None,None,22);el(c,0,0,46,None,None,9,YEL)
        for a,f in((-.35,YEL),(.3,GREY)):
            with at(c,0,40,1,a):rr(c,-13,20,26,120,6,f,9);rr(c,10,90,28,18,4,f,7);rr(c,10,118,20,16,4,f,7);el(c,0,18,36,None,f,9);el(c,0,18,11,None,INK,0)
def ventana(c,x,y,w,h,tit,col,fn=None,k=1,r=0):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-w/2,-h/2-44,w*.62,80,22,col,10);text(c,tit,-w/2+w*.31,-h/2-18,34,WHITE,maxw=w*.5)
        rr(c,-w/2,-h/2,w,h,16,WHITE,10)
        if fn:fn()
def sobre(c,x,y,k,t,r=0,ab=0):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-250,-160,500,330,18,hx('FFE3A3'),14)
        if ab>0:poly(c,[(-244,-154),(0,-154-170*ab),(244,-154)],hx('F2C466'),13)
        else:
            poly(c,[(-244,-154),(0,40),(244,-154)],hx('F2C466'),13);el(c,0,30,56,None,RED,11);text(c,'?',0,30,76,WHITE)
        text(c,'A QUÉ IBAS',0,125,58,INK)
def cable_tel(c,x,y,k,t,r=0,f=RED):
    with at(c,x,y,k,r):
        c.new_path();c.arc(0,90,118,1.14*pi,1.86*pi);fs(c,None,52);c.new_path();c.arc(0,90,118,1.14*pi,1.86*pi);fs(c,None,32,f)
        for e in(-1,1):rr(c,e*104-38,16,76,58,18,f,10)
def madre(c,x,y,t,k=1,**q):
    el(c,x,y-205*k,74*k,62*k,hx('D9DCE8'),11);head(c,x,y,t,k=k,**{**dict(skin=SK,hair=hx('D9DCE8'),style='melena',glasses=True,blush=True),**q})
def s1(c,t,s):
    B=s[1]
    if t<.8:
        cocina(c,t);rays(c,540,860,WHITE,t,16,.5,.22);nevera(c,960,1260,1.05,t,look=(-1,0));j=.05*sin(t*9)
        busto(c,520,1120,520)
        nhead(c,500,900,t,1.85,j,eyes='wide',mouth='wavy',look=(sin(t*11+1),-.2))
        limb(c,(820,1440),(790,980),60,76,ROBE);el(c,770+10*sin(t*25),880,54,None,SK)
        for i,(x,y) in enumerate(((120,560),(880,520),(130,1060))):text(c,'?',x,y+14*sin(t*9+i*2),200,[RED,hx('8C5BD6'),hx('2F8FC9')][i],12)
        label(c,'¿A QUÉ VENÍA?',540,270,1+.03*sin(t*20),122,RED,WHITE,-.03)
    elif t<1.6:
        u=t-.8;cocina(c,t,'8FD8F5','DDF6FF');nevera(c,160,1260,1,t,'mal',(1,-.1));nevera(c,0,0,.001,t)
        nic(c,540,1480,t,1.3,L=(-170,-120),R=(170,-120),bL=-60,bR=60,eyes='wide',mouth='o',look=(1 if u>.4 else -1,0),hr=.1*(1 if u>.4 else -1))
        rr(c,770,1040,270,180,40,GREY,13);ojos(c,900,1120,1.2,(-1,-.5),36);[rr(c,x,985-20*abs(sin(t*8)),80,90,16,hx('E0A35F'),9) for x in(815,920)];rr(c,770,1060,270,160,40,GREY,0);ojos(c,905,1130,1.2,(-1,-.5),36)
        label(c,'TE MIRAN TODOS',540,270,pop(t,.72,.2),104,INK,WHITE,.02)
    elif t<B:
        u=t-1.6;bg(c,hx('F58A2B'),hx('FFD98A'));z=1+.1*u
        with at(c,540,1080,z):
            nhead(c,0,60,t,2.1,0,eyes='half',mouth='line',gaf=False);rr(c,-210,-330,420,250,110,hx('FFE9BF'),14)
            c.save();c.new_path();c.rectangle(-200,-325,400,240);c.clip();c.new_path();c.rectangle(-220,-130,440,80);fs(c,hx('E0A85A'),8);rr(c,112,-220,34,110,16,GRN,8);rr(c,78,-190,40,24,12,GRN,8)
            x=-190+u*360;r_=36
            with at(c,x,-150-26*abs(sin(t*9)),1,t*9):el(c,0,0,r_,None,hx('C98F4A'),8);[curve(c,(-26,i*14-14),(0,i*18-18),(26,14-i*14),6) for i in range(3)]
            c.restore()
        label(c,'CABEZA VACÍA',540,290,pop(t,1.5,.2),124,YEL,INK,-.03)
    elif t<3.15:
        u=t-B;bg(c,hx('E8413C'),hx('FF9A7A'));rays(c,540,900,WHITE,t,16,.6,.2);nic(c,540,1560,t,1.45,L=(-130,-60),R=(70,-150),eyes='open',mouth='talk',look=(0,0))
        k=.9+.5*ease(u,0,.25)
        with at(c,690,1120,k,.05*sin(t*14)):
            for i in range(4):rr(c,-82+i*42,-190+(18 if i in(0,3) else 0),40,170,20,SK)
            rr(c,-90,-60,176,150,46,SK);rr(c,-120,-40,54,110,26,SK)
        label(c,'¡QUÉDATE!',540,290,pop(t,B-.1,.2),160,YEL,INK,-.04)
    else:
        u=t-3.15;bg(c,hx('5B3FB8'),hx('B79BF2'));rays(c,540,900,YEL,t,18,.5,.25);nic(c,300,1480,t,1.05,L=(-120,-50),R=(190,-190),bR=40,eyes='wide' if u>1.2 else 'open',mouth='smile',look=(1,-.2))
        sobre(c,700,930,pop(t,3.08,.28)*(1+(.06*sin(t*9) if u>1.2 else 0)),t,.06*sin(t*5+1))
        label(c,'AL FINAL TE LO DIGO',540,290,pop(t,3.1,.22),96,INK,YEL,-.02)
        if u>1.2:[spark(c,x,y,44*abs(sin(t*7+i)),YEL) for i,(x,y) in enumerate(((430,700),(960,680),(980,1180),(560,1190)))]
def s2(c,t,s):
    if t<s[1]:
        bg(c,ICE,hx('B5E4F2'));rr(c,40,330,1000,1160,40,WHITE,14);rr(c,80,370,920,1080,26,hx('CDEFF9'),8);el(c,540,820,420,None,(1,1,.75,.5),0)
        nhead(c,540,850,t,1.6,.06*sin(t*3),eyes='wide',mouth='o',look=(sin(t*4),.5));rr(c,300,1060,480,160,90,ROBE,13)
        for e in(-1,1):el(c,540+e*330,1130,50,None,SK)
        for y in(1160,1420):rr(c,60,y,960,30,8,(.75,.93,1,.95),9)
        # comida mirona
        rr(c,110,1000,130,160,18,hx('7AC74F'),11);rr(c,130,965,90,40,10,RED,9);ojos(c,175,1080,.8,(.8,-.7))
        poly(c,[(820,1160),(990,1160),(990,1060),(820,1110)],YEL,11);ojos(c,925,1118,.62,(-.8,-.7))
        for i,x in enumerate((180,370,560)):
            el(c,x,1355,70,62,[RED,GRN,ORG][i],11);ojos(c,x,1345,.75,(.3-.3*i,-1),28)
        rr(c,720,1270,230,148,30,WHITE,11);rr(c,710,1250,250,40,16,hx('2F8FC9'),10);ojos(c,835,1345,.9,(-.5,-1))
        label(c,'¿ME AYUDAS?',540,240,pop(t,.1),118,hx('2F6FB5'),WHITE,-.03)
    else:
        u=t-s[1];cocina(c,t,'F58AB0','FFDCE8',1290);sw=.06*sin(t*7)
        for e in(-1,1):limb(c,(680+e*210,1000),(680+e*300,820-30*abs(sin(u*5))),e*60,34,MINT);el(c,680+e*300,810-30*abs(sin(u*5)),34,None,WHITE,9)
        nevera(c,680,1480,1.25,t,'mal',(-.9,0),sw);nic(c,220,1500,t,.95,L=(-110,-50),R=(120,-60),eyes='half',mouth='frown',look=(.9,-.3))
        bubble(c,420,480,560,190,(190,170),'A mí no me mires',pop(u,.15),70)
        label(c,'NI IDEA',540,270,pop(u,.5),130,INK,YEL,-.03)
def s3(c,t,s):
    if t<s[1]:
        cocina(c,t,'8FD8F5','DDF6FF');nic(c,500,1500,t,1.2,L=(-190,-130),R=(128,-292),bL=-30,bR=70,eyes='open',mouth='talk',look=(sin(t*6),.3),sweat=True)
        cable_tel(c,500+1.2*150,1500-1.2*480,.8,t,1.45);rr(c,40,1190,520,60,16,INK);sarten(c,270,1150,.9,t,'feliz',.03*sin(t*18),-1)
        for i in range(4):q=(t*1.4+i/4)%1;c.new_path();x=180+i*60;c.move_to(x,1060-q*160);c.curve_to(x+26,1030-q*160,x-26,1000-q*160,x,970-q*160);fs(c,None,10,(1,1,1,1-q))
        label(c,'1 HUEVO',320,270,pop(t,.1),104,WHITE,INK,-.04);label(c,'+ 1 MADRE',660,420,pop(t,1.0),104,RED,WHITE,.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F25C8A'),hx('FFC9D6'));rays(c,620,1100,WHITE,t,16,.3,.2);rr(c,-40,1330,1160,700,0,hx('FFF5DC'),12)
        sarten(c,660,1240,1.35,t,'amor',0,1)
        nhead(c,290,800,t,1.35,.3,eyes='happy',mouth='whistle' if u<.6 else 'smile',blush=True);busto(c,150,930,380);rr(c,-40,1330,1160,700,0,hx('FFF5DC'),12) if 0 else None;nhead(c,290,800,t,1.35,.3,eyes='happy',mouth='o',blush=True)
        for i in range(5):
            q=(u*.8+i/5)%1
            with at(c,500+q*200+30*sin(i*3+t*4),1000-q*330,.5+.5*q,.3*sin(t*3+i)):corazon(c)
        bubble(c,620,420,640,170,(-200,180),'¡Te quiero, mamá!',pop(u,.1,.25),78)
    else:
        u=t-s[2];bg(c,hx('3FB8C9'),hx('C9F2F5'));rr(c,-40,1400,1160,700,0,hx('FFF5DC'),12);ach=u>.75
        def scr():bg(c,hx('FFD98A')) if 0 else rr(c,-300,-400,600,800,0,hx('FFD98A'),0);madre(c,0,60+(22*sin(t*40) if ach else 0),t,1.25,eyes='closed' if ach else 'wide',mouth='o' if ach else 'line',look=(0,-1))
        phone(c,430,1010,520,760,1,.05,WHITE,scr)
        sh=30*sin(t*22)
        limb(c,(1180,900),(890,640+sh),-60,80,ROBE)
        with at(c,760,600+sh,1.25,-2.3):rr(c,-60,-100,120,190,26,WHITE,12);rr(c,-62,-130,124,60,24,GREY,11);text(c,'SAL',0,20,56,INK);[el(c,a,-112,6,None,INK,0) for a in(-24,0,24)]
        el(c,880,650+sh,52,None,SK)
        for i in range(22):q=(t*1.9+i*.37)%1;rr(c,640-(i*53)%330+q*-20,700+q*380,16,16,3,WHITE,5)
        label(c,'¡ACHÍS!' if ach else 'UN POCO DE SAL',500,300,pop(u,.8 if ach else .05,.2),150 if ach else 104,RED if ach else INK,WHITE,-.04)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('6FC2E8'),hx('E0F6FF'));cloud(c,220+t*20,430,.8,WHITE,8);cloud(c,860+t*14,540,.6,WHITE,8);floor(c,hx('7D8798'),1380)
        x=900
        with at(c,x-60,1390,1):
            rr(c,-170,-430,340,420,30,GRN,14);[el(c,e*110,0,34,None,INK,0) for e in(-1,1)];ojos(c,0,-300,1.5,(-1,0),38);el(c,0,-180,70,34+10*sin(t*9),hx('7A1F2B'),11)
            with at(c,-170,-440,1,-.5-.1*sin(t*9)):rr(c,0,-40,350,44,16,hx('2E8A4B'),12)
        xx=180+t*95;nic(c,xx,1400,t,1.0,legs='walk',spd=11,L=(-110-30*sin(t*11),-60),R=(120,-60),eyes='happy',mouth='whistle');bolsa(c,xx+125,1390-130,.85,t,True,.1*sin(t*11))
        label(c,'MISIÓN: BASURA',540,270,pop(t,.1),108,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('E8A15A'),hx('FFD9A3'))
        for i in range(12):
            for j in range(5):rr(c,j*240-(i%2)*120-10,130*i-10,228,118,8,hx('EDB06C'),0)
        floor(c,hx('7D8798'),1400);rr(c,520,520,440,885,20,hx('7A3B22'),16);rr(c,560,560,360,845,14,hx('2F8FC9'),11);el(c,620,1010,24,None,YEL,9);rr(c,630,620,220,290,16,hx('FFF1B8'),11)
        line(c,[(740,640),(740,690)],10);llaves(c,740+0,700,.95,.14*sin(t*6))
        for a,b in(((650,880),(700,820)),):line(c,[a,b],8,WHITE)
        nic(c,270,1480,t,1.15,L=(-130,-40),R=(150,-60),eyes='wide' if u>.9 else 'happy',mouth='o' if u>.9 else 'smile',look=(.9,-.1),sweat=u>.9);bolsa(c,270+1.15*150,1400,.95,t,True,.05*sin(t*5))
        if u>1.1:
            k=pop(u,1.1);el(c,740,770,175*k,None,None,16,RED) 
            label(c,'¡CLIC!',540,270,k,160,RED,WHITE,-.04)
        else:label(c,'YA ESTOY AQUÍ',540,270,pop(u,.05),110,WHITE,INK,-.03)
CT=[hx('E8413C'),hx('F58A2B'),hx('3DB865'),hx('2F8FC9'),hx('8C5BD6'),hx('E0528F')]
def s5(c,t,s):
    M=s[1]+3.2
    if t<s[1]:
        bg(c,hx('FFC928'),hx('FFF0B0'));dots(c,hx('FFD65A'));nhead(c,540,960,t,1.9,.08*sin(t*8),eyes='closed',mouth='wavy');label(c,'¿QUÉ LE PASA?',540,300,pop(t,.0,.2),126,INK,WHITE,-.03)
    elif t<M:
        u=t-s[1];bg(c,hx('2F4FA8'),hx('8FB0F2'));busto(c,540,1350,430);nhead(c,540,1200,t,1.35,.03*sin(t*9),eyes='wide',mouth='wavy',look=(sin(t*7),-1),sweat=True)
        T_=['Cena','Trabajo','Fútbol','¿Cerré?','Lunes','Gafas','Coche','Mamá','Vídeos','Nevera','Calcetín','Ideas','Pan','Pared','Grifo']
        n=15
        for i in reversed(range(n)):
            a=pi+ (i%5+.5)/5*pi;R=330+ (i//5)*195;kx=pop(u,.05+i*.13,.25);x=540+R*1.0*cos(a)*(.95);y=1010+R*.9*sin(a)
            ventana(c,cl(x,140,940),max(y,430),230,130,T_[i],CT[i%6],lambda i=i:(line(c,[(-80,0),(60,0)],9,GREY),line(c,[(-80,30),(20,30)],9,GREY)),kx,.07*sin(t*3+i))
        label(c,f'{int(1+39*cl(u/2.3))} PESTAÑAS',540,260,pop(u,.05),120,YEL,INK,-.03)
    else:
        u=t-M;bg(c,hx('E0528F'),hx('FFC2D8'));rays(c,620,800,YEL,t,18,.8,.3);floor(c,hx('8E2A5C'),1420)
        def tuba():
            j=12*sin(t*14);rr(c,-262,-170,524,350,6,hx('FFF1B8'),0);line(c,[(-150,60),(40,60+j)],44);line(c,[(-150,60),(40,60+j)],24,YEL);poly(c,[(30,30+j),(180,-90),(180,170),(30,92+j)],YEL,11);ojos(c,-70,-30+j,1.1,(.5,0),30);line(c,[(-110,90),(-130,160)],14);line(c,[(-40,90),(-20,160)],14)
        ventana(c,650,830,560,400,'¿¿CUÁL ES??',hx('8C5BD6'),tuba,pop(u,.0,.25),.05*sin(t*8))
        nic(c,250,1500,t,1.0,L=(-135,-310),R=(135,-310),bL=-70,bR=70,eyes='closed' if (u*1.1)%1<.5 else 'angry',mouth='frown')
        for i in range(5):q=(t*.7+i/5)%1;note(c,780+150*sin(i*2+q*3),620-q*260+40*(i%2),1.5*min(1,(1-q)*3,q*6),[RED,hx('8C5BD6')][i%2])
        label(c,'TURURÚ, TURURÚ',540,260,pop(u,.15),100,INK,YEL,-.03)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('3DB865'),hx('BDF0C4'));rays(c,540,900,WHITE,t,16,.2,.2);floor(c,hx('226B3C'),1400)
        nic(c,540,1480,t,1.15,L=(-230,-250),R=(230,-250),bL=-30,bR=30,eyes='open',mouth='grin',look=(sin(t*6),-.6))
        for e,f in((-1,0),(1,1)):
            x=540+e*265;y=1480-1.15*400-85+20*sin(t*7+e);el(c,x,y+40,120,24,WHITE,10)
            if f:martillo(c,x,y-40,.7,.3*sin(t*9))
            else:huevo(c,x,y-10,.75,t)
        label(c,'¿EL DOBLE?',540,300,pop(t,.9),140,YEL,INK,-.03);X_(c,540,300,100,pop(t,1.9,.25),60)
    else:
        u=t-s[1];c.save();c.new_path();c.rectangle(0,0,540,H);c.clip();bg(c,hx('5CC8E0'),hx('D5F5FB'));c.restore();c.save();c.new_path();c.rectangle(540,0,540,H);c.clip();bg(c,hx('F58A2B'),hx('FFDDA3'));c.restore()
        nhead(c,270,930,t,1.45,0,eyes='half',mouth='line',look=(.6,0))
        c.save();c.new_path();c.rectangle(0,0,270,H);c.clip()
        for a,b,r in((120,1030,60),(160,1095,62),(215,1130,60),(262,1140,58),(95,970,46)):el(c,a,b,r,None,INK,16)
        for a,b,r in((120,1030,60),(160,1095,62),(215,1130,60),(262,1140,58),(95,970,46)):el(c,a,b,r,None,WHITE,0)
        c.restore()
        rr(c,590,1180,460,44,20,hx('C9D2E3'),12);line(c,[(700,1220),(900,1420)],20);line(c,[(900,1220),(700,1420)],20)
        poly(c,[(660,820),(740,780),(800,820),(860,780),(950,820),(1010,930),(940,970),(925,930),(925,1175),(680,1175),(680,930),(655,970),(595,930)],hx('FFF5DC'),12)
        for i in range(7):y=870+i*42;line(c,[(700+10*(i%2),y),(735,y+22),(765,y-8),(792,y+18)],8,hx('B8A98A'))
        line(c,[(802,830),(802,1170)],8);el(c,802,0,1);poly(c,[(830,1165),(980,1165),(980,1095),(880,1095)],RED,11);c.new_path();c.arc(925,1090,40,pi,2*pi);fs(c,None,18)
        rr(c,530,-20,20,2000,0,INK,0);label(c,'MEDIO AFEITADO',270,560,pop(u,.1),56,WHITE,INK,-.03,28);label(c,'MEDIO PLANCHADO',810,560,pop(u,.45),54,WHITE,INK,.03,26);label(c,'DOS MITADES',540,290,pop(u,.1),130,RED,WHITE,-.03)
def rana(c,x,y,k,t,r=0,salta=True):
    V=hx('6CC24A')
    with at(c,x,y,k,r):
        for e in(-1,1):
            if salta:limb(c,(e*90,10),(e*150,150),e*50,30,V);el(c,e*165,155,40,18,V)
            else:el(c,e*125,40,60,46,V);el(c,e*150,82,54,20,V)
        el(c,0,0,140,105,V,13);el(c,0,40,90,55,hx('D8F2B0'),0)
        el(c,0,-110,135,95,V,13)
        for e in(-1,1):el(c,e*70,-195,46,None,V,11);el(c,e*70,-195,29,None,WHITE,7);el(c,e*70+8,-190,13,None,INK,0)
        for e in(-1,1):c.new_path();c.move_to(0,-118);c.curve_to(e*30,-130,e*62,-116,e*78,-92);c.curve_to(e*50,-86,e*20,-88,0,-102);c.close_path();fs(c,HR,7)
        c.new_path();c.arc(0,-105,62,.15*pi,.85*pi);fs(c,None,10)
        for e in(-1,1):el(c,e*128,-130,26,32,HR,9)
        poly(c,[(-46,-34),(46,-34),(0,46)],WHITE,8);[poly(c,[(e*40,-40),(e*84,-30),(0,70),(0,42)],LAP,8) for e in(-1,1)]
def hoja(c,x,y,q,col=hx('3E9E4A')):
    el(c,x,y,165,58,col,12);label(c,q,x,y+6,1,48,WHITE,INK,0,20)
def s7(c,t,s):
    X=[150,420,690,960]
    if t<s[1]:
        bg(c,hx('9BE3D0'),hx('E5FBE8'));el(c,860,470,90,None,YEL);c.new_path();c.rectangle(-20,1000,1140,1000);fs(c,hx('3C9BDC'),12)
        for i in range(8):c.new_path();c.arc((i*170+t*40)%1330-100,1380+(i%2)*70,46,1.1*pi,1.9*pi);fs(c,None,9,hx('BDE8FF'))
        for x,q in zip(X,('CENA','MÓVIL','RADIO','PLANTAS')):hoja(c,x,1230 if x in(150,690) else 1130,q)
        p=t/1.08;i=min(2,int(p));f=p-i if p<3 else 1;Y=[1130,1030,1130,1030];x=lerp(X[i],X[i+1],f);y=lerp(Y[i],Y[i+1],f)-330*sin(pi*cl(f))
        rana(c,x,y,.85,t,.25*cos(pi*cl(f)),0<f<1)
        label(c,'SALTA Y SALTA',540,270,pop(t,.15),118,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('2F8FC9'),hx('123E78'));c.new_path();c.rectangle(-20,-20,1140,420);fs(c,hx('BDE8FF'),12)
        for x,q in((150,'CENA'),(560,'MÓVIL'),(940,'RADIO')):hoja(c,x,410,q)
        rana(c,300+u*260,250-120*abs(sin(u*4)),.55,t,0,True)
        poly(c,[(-20,1480),(200,1400),(520,1440),(860,1380),(1100,1450),(1100,1940),(-20,1940)],hx('E0C48A'),12)
        for i,(x,a) in enumerate(((300,0),(560,.35),(800,.75))):
            d=max(0,u-a);y=min(480+d*900,1330)
            if d>0:
                with at(c,x,y,1,sin(t*3+i)*.3):
                    if i==0:llaves(c,0,-60,.9)
                    elif i==1:huevo(c,0,0,.7,t,'ojos')
                    else:martillo(c,0,0,.75,.6)
                for j in range(3):q=(t*.9+j/3)%1;el(c,x+40*sin(j*4),y-80-q*260,12+j*5,None,None,6,WHITE)
        for e,x,y in((1,200,1000),(-1,920,1080)):
            with at(c,x+20*sin(t*2),y,1.1*e,0,1.1):poly(c,[(-90,0),(-170,-60),(-170,60)],ORG,11);el(c,0,0,110,74,ORG,12);el(c,48,-14,26,30,WHITE,7);el(c,56,-4+0,11,None,INK,0);el(c,96,26,12,16,hx('7A1F2B'),7)
        bubble(c,700,720,440,140,(190,210),'¿Otra vez él?',pop(u,.75),62)
def gato(c,x,y,k,t,look=(0,0)):
    F=hx('F0A04B')
    with at(c,x,y,k):
        curve(c,(90,-20),(200,-40),(180+20*sin(t*5),-190),34,F,9);c.new_path();c.move_to(-95,0);c.curve_to(-110,-220,110,-220,95,0);c.close_path();fs(c,F,12)
        for e in(-1,1):poly(c,[(e*30,-330),(e*100,-400),(e*108,-270)],F,11)
        el(c,0,-260,120,96,F,12);ojos(c,0,-275,1.2,look,36);poly(c,[(-12,-240),(12,-240),(0,-226)],hx('E8707A'),6);line(c,[(-16,-212),(16,-212)],7)
        for e in(-1,1):line(c,[(e*50,-225),(e*130,-235)],5);line(c,[(e*50,-215),(e*130,-205)],5)
def s8(c,t,s):
    R_=s[1]+3.35
    if t<1.25:
        bg(c,hx('4D7CF0'),hx('C3D6FF'));rays(c,540,900,WHITE,t,16,.3,.2);nic(c,540,1480,t,1.25,L=(-100,-50),R=(110,-330),bR=60,eyes='open',mouth='smile',look=(0,-.6));label(c,'¿QUÉ HAGO?',540,290,pop(t,.02,.2),130,WHITE,INK,-.03)
    elif t<s[1]:
        u=t-1.25;bg(c,hx('FF9F45'),hx('FFE3B0'));busto(c,400,1140,480);nhead(c,400,930,t,1.75,.05*sin(t*12),eyes='happy',mouth='talk')
        el(c,610,1120,54,None,SK);el(c,200,1120,54,None,SK)
        for i in range(4):
            q=(t*1.3+i/4)%1;c.new_path();c.arc(470,1080,200+q*420,-.5,.35);c.set_source_rgba(1,1,1,1-q);c.set_line_width(24);c.stroke()
        label(c,'1. DILO EN VOZ ALTA',540,290,pop(u,0,.25),92,GRN,WHITE,-.03)
    elif t<s[1]+1.55:
        u=t-s[1];bg(c,hx('6CC7B8'),hx('DDF7EC'));floor(c,hx('B5713F'),1400);rr(c,720,560,260,300,14,hx('FFF1B8'),12);el(c,850,700,60,None,ORG,9)
        nic(c,330+u*150,1470,t,1.1,legs='walk',spd=12,L=(-110-50*sin(t*12),-90),R=(140+50*sin(t*12),-90),eyes='angry',mouth='talk',look=(.9,0))
        bubble(c,540,360,820,210,(-60,210),'¡Voy a por el martillo!',pop(u,.0,.22),80)
    elif t<R_:
        u=t-s[1]-1.55;bg(c,hx('B9A5F0'),hx('EDE5FF'));floor(c,hx('5B4699'),1400);rr(c,40,1240,520,60,14,WOOD)
        for x,o,cc in((170,0,1),):gato(c,300,1240,1.15,t,(1,-.2))
        nic(c,800,1480,t,1.1,flip=-1,L=(-120,-60),R=(150,-320),bR=50,eyes='happy',mouth='talk')
        bubble(c,760,470,480,160,(30,170),'¡Martillo!',pop(u,.0,.22),86);label(c,'UN POCO RARO',540,270,pop(u,.3),108,INK,WHITE,-.03)
    else:
        u=t-R_;bg(c,hx('E8413C'),hx('FFB36B'));rays(c,660,760,YEL,t,20,.9,.55);nic(c,470,1500,t,1.25,L=(-110,-50),R=(165,-330),bR=30,eyes='happy',mouth='grin');martillo(c,470+1.25*165,1500-1.25*560,1.2,.12*sin(t*8))
        el(c,470+1.25*165,1500-1.25*480,34,None,SK)
        for i in range(5):a=i*1.26+t;spark(c,676+300*cos(a),800+290*sin(a),44*abs(sin(t*6+i)),WHITE)
        label(c,'¡LO HA TRAÍDO!',470,290,pop(u,.05,.25),112,INK,YEL,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('FFB36B'),hx('FFE9C8'));nic(c,540,1540,t,1.25,L=(-60,-130),R=(60,-130),hand=False,eyes='happy' if t>1.9 else 'angry',mouth='grin' if t>1.9 else 'line',look=(0,.8));rr(c,-40,1180,1160,90,10,WOOD,14);rr(c,90,1265,70,500,8,hx('7A3B22'),11);rr(c,920,1265,70,500,8,hx('7A3B22'),11)
        q=ease(t,.9,.9);xa=-250+1500*q
        for i,(x,fn) in enumerate(((160,lambda:phone(c,0,-90,110,190,1,.1,hx('9C8BE0'))),(330,lambda:huevo(c,0,-50,.55,t)),(790,lambda:martillo(c,0,-80,.65,1.2)),(930,lambda:bolsa(c,0,-60,.7,t)))):
            d=max(0,(xa-x)/260);xx=x+(700*min(d,3) if d>0 else 0)
            if xx<1300:
                with at(c,xx,1180-(160*sin(min(d,1)*pi) if d else 0),1,d*1.5):fn()
        rr(c,420,1120,300,56,10,hx('2F8FC9'),11);poly(c,[(430,1120),(560,1085),(570,1120)],WHITE,9);poly(c,[(570,1120),(580,1085),(712,1120)],WHITE,9)
        if q<1:limb(c,(540,1150),(cl(xa,40,1000),1120),30,46,ROBE);el(c,cl(xa,40,1000),1110,44,None,SK)
        if t>1.7:
            [spark(c,570+e*240,980+30*e,50*abs(sin(t*6+e)),YEL) for e in(-1,1)]
        label(c,'2. UNA SOLA COSA',540,300,pop(t,.05,.25),104,GRN,WHITE,-.03);
        if t>1.75:label(c,'ENCIMA DE LA MESA',540,470,pop(t,1.75,.25),78,YEL,INK,.02)
    else:
        u=t-s[1];bg(c,hx('7B5CC9'),hx('CDBBF5'));floor(c,hx('3F2A80'),1400);b=12*sin(t*11) if u>.7 else 0
        ab=1-ease(u,.45,.25)
        if ab>0.02:
            martillo(c,360,900,.8,-.3);bolsa(c,560,960,.9,t);phone(c,740,890,140,240,1,.25,hx('9AF0C0'))
        rr(c,200,1040,680,390,24,hx('B5713F'),15);[rr(c,x,1040,50,390,0,hx('7A3B22'),10) for x in(270,760)];rr(c,390,1160,300,120,16,CREAM,11);text(c,'LUEGO',540,1222,92,INK)
        with at(c,200,1040,1,-1.25*ab+b*.0015):rr(c,-10,-60,700,80,24,hx('C98A50'),14)
        if u>.55:
            y=1010-500*(1-ease(u,.55,.25))+b*.6;nic(c,540,y+150,t,.95,legs='none',L=(-150,0),R=(150,0),eyes='closed' if b>4 else 'happy',mouth='grin');[limb(c,(540+e*36,y),(540+e*70,y+150),0,36,PAN) for e in(-1,1)];[rr(c,540+e*70-40,y+130,84,42,20,hx('3A2A2A'),9) for e in(-1,1)]
            for i,(x,y_) in enumerate(((210,1000),(880,1000))):text(c,'¡EH!',x,y_+10*sin(t*20+i),70,WHITE,9)
        label(c,'FUERA DE LA VISTA',540,270,pop(u,.1),100,INK,WHITE,-.03)
def idea(c,x,y,k,t,cara='grita',r=0,pies=True):
    with at(c,x,y,k,r):
        if pies:
            for e in(-1,1):line(c,[(e*26,110),(e*40,190)],30);line(c,[(e*26,110),(e*40,190)],13,GREY);el(c,e*52,195,34,18,RED,9)
        el(c,0,-20,170,None,(1,.95,.5,.35),0);el(c,0,-20,120,None,hx('FFE45C'),13);rr(c,-52,80,104,60,14,GREY,11);line(c,[(-48,110),(48,110)],8)
        ojos(c,0,-35,1.15,(0,0) if cara!='mira' else (-1,-.4),40)
        if cara=='grita':el(c,0,38,32,20+10*abs(sin(t*14)),hx('7A1F2B'),9)
        else:c.new_path();c.arc(0,16,32,.15*pi,.85*pi);fs(c,None,10)
def s10(c,t,s):
    P_=s[1]+2.45
    if t<s[1]:
        bg(c,hx('3FB8C9'),hx('D0F5F8'));rr(c,-40,1300,1160,700,0,WOOD,14);k=pop(t,.1,.3)
        with at(c,480,1010,k,-.06):rr(c,-260,-340,520,640,14,YEL,14);[line(c,[(-200,-180+i*100),(200,-180+i*100)],8,hx('C99A22')) for i in range(5)];text(c,'IDEAS',0,-260,90,INK)
        with at(c,850,1000,k,.35+.05*sin(t*7)):rr(c,-40,-280,80,480,8,RED,13);poly(c,[(-40,200),(40,200),(0,300)],hx('F2D08F'),12);poly(c,[(-14,265),(14,265),(0,300)],INK,0);rr(c,-40,-320,80,60,20,hx('F7A6A0'),12)
        label(c,'3. PAPEL AL LADO',540,300,pop(t,.02,.25),108,GRN,WHITE,-.03)
    elif t<P_:
        u=t-s[1];bg(c,hx('F25C7A'),hx('FFD0C2'));rays(c,760,820,YEL,t,16,1,.35);floor(c,hx('9E2A4E'),1400);rr(c,-40,1240,620,60,14,WOOD)
        nic(c,280,1480,t,1.0,L=(-60,-130),R=(90,-120+14*sin(t*25)),eyes='open' if u<1 else 'half',mouth='smile',look=(.9,-.3) if u<1 else (.3,1));rr(c,-40,1240,620,60,14,WOOD);rr(c,300,1170,220,66,8,YEL,10)
        idea(c,790,1060-170*abs(sin(t*7)),1.15,t,'grita',.12*sin(t*9));bubble(c,640,560,520,160,(120,150),'¡Eh, mírame!',pop(u,.05,.22),84)
        if u>1.0:label(c,'APUNTADA',540,290,pop(u,1.0,.22),130,YEL,INK,-.03)
    else:
        u=t-P_;bg(c,hx('5C6B8C'),hx('B9C6DE'));floor(c,hx('3B4358'),1050);[line(c,[(540+e*260,1070),(540+e*400,1500)],26,WHITE) for e in(-1,1)]
        rr(c,110,560,40,520,10,GREY,10);rr(c,40,450,300,240,26,hx('2F6FD0'),13);text(c,'P',190,535,150,WHITE);text(c,'IDEAS',190,640,64,YEL)
        for x in(-20,1100):idea(c,x,1230,.8,t,'mira') if x>0 and 0 else None
        x=lerp(1300,540,ease(u,0,.6));idea(c,x,1180-(40*abs(sin(t*14)) if u<.6 else 0),1.35,t,'feliz',0);rr(c,x-90,1350,180,70,10,WHITE,10);text(c,'TICKET',x,1386,48,RED)
        label(c,'LA IDEA ESPERA',540,290,pop(u,.1,.25),116,WHITE,INK,-.03)
def s11(c,t,s):
    N=s[1]+3.3
    if t<s[1]:
        bg(c,hx('B81F35'),hx('FF8A5C'));rays(c,540,950,YEL,t,18,.8,.3);nhead(c,540,980,t,2.0,.04*sin(t*40),eyes='angry',mouth='frown',sweat=True);label(c,'4. EL MÁS DIFÍCIL',540,300,pop(t,.02,.22),108,INK,YEL,-.03)
    else:
        u=t-s[1];n=t>=N;bg(c,hx('2F8FC9') if not n else hx('3E3A78'),hx('C5EBFF') if not n else hx('9C95DE'));floor(c,hx('1D5A85') if not n else hx('25224F'),1400)
        X=540-(200*ease(t,N-.1,.35) if n else 0)
        rr(c,X-170,820,340,560,50,hx('F58A2B'),14);nic(c,X,1400,t,1.05,legs='sit',L=(-70,-120),R=(70,-120),eyes='half' if not n else 'wide',mouth='line' if not n else 'wavy',look=(0,.8) if not n else (1,.1),sweat=n)
        line(c,[(X-100,1040),(X+90,1235)],44);line(c,[(X-100,1040),(X+90,1235)],26,hx('3A3F4F'));rr(c,X+40,1195,86,70,12,RED,10)
        rr(c,X-330,1290,620,54,14,WOOD,13);rr(c,X-150,1235,240,54,8,WHITE,10)
        if not n:
            el(c,210,760,140,None,WHITE,15);a=2*pi*(1-cl(u/3.3));c.new_path();c.move_to(210,760);c.arc(210,760,110,-pi/2,-pi/2+max(a,.05));c.close_path();fs(c,GRN,8);text(c,'20',210,760,110,INK)
            label(c,'20 MINUTOS',540,270,pop(u,.05,.25),136,GRN,WHITE,-.03);label(c,'1 SOLA COSA',540,440,pop(u,1.0,.25),90,YEL,INK,.02)
        else:
            v=t-N;nevera(c,lerp(1400,890,ease(v,0,.35)),1440,1.1,t,'feliz',(-1,.1),-.14);bubble(c,680,560,420,150,(140,140),'Pssst...',pop(v,.35),88);label(c,'NI LA MIRES',540,290,pop(v,.5),132,RED,WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        cocina(c,t,'2B2A5C','6A63B8');poly(c,[(400,-20),(680,-20),(960,1300),(120,1300)],(1,.95,.6,.35),0)
        nic(c,540,1480,t,1.15,L=(-150,-60),R=(150,-110),eyes='open',mouth='line' if t<1.6 else 'smile',look=(.2,1));rr(c,290,1190,500,54,14,INK);sarten(c,540,1150,1,t,'feliz',0,1)
        label(c,'SOLO EL HUEVO',540,280,pop(t,.1),120,YEL,INK,-.03)
        if t>1.7:text(c,'chsss...',860,830,80,WHITE,9)
    else:
        u=t-s[1];bg(c,hx('FF9F45'),hx('FFE98A'));rays(c,540,820,WHITE,t,22,.7,.5);el(c,540,1060,330,80,WHITE,14);el(c,540,1050,250,54,hx('DDE6F0'),8)
        huevo(c,540,940,1.75*pop(u,.0,.3),t,'feliz');y=730+10*sin(t*5)
        poly(c,[(430,y),(410,y-130),(480,y-75),(540,y-160),(600,y-75),(670,y-130),(650,y)],YEL,13);[el(c,x,y-25,14,None,RED,6) for x in(480,540,600)]
        for e in(-1,1):spark(c,540+e*390,800+e*60,70*abs(sin(t*5+e)),WHITE)
        nhead(c,540,1400,t,.95,0,eyes='happy',mouth='smile',blush=True);[el(c,540+e*60,1440+ (t*120)%60,10,15,hx('6EC8F5'),6) for e in(-1,1)]
        label(c,'DIEZ SOBRE DIEZ',540,290,pop(u,.15,.25),112,RED,WHITE,-.03)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('F7C35F'),hx('FFF0C9'));rr(c,90,420,300,380,16,hx('8FD3F5'),13);line(c,[(240,425),(240,795)],10);floor(c,hx('9A5A30'),1400)
        rr(c,300,760,520,600,90,hx('3DB865'),15);nic(c,540,1400,t,1.15,legs='sit',L=(-150,-90),R=(128,-292),bR=70,eyes='happy',mouth='smile' if (t%1)<.5 else 'talk');cable_tel(c,540+1.15*150,1400-1.15*480,.8,t,1.45)
        for e in(-1,1):rr(c,540+e*270-60,1090,120,290,50,hx('3DB865'),14)
        for i in range(3):
            q=(t*.5+i/3)%1
            with at(c,830+40*sin(i*2+t*2),800-q*330,(.5+.5*q)*min(1,(1-q)*4)+.01):corazon(c)
        label(c,'HOLA, MAMÁ',540,290,pop(t,.1),136,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('8C5BD6'),hx('DCC8FF'));rays(c,540,950,WHITE,t,16,.3,.15);busto(c,540,1230,540,hx('2FAE9A'),hx('BDF0E2'));madre(c,540,1020,t,1.75,eyes='wide',mouth='talk' if u>.9 else 'o',look=(0,0),brow=-18)
        cable_tel(c,860,1000,1.15,t,1.5);limb(c,(960,1480),(900,1080),50,70,hx('2FAE9A'));el(c,900,1040,48,None,SK)
        with at(c,170,1120,1.1,.25+.06*sin(t*9)):
            rr(c,-26,-250,52,330,26,WHITE,12);rr(c,-10,-200+110*(1-cl(u/1.2)),20,300-110*(1-cl(u/1.2)),10,RED,0);el(c,0,90,50,None,RED,12)
        label(c,'¿ESTÁS ENFERMO?',540,290,pop(u,.85,.25),108,WHITE,INK,-.03) if u>.85 else label(c,'SILENCIO...',540,290,pop(u,.02,.2),110,INK,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('5B3FB8'),hx('B79BF2'));rays(c,540,1000,YEL,t,20,.6,.35);o=ease(t,1.0,.35);r=ease(t,1.3,.5)
        sobre(c,540,1180,1.25*pop(t,0,.2)+(.03*sin(t*40) if t<1 else 0),t,0,o)
        if o<=0:label(c,'AH, SÍ...',540,330,pop(t,.0,.2),150,WHITE,INK,-.03)
        else:
            c.save();c.new_path();c.rectangle(0,0,W,978);c.clip()
            yy=1120-340*r;rr(c,290,yy-190,500,500,20,WHITE,13);c.restore();gafas(c,540,1120-340*r+(-60),1.7,.05*sin(t*6))if r>.3 else None
            label(c,'¡LAS GAFAS!',540,330,pop(t,1.95,.25),150,RED,WHITE,-.03) if t>1.95 else label(c,'IBAS A POR...',540,330,pop(t,1.02,.2),120,INK,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('E8413C'),hx('FFB36B'));rays(c,540,750,WHITE,t,18,.6,.25);busto(c,540,1320,560);nhead(c,540,1060,t,2.1,0,eyes='wide',mouth='o',look=(0,-1))
        q=ease(u,.45,.3);limb(c,(1000,1500),(lerp(1000,790,q),lerp(1400,870,q)),60,80,ROBE);el(c,lerp(1000,775,q),lerp(1400,840,q),58,None,SK)
        d=14*sin(t*14)
        for e in(-1,1):
            with at(c,540+e*(420-d),640,1,e*.5):poly(c,[(-e*80,0),(0,-62),(0,-26),(e*80,-26),(e*80,26),(0,26),(0,62)],YEL,12)
        label(c,'¡EN LA FRENTE!',540,310,pop(u,.1,.25),130,INK,YEL,-.03)
    else:
        u=t-s[2];bg(c,hx('1FA8A0'),hx('BFF2E6'));rays(c,540,950,WHITE,t,16,.4,.2)
        T_=['Cena','Trabajo','¿Cerré?','Mamá','Lunes','Este vídeo','Gafas','Vídeos'];P=[(190,640),(890,640),(150,900),(930,900),(160,1160),(920,1160),(260,1370),(830,1370)]
        for i,(x,y) in enumerate(P):ventana(c,x,y,270,160,T_[i],CT[i%6],lambda:(line(c,[(-95,0),(70,0)],10,GREY),line(c,[(-95,36),(20,36)],10,GREY)),pop(u,.3+i*.2,.25),.06*sin(t*3+i))
        nic(c,540,1500,t,1.12,L=(-105,-50),R=(115,-230),bR=40,eyes='open',mouth='smile',look=(0,0))
        with at(c,540+1.12*115,1500-1.12*400,1):rr(c,-14,-74,30,70,15,SK,8)
        label(c,'¿Y TÚ?',540,270,pop(u,.0,.2)*(1+.02*sin(t*6)),170,YEL,INK,-.04);label(c,'¿CUÁNTAS PESTAÑAS?',540,450,pop(u,.6,.25),84,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
