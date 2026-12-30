import kit
from kit import *
from esc import floor,G
KEY=set('móvil hora media hilario jefe pequeño bolsillo vibra sopa ducha boca pierna otra leer cuatro dos débil orquesta cama atención pizza trozo borde hoy avisos llamadas casa lejos pereza veinticinco sola mundo duerme despertador feo gatos probó flan tercero cincuenta vista hijo bigote herramienta tú usas usa'.split())
SH=hx('7A4FD0');HR=hx('6B4526');SK=hx('EDB48C');BN=hx('F2A71B');PT=hx('35506B')
_h=kit.head
def beanie(c,col,r2):
    c.new_path();c.move_to(-128,-62);c.curve_to(-135,-225,135,-225,128,-62);c.close_path();fs(c,col)
    for i in(-1,0,1):line(c,[(i*62,-88),(i*40,-168)],7,r2)
    rr(c,-140,-104,280,54,24,r2);el(c,0,-196,36,None,WHITE,10)
def head2(c,x,y,t,eyes='half',mouth='frown',look=(0,0),k=1,r=0,style='tuft',**h):
    if style!='gorro':return _h(c,x,y,t,eyes,mouth,look,k,r,style=style,**h)
    _h(c,x,y,t,eyes,mouth,look,k,r,style='none',**h)
    with at(c,x,y,k,r):beanie(c,BN,hx('C97A0E'))
kit.head=head2
LK=dict(skin=SK,hair=HR,style='gorro',glasses=True)
def hil(c,x,y,t,k=1,**h):kit.guy(c,x,y,t,k,**{**dict(shirt=SH,pants=PT,tie=False),**LK,**h})
def mini(c,x,y,k=1,r=0,on=True):
    with at(c,x,y,k,r):rr(c,-34,-60,68,120,14,hx('2A2733'),9);rr(c,-24,-46,48,86,6,hx('9BEAFF') if on else hx('55596B'),0)
def jefe(c,x,y,t,k=1,mood='mad',La=(-150,-150),Ra=(150,-150),legs=True,tie=True,r=0,scr=hx('BDF0FF')):
    """movil con cara; origen pies"""
    with at(c,x,y,k,r):
        if legs:
            for e in(-1,1):limb(c,(e*40,-60),(e*48,-14),0,20,INK);rr(c,e*48-34,-26,70,32,14,hx('3A2A2A'),7)
        for e,p in((-1,La),(1,Ra)):limb(c,(e*92,-190),p,e*20,18,hx('2A2733'));el(c,*p,22,None,WHITE,8)
        rr(c,-105,-390,210,340,30,hx('2A2733'),12);rr(c,-88,-366,176,280,14,scr,0)
        for e in(-1,1):
            if mood in('sleep','happy'):
                c.new_path();c.arc(e*38,-285 if mood=='sleep' else -272,20,*((.1*pi,.9*pi) if mood=='sleep' else (1.1*pi,1.9*pi)));fs(c,None,9)
            else:
                el(c,e*38,-285,25,31,WHITE,7);el(c,e*38+4*sin(t*2),-280,10,None,INK,0)
                b=16 if mood=='mad' else -10;line(c,[(e*38-e*28,-322+b),(e*38+e*28,-326-b)],12)
        c.new_path()
        if mood=='mad':o=8+18*abs(sin(t*12));el(c,0,-215,34,o,hx('7A1F2B'),8)
        elif mood=='happy':c.arc(0,-232,34,.1*pi,.9*pi);fs(c,None,9)
        elif mood=='sad':c.arc(0,-190,30,1.2*pi,1.8*pi);fs(c,None,9)
        else:line(c,[(-20,-215),(20,-215)],9)
        if tie:poly(c,[(-14,-172),(14,-172),(10,-152),(22,-90),(0,-66),(-22,-90),(-10,-152)],RED,7)
def buzz(c,x,y,r,t,col=YEL):
    for e in(-1,1):
        for i in range(2):
            q=r+i*36+8*sin(t*40);c.new_path();c.arc(x,y,q,-.5 if e>0 else pi-.5,.5 if e>0 else pi+.5);fs(c,None,20);c.new_path();c.arc(x,y,q,-.5 if e>0 else pi-.5,.5 if e>0 else pi+.5);fs(c,None,10,col)
def s1(c,t,s):
    if t<s[1]:
        bg(c,hx('16B8A6'),hx('B8F5E3'));rays(c,540,900,WHITE,t,al=.17);floor(c,hx('0E7669'))
        hil(c,540,G,t,1.12,L=(-120,-40),R=(150,-190),bR=50,eyes='open',mouth='line',look=(.8,.3));mini(c,540+168,G-168-240,1.35,.12)
        bubble(c,790,600,330,130,(-60,150),'¿Qué hora es?',pop(t,.5),60)
    else:
        u=t-s[1];bg(c,hx('1D2150'),hx('5A4FA0'));floor(c,hx('12153A'));el(c,540,960,470,None,(.5,.9,1,.14),0)
        for i in range(14):spark(c,(i*271)%1080,470+(i*173)%420,8+(i%3)*4,WHITE,0)
        hil(c,540,G,t,1.12,L=(-60,-150),R=(60,-150),bL=50,bR=-50,eyes='wide',mouth='o',look=(0,.8));mini(c,540,G-168-165,1.5,0)
        for i,(q,f) in enumerate((('GATO',ORG),('RECETA',GRN),('BAILE',RED),('OTRO GATO',ORG),('PERRO',TEAL),('MÁS GATOS',ORG))):
            x=175 if i%2 else 905;y=1190-((u*260+(i//2)*235+(i%2)*110)%705)
            if u>.1+i*.1:label(c,q,x,y,.95,46,f,WHITE,.08*sin(t*4+i),18)
        clock(c,880,1290,92,(3+u*2),u*24)
    label(c,'¿QUÉ HORA ERA?',540,300,1,112,YEL,INK,-.03)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('FF7A59'),hx('FFD9B0'));rays(c,540,850,WHITE,t,al=.22);floor(c,hx('A33A26'));shadow(c,540,G,220);hil(c,540,G,t,1.25,L=(-120,-50),R=(165,-300+25*sin(t*14)),bR=50,eyes='open',mouth='grin');label(c,'HILARIO',540,310,pop(t,.1),150,INK,YEL,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('3454B4'),hx('A9BFF7'));floor(c,hx('1F3275'));hil(c,270,G,t,1.0,eyes='wide',mouth='wavy',look=(.8,.3),sweat=True,L=(-60,-20),R=(60,-20))
        k=pop(u,.1);rr(c,570,1130,430,280,16,hx('8A4B2A'),12);rr(c,540,1090,490,60,14,hx('B5713F'),12);jefe(c,785,1100,t,1.15*k,'mad',La=(-170,-120),Ra=(170,-290+30*sin(t*12)));rr(c,640,1200,290,110,14,YEL);text(c,'EL JEFE',785,1255,72,INK)
        bubble(c,770,480,440,130,(20,150),'¡Mírame!',pop(u,.6),84)
    else:
        u=t-s[2];bg(c,hx('F5C945'),hx('FFF0B8'));dots(c,hx('F8D566'));c.new_path();c.rectangle(-20,960,1140,1000);fs(c,PT,14)
        jefe(c,540,1200-60*0+300*(1-pop(u,.05)),t,1.35,'mad',La=(-190,-215),Ra=(190,-215),legs=False)
        c.new_path();c.move_to(230,990);c.line_to(850,990);c.line_to(820,1380);c.line_to(540,1470);c.line_to(260,1380);c.close_path();fs(c,hx('42617F'),14)
        c.set_dash([24,18]);line(c,[(262,1030),(818,1030)],8,YEL);line(c,[(285,1350),(540,1430),(795,1350)],8,YEL);c.set_dash([]);text(c,'BOLSILLO',540,1200,96,YEL,8)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('E8413C'),hx('FFB27A'));floor(c,hx('8E1F2A'))
        for i in range(8):x=(i*170-t*1600)%1360-140;line(c,[(x,520+(i*137)%800),(x+190,520+(i*137)%800)],12,(1,1,1,.6))
        hil(c,370,G,t,1.0,legs='walk',spd=22,lean=.18,L=(-150,-140),R=(170,-210),eyes='wide',mouth='talk',look=(.8,0),sweat=True)
        X=850;buzz(c,X,1010,150,t);jefe(c,X+6*sin(t*60),1180,t,.95,'mad');rr(c,710,1180,300,220,14,hx('8A4B2A'),12);label(c,'¡BZZZ!',540,330,pop(t,.1)*(1+.03*sin(t*40)),170,YEL,INK,-.04)
        return
    u=t-s[1]
    if u<1.05:
        bg(c,hx('F7B267'),hx('FFE8C7'));floor(c,hx('B06B2C'));hil(c,760+500*max(0,u-.35)**1.5,G,t,1.0,legs='walk',spd=20,lean=.15,eyes='wide',mouth='o',L=(-120,-130),R=(150,-140),look=(.8,0))
        rr(c,40,1080,560,50,14,WHITE);rr(c,100,1125,44,290,8,hx('8A4B2A'));rr(c,490,1125,44,290,8,hx('8A4B2A'));c.new_path();c.move_to(170,960);c.curve_to(190,1100,450,1100,470,960);c.close_path();fs(c,hx('3C8FD9'));el(c,320,960,150,34,hx('F58A2B'))
        a=sin(t*8)*.2;line(c,[(320+60,950),(480+40*a,800)],20);line(c,[(320+60,950),(480+40*a,800)],9,GREY)
        for i in range(3):q=(t*.7+i/3)%1;el(c,260+i*55,900-q*170,14+q*10,None,(1,1,1,.7*(1-q)),0)
        label(c,'ADIÓS, SOPA',540,300,pop(u,.05),120,INK,WHITE,-.03)
    elif u<2.0:
        bg(c,hx('8FD6EE'),hx('DDF5FB'))
        for i in range(8):
            for j in range(12):rr(c,i*145-10,j*135-10,135,125,10,hx('ABE2F2'),0)
        floor(c,hx('4E9DB8'));x=520+300*(u-1.05)
        hil(c,x,G,t,1.0,legs='walk',spd=20,lean=.15,eyes='wide',mouth='talk',look=(.8,0),shirt=SK,pants=SK,L=(-130,-150),R=(170,-200))
        rr(c,x-125,G-360,250,240,30,WHITE);[line(c,[(x-100+i*50,G-345),(x-100+i*50,G-135)],7,hx('9BC9E8')) for i in range(5)]
        for i in range(12):a=i*2.4+t*3;el(c,x+190*cos(a),G-440+250*sin(a),20+(i%3)*10,None,(1,1,1,.85),6)
        label(c,'ADIÓS, DUCHA',540,300,pop(u,1.05,.25),116,INK,WHITE,.03)
    else:
        v=u-2.0;bg(c,hx('E77FA8'),hx('FFD7E4'));floor(c,hx('A03E66'))
        kit.guy(c,320,G,t,1.02,shirt=hx('2FA36B'),pants=hx('2B3A67'),tie=False,skin=hx('D99A6C'),hair=hx('2A1B14'),style='melena',eyes='open' if v<1.3 else 'half',mouth='talk' if v<1.3 else 'o',L=(-130,-60),R=(150,-230+12*sin(t*8)),look=(.8,0))
        bubble(c,360,500,560,150,(-20,150),'Cariño, tengo que...',pop(v,.1),62)
        if v>.7:
            p=ease(v,.7,.8);hil(c,800+500*p**2,G,t,1.0,legs='walk',spd=20,lean=.15,eyes='wide',mouth='o',L=(-120,-130),R=(150,-140))
        else:hil(c,800,G,t,1.0,eyes='wide',mouth='line',look=(1,0))
        if v>1.2:text(c,'...',330,1000,1)
        label(c,'ADIÓS, FRASE',540,270,pop(v,.55),116,INK,WHITE,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('F2C230'),hx('FFF0B0'));rays(c,540,1200,WHITE,t,al=.25);floor(c,hx('B8860F'));j=7*sin(t*55)
        hil(c,540+j*.4,G,t,1.15,L=(-90,-10),R=(125,-20),eyes='wide',mouth='o',look=(.4,1));buzz(c,590,1310,150,t,RED);label(c,'¿BZZ?',540,330,pop(t,1.0),160,RED,WHITE,-.04)
    else:
        u=t-s[1];bg(c,hx('F29BB0'));c.new_path();c.rectangle(560,-20,560,2000);fs(c,hx('6FC3D8'),0);floor(c,hx('7A4A5A'));rr(c,535,-20,56,G,0,WHITE,12)
        hil(c,275,G,t,.98,L=(-40,30),R=(70,40),eyes='wide',mouth='wavy',look=(1,0),sweat=True)
        rr(c,670,1190,340,210,24,hx('8C5BD6'),12);rr(c,640,1130,400,90,40,hx('A97BEA'),12);jefe(c,840,1150,t,.95,'sleep',La=(-130,-90),Ra=(130,-90),legs=False,scr=hx('7F8FB8'))
        for i in range(3):q=(t*.6+i/3)%1;text(c,'z',900+q*90,760-q*190,60+q*60,WHITE,8)
        label(c,'PIERNA FANTASMA',540,300,pop(u,.15),104,INK,YEL,-.03)
def s5(c,t,s):
    m=t>=s[1];bg(c,hx('5B8C5A'),hx('CFE8B8'));floor(c,hx('35573A'))
    rr(c,170,820,560,520,80,hx('C4553B'),13);rr(c,140,1080,110,300,40,hx('A8432C'),12);rr(c,650,1080,110,300,40,hx('A8432C'),12)
    hil(c,440,G,t,1.02,legs='sit',L=(-85,-120),R=(85,-120),eyes='closed' if m else 'half',mouth='wavy' if m else 'line',look=(0,.8),hr=.14 if m else 0)
    x,y=440,1390-1.02*285
    for e in(-1,1):poly(c,[(x,y+30),(x+e*175,y-10),(x+e*175,y-215),(x,y-170)],hx('2F6FB5'),12)
    text(c,'EL LIBRO',x,y-90,1) if 0 else None;rr(c,x-120,y-140,240,76,10,CREAM,7);text(c,'PÁGINA 2',x,y-101,50,INK)
    el(c,880,1080,130,24,hx('8A4B2A'),12);line(c,[(880,1100),(880,G)],40);line(c,[(880,1100),(880,G)],20,hx('8A4B2A'))
    if m:
        u=t-s[1]
        for a,b,r in((x-175,y-215,60),(x+175,y-215,60),(300,860,80)):
            for i in range(5):an=i*pi/8;line(c,[(a,b),(a+(r if a<x else -r)*1.6*cos(an),b+r*1.6*sin(an))],6,WHITE)
            for q in(.6,1.1):line(c,[(a+(r if a<x else -r)*q*1.3*cos(i*pi/8),b+r*q*1.3*sin(i*pi/8)) for i in range(5)],5,WHITE)
        rr(c,800,480,230,260,14,WHITE,12);rr(c,800,480,230,70,14,RED,12);n=min(3,int(u/.38));text(c,['MES 1','MES 2','MES 3','MES 4'][n],915,517,50,WHITE);text(c,'pág.',915,600,56,INK);text(c,'2',915,680,110,RED)
        label(c,'4 MESES DESPUÉS',540,300,pop(u,.05),104,INK,WHITE,-.03)
    else:mini(c,880+5*sin(t*50),1000,1.1);buzz(c,880,1000,75,t);label(c,'HOY SÍ LEO',540,300,pop(t,.15),130,YEL,INK,-.03)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('43B8E8'),hx('CDEFFC'));rays(c,540,800,WHITE,t,al=.2);floor(c,hx('1F6E94'));k=.95+.05*abs(sin(t*6))
        hil(c,540,G,t,1.1,L=(-235,-265),R=(235,-265),bL=70,bR=-70,eyes='angry',mouth='smile')
        for e in(-1,1):el(c,540+e*195,G-165-245,62*k,44*k,SH,10)
        for e in(-1,1):line(c,[(540+e*258-40,G-1.1*415),(540+e*258+40,G-1.1*415)],1)
        label(c,'DÉBIL',540,310,pop(t,.3),150,GREY,WHITE,-.03);X_(c,540,310,95,pop(t,1.0),48)
    else:
        u=t-s[1];bg(c,hx('232659'),hx('6660A8'));floor(c,hx('151739'),1420);j=8*sin(t*30)
        rr(c,60,760,960,360,40,hx('8A4B2A'),14);rr(c,370,880+j*.3,340,170,60,WHITE,12);kit.head(c,540,960+j*.5,t,'wide','wavy',(sin(t*7),0),k=1.05,sweat=True,**LK)
        c.new_path();c.move_to(60,1130);c.curve_to(300,1060,780,1060,1020,1130);c.line_to(1020,1440);c.line_to(60,1440);c.close_path();fs(c,hx('E8593C'),14)
        for i in range(5):line(c,[(150+i*195,1130),(150+i*195,1425)],10,hx('F58A6B'))
        jefe(c,300,1130+j,t,.66,'mad',La=(-150,-250+40*sin(t*20)),Ra=(140,-210),legs=False,tie=False,scr=YEL)
        with at(c,285,990+j,.9,.25):poly(c,[(-10,-12),(-150,-60),(-150,60),(-10,12)],YEL,10);rr(c,-20,-14,130,28,10,YEL,9)
        jefe(c,870,1130-j,t+1,.66,'mad',La=(-140,-210),Ra=(150,-250),legs=False,tie=False,scr=hx('9AF0C0'))
        dy=1270;rr(c,370,dy-70,340,170,40,RED,13);el(c,540,dy-70,170,48,WHITE,12)
        for e in(-1,1):a=abs(sin(t*14+(e>0)*1.57));line(c,[(540+e*250,dy-190-60*a),(540+e*70,dy-90-60*a)],24);line(c,[(540+e*250,dy-190-60*a),(540+e*70,dy-90-60*a)],12,hx('E8C98A'))
        for i in range(5):q=(t*.8+i/5)%1;note(c,150+i*190,760-q*230,1.5*min(1,(1-q)*4,q*6),[YEL,WHITE,hx('9AF0C0')][i%3])
        label(c,'A DORMIR... ¿NO?',540,280,pop(u,.2),104,YEL,INK,-.03)
def pizza(c,x,y,r,left,t):
    n=8
    el(c,x,y,r+34,None,hx('D9DEE8'),12)
    for i in range(left):
        a=-pi/2+i*2*pi/n;c.new_path();c.move_to(x,y);c.arc(x,y,r,a,a+2*pi/n);c.close_path();fs(c,hx('C9803A'),9);c.new_path();c.move_to(x,y);c.arc(x,y,r*.86,a,a+2*pi/n);c.close_path();fs(c,hx('FFD25A'),6)
        for q,o in((.6,.3),(.68,.7),(.35,.5)):el(c,x+r*q*cos(a+2*pi/n*o),y+r*q*sin(a+2*pi/n*o),r*.075,None,RED,6)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('F4564E'),hx('FFC29A'));rays(c,540,860,WHITE,t,18,.2,.2);k=pop(t,.05,.3);
        with at(c,540,900,max(k,.01),.12*sin(t*2)):pizza(c,0,0,380,8,t)
        label(c,'TU ATENCIÓN',540,300,pop(t,.5),130,YEL,INK,-.03)
    elif t<s[1]+2.25:
        u=t-s[1];bg(c,hx('4A9E8E'),hx('C2EEDD'));n=max(1,8-int(u/.28));pizza(c,540,960,235,n,t)
        for i,(x,y) in enumerate(((170,680),(910,700),(170,1330),(910,1330))):
            jefe(c,x+8*sin(t*30+i),y+110,t+i,.62,'happy',La=(-150,-170 if x>540 else -250),Ra=(150,-170 if x<540 else -250),tie=False,scr=[hx('9BEAFF'),hx('FFC9DC'),hx('C9F7B0'),YEL][i])
            if u>.3+i*.4:
                with at(c,x+(100 if x<540 else -100),y+(-5),.8,.4 if x<540 else -.4):poly(c,[(-55,-60),(55,-60),(0,70)],hx('FFD25A'),9);line(c,[(-55,-60),(55,-60)],22);line(c,[(-55,-60),(55,-60)],12,hx('C9803A'));el(c,0,-15,14,None,RED,5)
        label(c,'¡DING!',540,300,pop((u%.56),0,.15),150,RED,WHITE,-.04)
    else:
        u=t-s[1]-2.25;bg(c,hx('5F6B85'),hx('B9C3D6'));floor(c,hx('3D465C'));hil(c,540,G,t,1.05,eyes='wide',mouth='frown',look=(0,.8),L=(-130,-130),R=(130,-130),bL=50,bR=-50)
        el(c,540,1165,250,56,hx('D9DEE8'),12);el(c,540,1155,190,34,WHITE,7);c.new_path();c.arc(540,1235,130,1.2*pi,1.8*pi);fs(c,None,52);c.new_path();c.arc(540,1235,130,1.2*pi,1.8*pi);fs(c,None,32,hx('C9803A'))
        label(c,'TU VIDA: EL BORDE',540,300,pop(u,.1),98,INK,WHITE,-.03)
def bellic(c,x,y,k,r=0,col=YEL):
    with at(c,x,y,k,r):el(c,0,72,24,None,INK,0);c.new_path();c.move_to(-85,50);c.curve_to(-60,20,-70,-90,0,-90);c.curve_to(70,-90,60,20,85,50);c.close_path();fs(c,col,11);el(c,0,-98,14,None,col,8)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('F58A2B'),hx('FFE1A8'));rays(c,540,900,WHITE,t,18,.2,.25);floor(c,hx('A8540F'));hil(c,540,G,t,1.2,L=(-140,-60),R=(190,-400),bR=60,eyes='open',mouth='smile',look=(.4,-.8));label(c,'HOY MISMO',540,300,pop(t,.1),140,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('6A5BE0'),hx('CFC8FF'));dots(c,hx('7E70EA'))
        def f():
            rows=(('Juegos',0),('Ofertas',0),('Vídeos',0),('Memes',0),('Tu gente',1))
            for i,(q,on) in enumerate(rows):
                y=-330+i*158;rr(c,-245,y-62,490,128,24,hx('E9FBE9') if on else WHITE,7);text(c,q,-215,y,60,INK,al=0,maxw=290)
                z=0 if on else ease(u,.6+i*.3,.18);rr(c,95,y-32,124,66,33,GRN if z<.5 else GREY,8);el(c,lerp(186,128,z),y+1,26,None,WHITE,7)
        phone(c,540,900,620,1010,pop(u,0,.25),0,hx('DDE3F5'),f)
        if u>2.4:
            for i in range(3):q=(u*.8+i/3)%1;poly(c,[(965,1190-q*260),(935,1160-q*260),(950,1140-q*260),(965,1155-q*260),(980,1140-q*260),(995,1160-q*260)],RED,6)
        for i in range(4):
            d=max(0,u-.6-i*.3)
            if 0<d<1.2:bellic(c,870+130*d,560+i*158+900*d*d,.6,d*4)
        label(c,'1. SILENCIO',540,265,pop(u,.05),116,GRN,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('7CCB6B'),hx('DDF6C6'));el(c,880,560,80,None,YEL);floor(c,hx('3F8A3C'));p=pop(t,.5)
        poly(c,[(250,820),(830,820),(830,G),(250,G)],hx('3C8FD9'),14);poly(c,[(180,840),(540,560),(900,840)],RED,14)
        for i in range(3):line(c,[(262,920+i*140),(818,920+i*140)],6,hx('2F74B5'))
        c.new_path();c.arc(540,1120,150,pi,2*pi);c.line_to(690,G);c.line_to(390,G);c.close_path();fs(c,hx('2A2347'),13)
        jefe(c,540,G+4,t,.8*max(p,.01),'sad' if t<1.6 else 'happy',La=(-120,-100),Ra=(120,-100));rr(c,405,730,270,84,14,CREAM,10);text(c,'MÓVIL',540,772,68,INK)
        label(c,'2. SU PROPIA CASA',540,290,pop(t,.1),100,GRN,WHITE,-.03)
    else:
        u=t-s[1];v=u>1.35;bg(c,hx('F7D08A'),hx('FFF2D6'));floor(c,hx('B98238'))
        if not v:
            hil(c,210,G,t,.85,eyes='happy',mouth='smile',L=(-90,-60),R=(120,-100));rr(c,80,1150,330,44,12,hx('8A4B2A'));rr(c,100,1190,34,210,6,hx('8A4B2A'));rr(c,355,1190,34,210,6,hx('8A4B2A'))
            q=ease(u,.1,.9);x=lerp(520,890,q);poly(c,[(x-90,1230),(x+90,1230),(x+90,G),(x-90,G)],hx('3C8FD9'),11);poly(c,[(x-115,1240),(x,1130),(x+115,1240)],RED,11);el(c,x,1330,48,56,hx('2A2347'),9)
            c.set_dash([30,24]);line(c,[(430,1060),(x+60,1060)],11,INK);c.set_dash([]);poly(c,[(x+60,1025),(x+110,1060),(x+60,1095)],INK,6);label(c,'LEJOS',650,860,pop(u,.2),130,ORG,WHITE,-.03)
        else:
            w=u-1.35;rr(c,90,960,760,300,90,hx('3FA796'),13);rr(c,60,1180,820,180,50,hx('57C2B0'),13);rr(c,110,1350,60,60,10,hx('8A4B2A'));rr(c,770,1350,60,60,10,hx('8A4B2A'))
            rr(c,330,1130,330,120,60,SH,12);rr(c,620,1150,230,84,40,PT,12);rr(c,810,1110,60,120,26,hx('3A2A2A'),10)
            with at(c,260,1110,1,-1.2):kit.head(c,0,0,t,'half','smile',**LK)
            limb(c,(430,1190),(600,1000-10*sin(t*3)),30,34,SH);el(c,600,1000-10*sin(t*3),26,None,SK,9)
            bubble(c,640,720,600,200,(-230,200),'Uf... mejor\nme quedo aquí',pop(w,.1),76)
            label(c,'PEREZA: CONTRATADA',540,330,pop(w,1.5),88,INK,YEL,-.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('E94F64'),hx('FFC4B8'));rays(c,540,900,WHITE,t,16,.2,.18);el(c,540,900,370,None,WHITE,16);a=2*pi*25/60
        q=ease(t,.5,1.4);c.new_path();c.move_to(540,900);c.arc(540,900,310,-pi/2,-pi/2+a*max(q,.01));c.close_path();fs(c,GRN,10)
        for i in range(12):b=i*pi/6;line(c,[(540+325*cos(b),900+325*sin(b)),(540+352*cos(b),900+352*sin(b))],10)
        el(c,540,900,130,None,CREAM,12);text(c,'25',540,900,150,INK)
        label(c,'3. 25 MINUTOS',540,290,pop(t,.1),116,GRN,WHITE,-.03);label(c,'UNA SOLA COSA',540,1390,pop(t,1.9),96,INK,YEL,.02)
    else:
        u=t-s[1];bg(c,hx('171A45'),hx('43409A'))
        for i in range(26):spark(c,(i*271)%1080,150+(i*173)%1250,8+(i%3)*5,WHITE,0)
        y=860+12*sin(t*3);x=540
        for e in(-1,1):limb(c,(x+e*110,y+270),(x+e*130,y+430),0,34,hx('2F8FD0'));rr(c,x+e*130-50,y+420,106,46,20,WHITE,10)
        limb(c,(x-270,y+60),(x-370,y+190),30,34,hx('2F8FD0'));el(c,x-370,y+190,32,None,WHITE,9)
        el(c,x,y,300,None,hx('3FA9E8'),15);c.save();el(c,x,y,292,None,None,0);c.new_path();c.arc(x,y,292,0,2*pi);c.clip()
        for p in(((-260,-140),(-90,-250),(20,-170),(-60,-90),(-190,-60)),((90,-210),(260,-140),(280,20),(190,30),(160,-90)),((-230,100),(-110,140),(-90,250),(-220,240)),((90,160),(220,130),(180,260),(80,260))):poly(c,[(x+a,y+b) for a,b in p],hx('5CC463'),9)
        c.restore();rr(c,x-180,y-90,160,88,34,INK);rr(c,x+20,y-90,160,88,34,INK);line(c,[(x-30,y-60),(x+30,y-60)],14);line(c,[(x-150,y-65),(x-110,y-65)],9,WHITE);line(c,[(x+50,y-65),(x+90,y-65)],9,WHITE)
        c.new_path();c.arc(x,y+40,95,.12*pi,.88*pi);fs(c,None,15);limb(c,(x+270,y+40),(x+350,y-130),-40,34,hx('2F8FD0'));el(c,x+350,y-150,36,None,WHITE,9);rr(c,x+338,y-225,30,70,14,WHITE,9)
        label(c,'"TRANQUILO, HILARIO"',540,300,pop(u,.15),78,YEL,INK,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('2A2F6B'),hx('7B79C9'));floor(c,hx('1B1E4A'));rr(c,30,1000,560,300,30,hx('8A4B2A'),13);rr(c,60,1020,170,110,40,WHITE,11);kit.head(c,200,1030,t,'closed','smile',r=-.5,k=.85,**LK);rr(c,60,1130,560,230,40,hx('3FA796'),13)
        x=lerp(690,805,ease(t,.3,1.4));jefe(c,x,G,t,.95,'sad',La=(-130,-260),Ra=(150,-90));
        with at(c,x+165,G-60,1):rr(c,-55,-60,110,110,16,ORG,10);c.new_path();c.arc(0,-60,24,pi,2*pi);fs(c,None,9)
        label(c,'4. CAMAS SEPARADAS',540,300,pop(t,.1),86,GRN,WHITE,-.03)
    else:
        u=t-s[1];z=u>2.15
        if not z:
            bg(c,hx('F7B733'),hx('FFF0C0'));rays(c,540,880,WHITE,t,al=.3);floor(c,hx('B57A12'));j=7*sin(t*44) if u<1.2 else 0;x,y=540+j,1000
            for e in(-1,1):line(c,[(x+e*120,y+230),(x+e*190,G-10)],44);line(c,[(x+e*120,y+230),(x+e*190,G-10)],24,GREY);el(c,x+e*165,y-275,100,72,hx('E0A35F'),13)
            line(c,[(x,y-270),(x,y-350)],26);el(c,x,y-360,34,None,RED,10);el(c,x,y,290,None,hx('56B08C'),16);el(c,x,y,235,None,CREAM,11)
            for e,q in((-1,40),(1,54)):el(c,x+e*80,y-60,q,q*1.15,WHITE,10);el(c,x+e*70,y-50,12,None,INK,0)
            el(c,x,y+10,34,28,ORG,9);c.new_path();c.arc(x,y+60,90,.1*pi,.9*pi);c.close_path();fs(c,hx('7A1F2B'),11);[rr(c,x-50+i*46,y+86,28,34,5,WHITE,6) for i in(0,2)]
            label(c,'FEO, PERO FIEL',540,300,pop(u,1.0),112,INK,WHITE,-.03)
        else:
            w=u-2.15;bg(c,hx('8C5BD6'),hx('E3CCFF'));dots(c,hx('9D70E0'))
            def f():
                fs(c,None,0);c.new_path();c.rectangle(-300,-560,600,1120);fs(c,hx('FFD9A0'),0);y=40+30*abs(sin(t*9))*-1
                for e in(-1,1):poly(c,[(e*150,y-120),(e*140,y-250),(e*50,y-170)],ORG,11);limb(c,(e*100,y+150),(e*170,y+60-70*sin(t*9+e)),0,38,ORG)
                el(c,0,y+230,130,150,ORG,12);el(c,0,y,180,150,ORG,13)
                for e in(-1,1):el(c,e*70,y-20,36,44,WHITE,9);el(c,e*70+8*sin(t*6),y-14,15,24,INK,0);[line(c,[(e*95,y+50+i*24),(e*210,y+35+i*36)],7) for i in(0,1)]
                poly(c,[(-18,y+36),(18,y+36),(0,y+56)],hx('E8707A'),7);c.new_path();c.arc(0,y+66,34,.1*pi,.9*pi);fs(c,None,9)
            phone(c,540,890,560,960,1,.03*sin(t*4),WHITE,f);X_(c,540,900,220,pop(w,1.0),84);label(c,'GATO BAILÓN 3',540,300,pop(w,.1),104,ORG,WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        m=t>1.3;bg(c,hx('F06FA0'),hx('FFD3E2'));rays(c,540,950,WHITE,t,al=.2);floor(c,hx('A83766'));w=.10*sin(t*24) if m else 0
        hil(c,300,G,t,1.0,lean=w*.6,eyes='wide',mouth='wavy',L=(-110,-100+15*sin(t*40)),R=(110,-100-15*sin(t*40)),sweat=True,hr=w,look=(.8,0))
        X=800;el(c,X,1370,210,34,WHITE,11)
        with at(c,X,1360,1,0):
            d=60*sin(t*24);c.new_path();c.move_to(-165,0);c.curve_to(-150,-100,-120+d*.5,-200,-105+d,-250);c.line_to(105+d,-250);c.curve_to(120+d*.5,-200,150,-100,165,0);c.close_path();fs(c,hx('F7CE62'),13);el(c,d,-250,107,28,hx('9C5420'),11)
            for e in(-1,1):el(c,e*40+d*.55,-140,20,26,WHITE,7);el(c,e*40+d*.55,-136,8,None,INK,0)
            c.new_path();c.arc(d*.4,-85,22,1.15*pi,1.85*pi);fs(c,None,9)
        label(c,'DÍA 1',540,300,pop(t,.9),150,INK,YEL,-.04);text(c,'=',545,1180,170,WHITE,11) if m else None
    else:
        u=t-s[1];bg(c,hx('3FB37F'),hx('CDF5DC'));rays(c,540,800,YEL,t,18,.25,.3);floor(c,hx('1F6E4A'));n=int(lerp(2,50,cl((u-.4)/1.2)))
        for i in range(10):
            if n>49:q=((u-1.6)*.6+i*.1)%1;el(c,100+i*98,430+q*900,14,None,[RED,YEL,hx('3C8FD9'),ORG][i%4],6)
        hil(c,540,G,t,1.12,L=(-110,-150),R=(110,-150),bL=50,bR=-50,eyes='happy' if n>49 else 'wide',mouth='grin' if n>49 else 'o',look=(0,.6))
        x,y=540,1090
        for e in(-1,1):poly(c,[(x,y+175),(x+e*250,y+130),(x+e*250,y-70),(x,y-20)],CREAM,13);[line(c,[(x+e*40,y+25+i*34),(x+e*215,y-12+i*34)],6,GREY) for i in range(4)]
        if n<50:q=(t*7)%1;poly(c,[(x,y+175),(x+250*cos(q*pi),y+130-150*sin(q*pi)),(x+250*cos(q*pi),y-70-150*sin(q*pi)),(x,y-20)],WHITE,9)
        label(c,f'PÁGINA {n}',540,300,pop(u,.05),140,YEL,INK,-.04)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('FFB86B'),hx('FFE9C9'));floor(c,hx('B5713F'));q=ease(t,.7,.5);el(c,540,820,420,None,(1,1,.8,.35*q),0)
        hil(c,540,G,t,1.2,L=(-120,-50),R=(120,-50),eyes='half' if q<.3 else 'wide',mouth='line' if q<.3 else 'o',look=(0,lerp(1,-.4,q)),hr=0,hy=30*(1-q));label(c,'LEVANTÓ LA VISTA',540,280,pop(t,.7),100,INK,YEL,-.03)
        line(c,[(860,900),(860,680)],50) if q>.3 else None;poly(c,[(790,720),(860,610),(930,720)],GRN,12) if q>.3 else None;line(c,[(860,890),(860,710)],28,GRN) if q>.3 else None
    else:
        u=t-s[1];bg(c,hx('4C8DF0'),hx('CFE2FF'));rays(c,740,1000,WHITE,t,al=.2);floor(c,hx('244F96'))
        hil(c,280,G,t,1.0,L=(-130,-190),R=(130,-190),eyes='wide',mouth='o',look=(1,.2));k=.78
        if u>.75:
            for i in range(6):a=i*pi/3+t;spark(c,760+195*cos(a),1025+195*sin(a),24*abs(sin(t*5+i))+14,YEL)
        kit.guy(c,760,G,t,k,shirt=hx('F4564E'),pants=hx('2B3A67'),tie=False,skin=SK,hair=HR,style='tuft',eyes='half',mouth='smile',must=u>.75,L=(-120,-10),R=(110,-230),bR=60,look=(-.7,0))
        bubble(c,760,630,500,130,(0,160),'Hola, papá.',pop(u,1.35),80);label(c,'¿¡BIGOTE!?',540,310,pop(u,.8),150,YEL,INK,-.04)
def s14(c,t,s):
    if t<s[1]:
        m=t>1.65;bg(c,hx('2F9E8F'),hx('C5F2E3'));rays(c,540,850,WHITE,t,al=.17);floor(c,hx('17665B'))
        rr(c,560,G-130,470,140,18,RED,13);jefe(c,795,G-60,t,.8,'happy',La=(-130,-230),Ra=(130,-230),legs=False,tie=False)
        for e,col in((-1,GREY),(1,ORG)):line(c,[(795+e*165,G-110),(795+e*165,G-330)],44);line(c,[(795+e*165,G-110),(795+e*165,G-330)],24,col)
        rr(c,585,G-385,90,62,14,GREY,11);rr(c,905,G-385,110,74,8,GREY,11);rr(c,560,G-130,470,140,18,RED,13);rr(c,745,G-150,100,44,14,YEL,9);text(c,'HERRAMIENTAS',795,G-48,60,WHITE,maxw=420)
        hil(c,300,G,t,1.1,L=(-60,20),R=(115,-300) if m else (110,-30),bR=50,eyes='open',mouth='grin' if m else 'smile',tie=m,look=(.5,0));label(c,'EL JEFE ERES TÚ',540,310,pop(t,1.75),116,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('4B2E9E'),hx('B796F2'));rays(c,540,930,WHITE,t,al=.12);floor(c,hx('2D1968'));a=.16*sin(t*2.6)
        hil(c,235,G-25,t,.82,L=(-70,-60),R=(110,-140),eyes='open',mouth='line',look=(1,0));jefe(c,850,G-25,t,1.0,'mad' if a>0 else 'happy',La=(-150,-190),Ra=(140,-90))
        w=70*sin(t*3);y=G-25-235;curve(c,(325,y),((325+700)/2,y+20),(700,y+12),20,hx('E8C98A'),8);poly(c,[(512+w,y+8),(545+w,y-28),(578+w,y+8),(545+w,y+46)],RED,10);line(c,[(545,G-20),(545,G-90)],12)
        label(c,'¿LO USAS?',400,280,pop(u,.5),130,GRN,WHITE,-.04);label(c,'¿O TE USA ÉL?',600,460,pop(u,1.35),116,RED,WHITE,.03)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
