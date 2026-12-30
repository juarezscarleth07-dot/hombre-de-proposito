from kit import *
from esc import floor,G
KEY=set('fallaste importa siguiente evaristo once doce llovió galleta caja entera jueves viernes zapatillas maleta igual basura pinchar rueda romper juego tropiezo suelo vivir regla dos seguidos pequeña manzana cuenta castigues bebé piedra culpa paraguas sábado diluviaba abuela meses agujeros queso disciplina levantarse pronto retomar hoy'.split())
SK=hx('8A5636');HR=hx('DDE1E8');PINK=hx('F0509A');BL=hx('2456B8');WOOD=hx('B5713F')
LK=dict(skin=SK,hair=HR,style='curly',must=True)
def band(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):rr(c,-121,-112,242,34,14,hx('19B5C9'),8)
def hd(c,x,y,t,k=1,r=0,**h):head(c,x,y,t,k=k,r=r,**{**LK,**h});band(c,x,y,k,r)
def ev(c,x,y,t,k=1,**h):
    guy(c,x,y,t,k,**{**dict(shirt=PINK,pants=BL,tie=False),**LK,**h})
    f=h.get('flip',1);hh=abs(sin(t*h.get('spd',9)))*12 if h.get('legs')=='walk' else 3*sin(t*3)
    with at(c,x,y,k*f,0,k):
        with at(c,0,-150-hh,1,h.get('lean',0)):band(c,0,-318+h.get('hy',0),1,h.get('hr',0))
def rain(c,t,n=46,y0=0,y1=1400,col=hx('4C8FD6'),sl=-30,dry=False):
    for i in range(n):
        q=(t*1.9+i*.377)%1;x=(i*197)%1200-40;y=y0+q*(y1-y0)
        if dry and 230<x<830 and y>560:continue
        line(c,[(x-sl*0,y),(x+sl,y+75)],8,col)
def umb(c,x,y,k=1,r=0,col=hx('F58A2B')):
    with at(c,x,y,k,r):
        line(c,[(0,-300),(0,30)],24);line(c,[(0,-300),(0,30)],10,GREY)
        c.new_path();c.move_to(-280,-250);c.curve_to(-250,-520,250,-520,280,-250)
        for i in range(4):a=280-i*140;c.curve_to(a-35,-300,a-105,-300,a-140,-250)
        c.close_path();fs(c,col,12)
        for q in(-140,0,140):curve(c,(0,-455),(q*.9,-400),(q,-255),7)
        line(c,[(0,-455),(0,-495)],16)
def day(c,x,y,w,a,mark,k=1,r=0,top=RED):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-w/2,-w*.56,w,w*1.12,24,WHITE,12);rr(c,-w/2,-w*.56,w,w*.32,24,top,12);text(c,a,0,-w*.4,w*.22,WHITE,maxw=w*.85)
        if mark=='x':X_(c,0,w*.17,w*.22,1,w*.16)
        elif mark=='v':tick(c,0,w*.17,w*.2,1,w*.15)
        elif mark:text(c,mark,0,w*.17,w*.5,INK,maxw=w*.8)
def shoe(c,x,y,k,t,flip=1,col=hx('19B5C9'),eyes=True,look=.5):
    with at(c,x,y,k*flip,0,k):
        c.new_path();c.move_to(-110,0);c.line_to(-115,-135);c.curve_to(-60,-110,-40,-115,-5,-140);c.curve_to(30,-70,130,-80,150,0);c.close_path();fs(c,col,12);rr(c,-125,-18,290,42,18,WHITE,11)
        for i in range(3):line(c,[(8+i*24,-108+i*18),(42+i*24,-122+i*20)],9,WHITE)
        if eyes:
            for e in(-1,1):el(c,-52+e*30,-72,24,29,WHITE,7);el(c,-52+e*30+9*look,-70,10,None,INK,0)
def s1(c,t,s):
    if t<s[1]:
        bg(c,hx('4FB9E8'),hx('C5EEFF'));rays(c,540,900,WHITE,t,al=.18);floor(c,hx('2C6FA8'))
        rr(c,390,560,640,640,30,CREAM,14);rr(c,390,560,640,110,30,BL,14);text(c,'MIS CAMINATAS',710,615,70,WHITE,maxw=560)
        for i in range(12):
            x=480+(i%4)*153;y=755+(i//4)*165
            rr(c,x-62,y-65,124,130,14,WHITE,8)
            if i<11:tick(c,x-4,y+4,28,1,26)
        X_(c,480+3*153,755+330,70*1.0,pop(t,.35),44)
        ev(c,230,G,t,1.0,L=(-60,-330),R=(75,-335),bL=-90,bR=90,eyes='wide',mouth='wavy',look=(.9,-.3),sweat=True)
    else:
        u=t-s[1];bg(c,hx('FF9A56'),hx('FFE0A8'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('B85A2A'))
        a=1.02*ease(u,.25,.35) if u<.6 else 1.02+.02*sin(t*24);a*=.42
        for i,(q,x,r) in enumerate((('MAÑANA',870,0),('HOY',185,a))):
            with at(c,x+(100 if i else -100)*0,G,1,r):
                rr(c,-100,-640,200,640,26,WHITE if i==0 else hx('FFB9B4'),14);line(c,[(-80,-320),(80,-320)],9);text(c,q,0,-500 if i==0 else -400,64,INK,maxw=165)
                if i:X_(c,0,-165,55,1,44)
                else:text(c,'?',0,-165,190,RED)
        ev(c,665,G,t,.98,L=(-175,-285+4*sin(t*24)),R=(-130,-120+4*sin(t*24)),lean=-.14,eyes='angry',mouth='line' ,look=(-.8,0),sweat=True,bL=20,bR=30)
    label(c,'¿FALLASTE UN DÍA?',540,215,1,100,INK,WHITE,-.02);label(c,'MIRA LO QUE VIENE',540,372,1,74,YEL,INK,.02)
def park(c,t,o,sky,b,gr):
    bg(c,sky,b)
    for i in range(4):
        x=(i*380-o)%1520-200;line(c,[(x,1200),(x,920)],56);line(c,[(x,1200),(x,920)],36,hx('8A4B2A'));cloud(c,x,850,1.1,hx('3F9A48'))
    floor(c,gr,1180);rr(c,-30,1290,1140,190,0,hx('E8C98A'))
    for i in range(6):el(c,(i*230-o*1.6)%1400-120,1440,26,10,hx('C9A366'),0)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('7B4FD0'),hx('CDB4FF'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('47298A'));shadow(c,540,G,220)
        ev(c,540,G,t,1.25,L=(-105,-40),R=(150,-330+25*sin(t*14)),bL=60,bR=50,eyes='open',mouth='grin',look=(.3,0));label(c,'EVARISTO',540,330,pop(t,.15),150,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];park(c,t,u*330,hx('8FE0F5'),hx('E9FBFF'),GRN);el(c,880,480,95,None,YEL)
        ev(c,500,1400,t,1.1,legs='walk',spd=9,L=(-120-40*sin(t*9),-120),R=(120-40*sin(t*9),-120),eyes='happy',mouth='grin',lean=.05)
        for i in range(3):note(c,760+i*90,800-60*i+16*sin(t*6+i),1.3)
        label(c,f'DÍA {min(11,1+int(u*6))}',330,300,pop(u,0,.2),170,GRN,WHITE,-.04)
    else:
        u=t-s[2];park(c,t,700,hx('5C6B88'),hx('A9B7CC'),hx('3E7D58'));rain(c,t,40,560,1450,hx('BFE2FF'));cloud(c,540,500+14*sin(t*3),2.3*pop(u,.05),hx('4A5368'))
        k=pop(u,.05)
        if k>.5:
            for e in(-1,1):el(c,540+e*85,500,30,36,WHITE,8);el(c,540+e*85,516,13,None,INK,0);line(c,[(540+e*130,440),(540+e*50,462)],16)
            c.new_path();c.arc(540,560,40,0,pi);c.close_path();fs(c,WHITE,8)
        ev(c,540,1400,t,1.0,L=(-140,-60),R=(140,-60),eyes='wide' if u<.6 else 'half',mouth='frown',look=(0,-1))
        label(c,'DÍA 12',540,240,pop(u,.3),150,RED,WHITE,.03)
def cookie(c,x,y,r):
    el(c,x,y,r,None,hx('D9964E'),10)
    for a,b in((-.4,-.3),(.35,-.4),(0,.1),(-.45,.4),(.45,.35)):el(c,x+a*r,y+b*r,r*.15,None,hx('5A2E1A'),0)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('E98B6A'),hx('F9C9A8'));floor(c,hx('8E4A34'))
        rr(c,650,340,330,400,16,hx('6B7F9E'),16);c.save();c.new_path();c.rectangle(655,345,320,390);c.clip();rain(c,t,40,330,760,hx('CFE8FF'));c.restore();line(c,[(815,340),(815,740)],14)
        rr(c,110,890,800,360,80,hx('2E9C8F'));rr(c,80,1130,860,190,50,hx('37B5A6'));[rr(c,x,1300,50,90,10,WOOD) for x in(150,830)]
        rr(c,70,1010,130,300,50,hx('2E9C8F'));rr(c,830,1010,130,300,50,hx('2E9C8F'))
        ev(c,480,1330,t,1.05,legs='sit',L=(-120,-40),R=(150,-225),bR=40,eyes='happy',mouth='smile',hr=.05*sin(t*4));cookie(c,480+168,1330-405,64)
        label(c,'SOLO UNA...',400,280,pop(t,.9),120,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('C93B4E'),hx('F98F7A'));rays(c,540,900,YEL,t,18,.3,.25);floor(c,hx('6E1B2E'))
        ev(c,540,1330,t,1.2,legs='none',L=(-135,-265+30*sin(t*16)),R=(135,-265-30*sin(t*16)),bL=-60,bR=60,eyes='wide' if u<1.6 else 'half',mouth='talk',look=(0,.4))
        for e in(-1,1):cookie(c,540+e*175,820-36*e*sin(t*16),62)
        poly(c,[(180,1080),(900,1080),(850,1420),(230,1420)],hx('2F6FE0'),14);rr(c,150,1040,780,80,20,hx('2F6FE0'),14);text(c,'GALLETAS',540,1250,130,YEL,9);text(c,'para 14 personas',540,1355,52,WHITE)
        for i in range(14):
            q=(t*1.3+i*.21)%1;a=i*2.1;el(c,540+cos(a)*330*q,900+260*q*q-190*q*abs(sin(a)),12,9,hx('D9964E'),5)
        if u>2.0:bubble(c,800,560,330,130,(-110,120),'¡Burp!',pop(u,2.0),76)
        label(c,'YA QUE HE FALLADO...',540,290,pop(u,.15),88,INK,WHITE,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('5B6FC9'),hx('B7C4FA'));floor(c,hx('33418A'));day(c,810,520,330,'JUEVES','x',pop(t,.1),.05)
        rr(c,60,1200,960,130,40,WHITE);[rr(c,x,1310,50,80,8,WOOD) for x in(110,910)]
        b=8*sin(t*3)
        c.new_path();c.move_to(220,1225);c.curve_to(200,980-b,330,930-b,480,960-b);c.curve_to(760,960-b,960,1040-b,970,1225);c.close_path();fs(c,ORG,14)
        for i in range(5):line(c,[(400+i*125,975+i*12-b),(370+i*125,1215)],10,hx('C9601A'))
        hd(c,290,1040-b,t,1.05,-.12,eyes='closed',mouth='wavy')
        for i in range(3):q=(t*.6+i/3)%1;text(c,'z',330+q*160,850-q*300,60+q*80,WHITE,8)
    else:
        u=t-s[1];bg(c,hx('F2B63C'),hx('FFE9B0'));floor(c,hx('A8641E'));
        rr(c,680,560,330,G-600,10,hx('8FE0F5'),16);poly(c,[(1010,560),(1075,500),(1075,1410),(1010,1350)],hx('8A4B2A'),12);text(c,'SALIDA',845,515,64,INK)
        o=160*u
        for i in range(2):
            x=190+i*270+o;h=abs(sin(t*9+i*1.6))*50;shoe(c,x,1385-h,.95,t,1,look=1)
        x=190+o-120;h=abs(sin(t*9))*50
        limb(c,(x+10,1300-h),(x-75,1240-h),20,16,hx('19B5C9'));rr(c,x-180,1215-h,190,140,22,hx('B03A6E'),12);rr(c,x-120,1180-h,70,40,14,None,11);rr(c,x-150,1250-h,60,40,6,YEL,6)
        bubble(c,420+o*.5,960,470,170,(20,150),'Aquí no se\nvalora el talento',pop(u,.5),54)
        day(c,230,560,290,'VIERNES','x',pop(u,.05),-.05)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('3B2F63'),hx('8064B8'));floor(c,hx('231A45'));el(c,560,1250,430,110,(1,.9,.5,.2),0)
        rr(c,330,1290,680,80,16,hx('D9A05B'),14);sn=t>1.75;a=-2.5 if not sn else lerp(-2.5,0,cl((t-1.75)/.08))
        k=pop(t,.55)
        with at(c,470,1210,k,.04*sin(t*5)):rr(c,-125,-60,250,140,14,YEL,11);text(c,'YA DA',0,-18,62,INK);text(c,'IGUAL',0,44,62,INK)
        with at(c,700,1290,1,0):
            q=a;L=310;x0,y0=0,0;ex,ey=-L*cos(q),L*sin(q)*1.0
            line(c,[(x0,y0),(ex,ey)],36);line(c,[(x0,y0),(ex,ey)],18,GREY);el(c,0,0,34,None,GREY)
        j=0 if not sn else 14*sin(t*60)*max(0,1-(t-1.75)*2)
        ev(c,200+j,G,t,.9,L=(-100,-50),R=(160,-190),eyes='open' if not sn else 'wide',mouth='smile' if not sn else 'o',look=(.8,.5))
        if sn:
            for i in range(8):q=i*pi/4;line(c,[(430+120*cos(q),1080+90*sin(q)),(430+190*cos(q),1080+140*sin(q))],14,YEL)
            text(c,'¡CLAC!',700,960,130,WHITE,12)
        label(c,'LA TRAMPA',540,290,pop(t,.1),130,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('3FA66B'),hx('B9EBC0'));floor(c,hx('1F6440'))
        ev(c,270,G,t,1.05,L=(-110,-50),R=(170,-250+50*sin(t*12)),bR=40,eyes='closed',mouth='frown',look=(.7,0))
        for i in range(11):
            q=cl((u-.25-i*.17)/.6)
            if 0<q<1:day(c,lerp(450,800,q),900-420*sin(q*pi)+190*q,130,str(i+1),'v',1,q*5)
        poly(c,[(630,1060),(970,1060),(930,1395),(670,1395)],hx('7E8AA0'),14);[line(c,[(720+i*80,1100),(730+i*70,1360)],12) for i in range(3)];rr(c,605,1015,390,62,20,hx('A5B0C2'),13)
        label(c,f'{min(11,max(0,int((u-.6)/.17)+1))} DÍAS A LA BASURA',540,290,pop(u,.1),92,INK,YEL,-.03)
def bus(c,x,y,t,fl):
    n=sum(fl);dy=16*n
    with at(c,x,y+dy,1,(.045 if fl[0]<fl[3] or 0 else 0) if n<4 else .0):
        rr(c,-420,-430,840,360,70,ORG,14);[rr(c,-370+i*190,-375,160,140,22,hx('CDEBFA'),10) for i in range(4)];rr(c,-420,-190,840,36,0,WHITE,8);rr(c,380,-160,52,50,14,hx('FFE98A'),9)
    for i in range(4):
        wx=x-300+i*200
        if fl[i]:
            el(c,wx,y-24,100,34,hx('2A2733'));el(c,wx,y-32,36,18,GREY,8)
        else:el(c,wx,y-62,68,None,hx('2A2733'));el(c,wx,y-62,28,None,GREY,8)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('6CC7E8'),hx('DDF6FF'));cloud(c,250,520,.8,WHITE,8);floor(c,hx('6B7284'),1200);d=t>.45
        if d:
            for i in range(6):q=(t*1.6+i/6)%1;el(c,900+q*130,1340-q*160+i*6,12+q*34,None,(1,1,1,1-q),6)
        ev(c,230,1190,t,.72,L=(-60,-300),R=(60,-300),bL=-70,bR=70,eyes='wide',mouth='o',look=(.8,.6))
        bus(c,560,1400,t,(0,0,0,int(d)));label(c,'UNA RUEDA: PFFF',540,290,pop(t,.4),104,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('E8413C'),hx('FFB07A'));rays(c,540,900,WHITE,t,al=.16);floor(c,hx('6B7284'),1200);n=sum(u>a for a in(.6,1.0,1.4))
        bus(c,560,1400,t,(int(n>2),int(n>1),int(n>0),1))
        px=[640,440,260,260][n]
        ev(c,px+40,1470-0,t,.8,L=(-95,-60+50*sin(t*16)),R=(110,-60),eyes='happy',mouth='grin')
        with at(c,px+40-76,1470-.8*(210-50*sin(t*16)),1,.35):poly(c,[(-13,0),(0,150),(13,0)],GREY,8);el(c,0,-10,32,None,RED,9)
        for i in range(3):
            v=u-(.6+i*.4)
            if 0<v<.35:spark(c,660-i*200,1330,170*pop(v,0,.15),YEL,12);text(c,'¡PUM!',660-i*200,1330,64,INK)
        label(c,'AHORA HACEN JUEGO',540,290,pop(u,1.5),86,YEL,INK,-.03)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('8ADAB8'),hx('E2FBEF'));floor(c,hx('3F9C73'));a=ease(t,.35,.8);el(c,190,1365,75,48,GREY);el(c,172,1350,22,8,WHITE,0)
        with at(c,340+90*a,1330-60*sin(a*pi)*1.2+20*a,1,1.05*a):
            ev(c,0,40,t,1.0,L=(-170,-230+60*sin(t*22)),R=(170,-230-60*sin(t*22)),bL=-50,bR=50,eyes='wide',mouth='o')
        for i in range(4):q=t*4+i;line(c,[(160+i*40,1290-i*26),(130+i*40,1250-i*30)],10) if t>.35 else None
        label(c,'TROPIEZO',400,290,pop(t,.25),130,YEL,INK,-.04)
    else:
        u=t-s[1];bg(c,hx('D98AC0'),hx('FBD9EE'));floor(c,hx('8E3F78'),1230);el(c,560,1410,500,75,hx('F2C14E'));el(c,560,1410,430,54,hx('E8593C'),8)
        k=pop(u,.75);
        with at(c,890,1300,k):line(c,[(0,0),(0,-430)],26);poly(c,[(-110,-400),(110,-400),(65,-570),(-65,-570)],YEL,12);rr(c,-70,-14,140,34,14,WOOD)
        k=pop(u,1.1)
        with at(c,330,800,k,-.04):rr(c,-170,-150,340,300,10,WOOD,14);rr(c,-135,-115,270,230,6,CREAM,8);text(c,'HOGAR,',0,-35,66,INK);text(c,'DULCE SUELO',0,45,52,RED,maxw=240)
        k=pop(u,1.45)
        with at(c,640,1180,k):rr(c,-60,-20,120,110,14,TEAL,11);[curve(c,(0,-20),(q*.4,-150),(q,-190+abs(q)*.6),18,GRN,6) for q in(-90,-30,30,90)]
        rr(c,85,1290,270,120,50,WHITE,12)
        rr(c,330,1290,330,125,55,PINK);rr(c,640,1310,230,90,38,BL);rr(c,850,1270,55,125,24,hx('3A2A2A'))
        hd(c,235,1300,t,.95,-1.35,eyes='half',mouth='smile' if u>1.5 else 'line',look=(0,-.6))
        limb(c,(470,1310),(560,1395),20,32,PINK);el(c,570,1395,24,None,SK)
        label(c,'YA ES VIVIR AHÍ',540,290,pop(u,.2),108,INK,WHITE,-.03)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('F58A4B'),hx('FFD9A8'));floor(c,hx('9E4A1E'));rr(c,110,420,860,520,20,WOOD,14);rr(c,145,455,790,450,10,hx('2B6B52'),8)
        text(c,'REGLA VIEJA:',540,540,70,YEL);text(c,'NO FALLAR',540,665,130,WHITE);text(c,'NUNCA',540,810,130,WHITE)
        if t>1.6:
            q=ease(t,1.6,.3);line(c,[(200,850),(200+680*q,850-340*q)],44);line(c,[(200,850),(200+680*q,850-340*q)],26,RED)
        ev(c,540,G+30,t,.8,L=(-100,-50),R=(150,-330+15*sin(t*10)),bR=50,eyes='angry',mouth='line',look=(.4,-.8));label(c,'1. CAMBIA LA REGLA',540,250,pop(t,.9),92,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('35A9C9'),hx('C9F3FA'));rays(c,540,800,WHITE,t,al=.18);floor(c,hx('1B6A85'))
        day(c,215,665,280,'LUNES','v',pop(u,.05));day(c,540,665,280,'MARTES','x' if u>.55 else '',pop(u,.15))
        no=u>1.9;day(c,865,665,280,'MIÉRC.','v' if u>2.4 else '',pop(u,.25))
        if u>1.25 and u<2.55:
            xx=865+ (lerp(420,40,ease(u,1.25,.5)) if u<1.95 else 40+700*(u-1.95)**1*1.2);X_(c,xx,713,62,1,48)
        ev(c,650,G,t,.95,L=(-110,-40),R=(170,-330) if u>1.2 else (110,-40),bR=30,eyes='angry' if 1.2<u<2.5 else 'happy',mouth='line' if u<2.4 else 'grin',look=(.8,-.5))
        label(c,'UN FALLO: VALE',330,250,pop(u,.55),74,GREY,WHITE,-.03);label(c,'¿DOS SEGUIDOS? ¡NO!',600,385,pop(u,1.5),76,RED,WHITE,.02)
def doll(c,x,y,k,col,s,t,e):
    with at(c,x,y,k,.04*sin(t*4+x)):
        c.new_path();c.move_to(-110,0);c.curve_to(-190,-200,-120,-260,-105,-300);c.curve_to(-120,-480,120,-480,105,-300);c.curve_to(120,-260,190,-200,110,0);c.close_path();fs(c,col,12/max(k,.5))
        el(c,0,-335,74,72,SK,9);[el(c,q*28,-342,9 ,12,INK,0) for q in(-1,1)];c.new_path();c.arc(0,-325,28,.2*pi,.8*pi) if e else c.arc(0,-285,22,1.2*pi,1.8*pi);fs(c,None,8)
        el(c,0,-130,105,88,CREAM,9);text(c,s,0,-150,86,INK,maxw=170);text(c,'min',0,-85,48,INK)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('9A5BD9'),hx('E3C8FF'));floor(c,hx('562A8C'));rays(c,840,1200,YEL,t,14,.3,.2)
        doll(c,250,G,1.35,RED,'30',t,0);doll(c,600,G,.95,hx('2FAE9A'),'15',t,0) if t>.35 else None
        k=pop(t,.7)
        if k>0:doll(c,850,G-abs(sin(t*7))*50,.62*k,YEL,'5',t,1);[spark(c,850+150*cos(i*1.3+t*2),1190+170*sin(i*1.3+t*2),32,WHITE) for i in range(5)]
        label(c,'2. VERSIÓN PEQUEÑA',540,290,pop(t,.1),92,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F7C948'),hx('FFF0BF'));floor(c,hx('6CC45C'),1150);el(c,540,1270,470,150,hx('E8C98A'));el(c,540,1230,300,80,hx('6CC45C'),0)
        a=pi*.85-u*1.75;x,y=540+385*cos(a),1290+95*sin(a);f=1 if sin(a)>0 else -1
        def g():ev(c,x,y+20,t,.52+.06*sin(a),flip=f,legs='walk',spd=12,L=(-110-40*sin(t*12),-110),R=(110-40*sin(t*12),-110),eyes='open',mouth='grin')
        if sin(a)<0:g()
        j=6*sin(t*3)
        c.new_path();c.move_to(540,760+j);c.curve_to(420,650,190,700,235,950);c.curve_to(270,1220,440,1290,540,1240);c.curve_to(640,1290,810,1220,845,950);c.curve_to(890,700,660,650,540,760+j);c.close_path();fs(c,RED,15);curve(c,(320,880),(320,1000),(370,1090),26,hx('FF9A90'))
        curve(c,(540,770),(530,680),(585,600),34);curve(c,(540,770),(530,680),(585,600),16,hx('8A4B2A'))
        c.new_path();c.move_to(585,690);c.curve_to(650,590,760,600,790,640);c.curve_to(740,710,650,730,585,690);c.close_path();fs(c,GRN,11)
        if sin(a)>=0:g()
        label(c,'VUELTA A LA MANZANA',540,280,pop(u,1.7),86,INK,WHITE,-.03);label(c,'¡CUENTA!',540,425,pop(u,3.2),120,GRN,WHITE,.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('5A3A2E'),hx('A9745A'));floor(c,hx('35201A'))
        for i in range(4):rr(c,40+i*270,340,190,700,10,hx('6E4838'),9)
        ev(c,740,1040,t,.95,legs='none',shirt=INK,L=(-150,-230+90*abs(sin(t*8))),R=(110,-60),bL=-30,eyes='angry',mouth='talk',look=(-.8,.5))
        hx0,hy0=740-.95*150,1040-.95*(150+230-90*abs(sin(t*8)))
        for e in(-1,1):
            for i in range(4):el(c,740+e*128,560+i*52,36,None,WHITE,8)
        for i in range(5):el(c,650+i*45,478-14*(2-abs(i-2)),38,None,WHITE,8)
        with at(c,hx0,hy0,1,-.9):line(c,[(0,20),(0,-120)],24);line(c,[(0,20),(0,-120)],11,WOOD);rr(c,-70,-175,140,70,14,WOOD,11)
        rr(c,470,920,540,480,16,hx('8A4B2A'),14);rr(c,510,970,460,140,10,YEL,10);text(c,'JUEZ: YO',740,1040,88,INK)
        ev(c,230,G,t,.8,L=(-60,-120),R=(60,-120),bL=50,bR=-50,eyes='wide',mouth='wavy',look=(.8,-.6),sweat=True)
        label(c,'3. SIN CASTIGOS',540,250,pop(t,.1),104,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('8FD0F5'),hx('E8F8FF'));dots(c,hx('A8DCF8'),16);floor(c,hx('F2A6C0'))
        p=(u*.85)%1;d=ease(p,.35,.2)*(1-ease(p,.72,.2));x=520
        with at(c,x,G,1,-1.2*d):guy(c,0,0,t,.72,shirt=WHITE,pants=hx('F7E3B0'),tie=False,skin=hx('F2C6A0'),hair=hx('8A5A2E'),style='none',L=(-150,-190+30*sin(t*12)),R=(150,-190-30*sin(t*12)),eyes='open' if d<.3 else 'wide',mouth='grin' if d<.3 else 'o',blush=True);
        with at(c,x,G,1,-1.2*d):curve(c,(0,-450),(-15,-485),(22,-492),14,hx('8A5A2E'))
        if .3<d:[spark(c,x-240+100*i,1010-40*(i%2),32) for i in range(3)]
        if u>1.35:
            o=lerp(500,0,ease(u,1.35,.4));guy(c,850+o,G,t,.95,flip=-1,shirt=hx('4A5063'),pants=INK,skin=SKIN,hair=hx('3A2A20'),style='flat',glasses=True,L=(-100,-50),R=(130,-160),eyes='half',mouth='talk',look=(.8,.4))
            bubble(c,560+o,560,820,230,(230,190),'¿Has pensado en\nla contabilidad?',pop(u,1.65),88)
        label(c,f'CAÍDA #{min(1000,997+int(u*.85+.6))}',540,270,pop(u,.1),104,INK,YEL,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('4E7A5E'),hx('B9D8A8'));floor(c,hx('2F5240'))
        X=690+30*sin(t*2.4)
        c.new_path();c.move_to(520,1390);c.curve_to(500,1180,620,1090,730,1110);c.curve_to(860,1120,900,1260,890,1390);c.close_path();fs(c,GREY,14);
        for e in(-1,1):el(c,700+e*50,1230,26,32,WHITE,8);el(c,700+e*50-8,1232,11,None,INK,0)
        line(c,[(660,1310),(740,1310)],11)
        ev(c,290,G,t,1.05,lean=.12,L=(-100,-40),R=(210,-190),bR=20,eyes='angry',mouth='line',look=(.9,.4))
        # sombrero de detective
        with at(c,345,765+3*sin(t*3),1.05,.12):rr(c,-190,-90,380,40,18,hx('A9793F'),11);c.new_path();c.move_to(-115,-88);c.curve_to(-120,-240,-40,-230,0,-205);c.curve_to(40,-230,120,-240,115,-88);c.close_path();fs(c,hx('A9793F'),11);rr(c,-116,-122,232,32,4,INK,0)
        x,y=555,1040;line(c,[(x,y),(X-20,y+40)],40);line(c,[(x,y),(X-20,y+40)],20,WOOD);el(c,X+75,1080,112,None,(.8,.95,1,.45),24)
        label(c,'4. BUSCA LA PIEDRA',540,270,pop(t,.1),94,GRN,WHITE,-.03);
        k=pop(t,1.6)
        if k>0:label(c,'LA CULPA',760,440,k,80,GREY,WHITE,.03);X_(c,760,440,60,pop(t,1.85),40)
    else:
        u=t-s[1];on=u>.95;bg(c,hx('5F7FB8') if not on else hx('F2709C'),hx('B4C8E8') if not on else hx('FFD0DF'));floor(c,hx('3A5488') if not on else hx('9E3560'))
        if on:rays(c,540,900,WHITE,t,al=.2)
        rain(c,t,50,0,1330,WHITE if on else hx('CFE8FF'),dry=on)
        ev(c,540,G,t,1.1,L=(-110,-50),R=(150,-215),bR=40,eyes='happy' if on else 'half',mouth='grin' if on else 'frown',look=(0,-.6))
        if on:umb(c,540+165,G-1.1*365,1.25*pop(u,.95),-.22)
        label(c,'RESUELTO: 1 PARAGUAS' if on else '¿LA LLUVIA?',540,250,pop(u,.95 if on else .05),86,YEL if on else INK,INK if on else WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('2F8FA8'),hx('9ADBE0'));rr(c,220,450,640,960,16,WHITE,16);rr(c,265,495,550,900,8,hx('8A9BB8'),10);c.save();c.new_path();c.rectangle(270,500,540,890);c.clip();rain(c,t,60,480,1400,WHITE);c.restore()
        floor(c,hx('1A5566'));k=.85+.3*ease(t,.1,1.3);ev(c,540,G+20,t,k,legs='walk',spd=7,L=(-125,-20),R=(125,-20),bL=70,bR=-70,eyes='angry',mouth='smile',look=(0,0));label(c,'SÁBADO',540,300,pop(t,.7),150,YEL,INK,-.04)
    else:
        u=t-s[1];o=u*150;park(c,t,o,hx('4F5F85'),hx('9FB0CF'),hx('3E7D58'));rain(c,t,80,0,1480,hx('CFE8FF'))
        ev(c,430,1390,t,.92,legs='walk',spd=6,L=(-90,-60),R=(110,-215),bR=40,eyes='wide' if u>2.1 else 'half',mouth='line' if u<2.1 else 'o',look=(.9,0));umb(c,430+101,1390-.92*365,1.05,-.1)
        g=lerp(-330,930,cl((u-1.55)/2.3))
        if u>1.55:
            for i in range(5):line(c,[(g-190-i*22,1090+i*75),(g-370-i*30,1090+i*75)],12,WHITE)
            guy(c,g,1480,t,.8,legs='walk',spd=20,shirt=hx('8C5BD6'),pants=hx('5A3A8C'),tie=False,skin=hx('F2C6A0'),hair=WHITE,style='long',glasses=True,L=(120,-90),R=(150,-90),eyes='happy',mouth='grin',lean=.12)
            el(c,g+20,960-abs(sin(t*20))*10,78,68,WHITE,11)
            line(c,[(g+115,1290),(g+190,1290),(g+215,1465)],22);line(c,[(g+115,1290),(g+190,1290),(g+215,1465)],9,GREY);line(c,[(g+125,1290),(g+110,1465)],14);[el(c,g+q,1470,20,None,RED,8) for q in(110,215)]
            bubble(c,min(g+40,800),690,430,130,(20,150),'¡Con permiso!',pop(u,2.85),66)
        label(c,'10 MINUTOS',540,290,pop(u,.7),116,GRN,WHITE,-.03)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('5CC8A8'),hx('DDF9EC'));rays(c,540,700,WHITE,t,al=.22);o=t*330
        for i in range(6):
            x=(i*330-o)%1980-300;day(c,x,1290,290,['ENE','FEB','MAR','ABR','MAY','JUN'][i],'v',1,0,[RED,ORG,BL,GRN,PINK,hx('8C5BD6')][i])
        c.new_path();c.rectangle(-20,1455,1140,500);fs(c,hx('2F7F68'))
        ev(c,540,1140,t,.95,legs='walk',spd=9,L=(-120-40*sin(t*9),-120),R=(120-40*sin(t*9),-120),eyes='happy',mouth='grin');label(c,'MESES CAMINANDO',540,290,pop(t,.2),96,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('4A6FE0'),hx('BCD0FF'));rays(c,540,900,WHITE,t,al=.14);floor(c,hx('2A3F96'));k=pop(u,.05)
        with at(c,540,930,k,.02*sin(t*3)):
            CH=hx('FFCB3D');poly(c,[(-430,-330),(300,-330),(430,-240),(-300,-240)],hx('FFE08A'),14);poly(c,[(-430,-330),(-300,-240),(-300,420),(-430,330)],hx('E8A820'),14);rr(c,-300,-240,730,660,8,CH,14)
            for i in range(12):
                x=-215+(i%4)*187;y=-140+(i//4)*225
                if i in(2,5,11):el(c,x,y,74,70,hx('C98A14'),12);el(c,x+10,y+12,56,50,hx('9E6A08'),0)
                else:tick(c,x-6,y+6,38,pop(u,.15+i*.07),34)
        if u>1.6:
            x=lerp(1250,830,ease(u,1.6,.5));curve(c,(x+130,1370),(x+260,1390),(x+270,1290),16,hx('F7A6A0'),6);el(c,x+40,1330,120,72,GREY,12);el(c,x-60,1300,68,58,GREY,12);[el(c,x-60+e,1240,34,None,hx('F7A6A0'),10) for e in(-30,42)];el(c,x-75,1290,9,12,INK,0);el(c,x-128,1312,13,None,RED,6)
        label(c,'¿PERFECTOS? NO',540,250,pop(u,.1),96,INK,WHITE,-.03);label(c,'BUENÍSIMOS, SÍ',540,395,pop(u,1.9),96,YEL,INK,.02)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('FF7F6B'),hx('FFD6A8'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('A83E3A'))
        a=-.95*-1*sin(min(t,1.0)*pi/2) if t<1.0 else .95*math.exp(-1.5*(t-1.0))*cos((t-1.0)*5.2)
        with at(c,540-150*a,G-215,1.12,a):
            el(c,0,0,250,200,BL,14);c.new_path();c.arc(0,0,190,.15*pi,.85*pi);fs(c,None,16,YEL)
            c.new_path();c.move_to(-215,-60);c.curve_to(-190,-260,-120,-330,0,-330);c.curve_to(120,-330,190,-260,215,-60);c.close_path();fs(c,PINK,14)
            [el(c,0,q,18,None,YEL,8) for q in(-230,-150)]
            for e in(-1,1):limb(c,(e*165,-215),(e*225,-60),0,34,PINK);el(c,e*225,-55,28,None,SK)
            hd(c,0,-420,t,1.1,eyes='wide' if t<1.3 else 'happy',mouth='o' if t<1.3 else 'grin')
        label(c,'NO ES NO CAERSE',540,215,pop(t,.2),92,GREY,WHITE,-.03);label(c,'ES LEVANTARSE PRONTO',540,360,pop(t,1.75),84,GRN,WHITE,.02)
    else:
        u=t-s[1];bg(c,hx('27346E'),hx('7A6FD8'));rays(c,540,930,WHITE,t,al=.1);on=u>1.0;P=20*max(0,1-abs(u-1.0)*7)
        rr(c,150,730,780,520,90,hx('1B2145'),14);el(c,540,990+22,215,None,hx('0F1330'),0);el(c,540,975+P,210,None,GRN if on else RED,16)
        if on:poly(c,[(480,870+P),(480,1080+P),(660,975+P)],WHITE,12)
        else:[rr(c,540+e*55-28,880,56,190,14,WHITE,11) for e in(-1,1)]
        if on:[spark(c,540+cos(i*.785+t)*330,985+sin(i*.785+t)*330,44*abs(sin(t*5+i))+4,YEL) for i in range(8)]
        x=lerp(1300,800,ease(u,.4,.5));y=1240-90*(1 if .9<u<1.2 else 0)
        if u<1.6:limb(c,(1150,1500),(x-70,y-120),-30,64,PINK);el(c,x-80,y-130,52,None,SK)
        label(c,'¿Y TÚ?',540,300,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04);label(c,'¿QUÉ RETOMAS HOY?',540,1400,pop(u,.8),92,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
