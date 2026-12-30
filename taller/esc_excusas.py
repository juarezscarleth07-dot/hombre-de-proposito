import kit
from kit import *
from esc import floor,G
KEY=set('excusas excusa buenísimas problema leandro nadar restaurante tiempo cansado patatas postre moja sofá horas miedo bigote postizo chicle alimenta fácil sola cázala verdad primero pica respuesta diez minutos piscina salida amigo hora martes sueño frío pato solo cerró clientes vete casa favorita'.split())
SKY_=hx('7CC8F0');CR=hx('FFF3D6');BLO=hx('E9B949');AQ=hx('27B7D6');DEEP=hx('1779B5');VIO=hx('9B6BE0');WOOD=hx('B5713F');BR=hx('8A4B2A')
_head=kit.head
def head2(c,x,y,t,ex=(),**h):
    if 'tir' in ex:
        for e in(-1,1):
            line(c,[(e*50,-208),(e*62,4)],34);line(c,[(e*50,-208),(e*62,4)],20,RED);el(c,e*61,-6,11,None,YEL,5)
    if 'ray' in ex:
        for q in(-170,-105,-40):rr(c,-97+(6 if q>-60 else 0)*0,q,194,30,6,NAVY,0)
    _head(c,x,y,t,**h)
    with at(c,x,y,h.get('k',1),h.get('r',0)):
        if 'gorro' in ex:
            c.new_path();c.move_to(-127,-52);c.curve_to(-130,-215,130,-215,127,-52);c.curve_to(60,-78,-60,-78,-127,-52);c.close_path();fs(c,ORG);curve(c,(-70,-150),(0,-178),(70,-150),14,WHITE)
        if 'gafas' in ex:
            line(c,[(-125,-112),(125,-112)],22)
            for e in(-1,1):el(c,e*48,-112,44,34,hx('BDF4FF'),12);line(c,[(e*48-14,-104),(e*48+8,-126)],8,WHITE)
        if 'chef' in ex:
            for a in((-75,-250,62),(0,-285,75),(75,-250,62)):el(c,*a,None,INK,18)
            for a in((-75,-250,62),(0,-285,75),(75,-250,62)):el(c,*a,None,WHITE,0)
            rr(c,-105,-235,210,100,14,WHITE,10);rr(c,-98,-245,196,40,10,WHITE,0)
        if 'safari' in ex:
            c.new_path();c.move_to(-110,-110);c.curve_to(-100,-250,100,-250,110,-110);c.close_path();fs(c,hx('D9B77A'));rr(c,-108,-140,216,30,8,BR,8);rr(c,-185,-118,370,36,18,hx('D9B77A'))
kit.head=head2
LK=dict(skin=SKIN,hair=BLO,style='flat',beard=True)
def lea(c,x,y,t,k=1,ex=('tir',),**h):guy(c,x,y,t,k,**{**dict(shirt=CR,pants=hx('3E5C8A'),tie=False,ex=ex),**LK,**h})
def nad(c,x,y,t,k=1,**h):lea(c,x,y,t,k,**{**dict(ex=('ray','gorro','gafas'),style='none',shirt=WHITE,pants=NAVY),**h})
def water(c,y,t,col=AQ,amp=14,al=1):
    p=[(i*40-40,y+amp*sin(i*.55+t*4)) for i in range(30)]+[(1160,2000),(-60,2000)];poly(c,p,col+(al,),10)
    for i in range(12):x=(i*217+t*40)%1250-90;yy=y+80+(i*97)%330;c.new_path();c.arc(x,yy,42,1.15*pi,1.85*pi);fs(c,None,9,(1,1,1,.55))
def miedo(c,x,y,k,t,must=(0,0,0),eyes=1,look=(0,0)):
    with at(c,x+5*sin(t*45),y,k):
        c.new_path();c.move_to(-120,0);c.curve_to(-150,-330,150,-330,120,0)
        for i in range(4):a=120-i*60;c.curve_to(a-10,-34,a-50,-34,a-60,0)
        c.close_path();fs(c,VIO,12)
        for e in(-1,1):el(c,e*44,-165,38,46,WHITE,9);el(c,e*44+look[0]*14,-160+look[1]*18,11,None,INK,0);line(c,[(e*22,-236),(e*82,-218)],11)
        c.new_path();c.move_to(-40,-70);c.curve_to(-20,-92,-12,-50,4,-72);c.curve_to(18,-92,28,-52,44,-72);fs(c,None,9)
        for e in(-1,1):limb(c,(e*105,-90),(e*60,-40),e*-20,20,VIO)
        if must:bigote(c,must[0],-100+must[1],1.15,must[2])
def bigote(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):
        for e in(-1,1):c.new_path();c.move_to(0,-12);c.curve_to(e*30,-34,e*62,-10,e*100,-34);c.curve_to(e*95,22,e*40,34,0,10);c.close_path();fs(c,INK,6)
def globo(c,x,y,w,h,s,size,r=0,f=WHITE,k=1,col=INK):bubble(c,x,y,w,h,(-w*.3,h*.5+70),s,k,size,f,col,r)
def steam(c,x,y,t,col=(1,1,1)):
    for i in range(3):q=(t*.6+i/3)%1;a=x-70+i*70;yy=y-q*150;c.new_path();c.move_to(a,yy);c.curve_to(a+28,yy-26,a-28,yy-56,a,yy-86);fs(c,None,12,col+(1-q,))
def plate(c,x,y,k=1):
    with at(c,x,y,k):el(c,0,0,330,75,WHITE,13);el(c,0,-10,235,45,hx('E3ECF4'),7)
def patito(c,x,y,k,t,flip=1,sleepy=False):
    with at(c,x,y,k*flip,.05*sin(t*4),k):
        rr(c,-190,-55,380,120,60,YEL,13);el(c,-205,-20,50,28,YEL,10)
        limb(c,(150,-20),(165,-130),0,56,YEL);el(c,170,-170,72,None,YEL,12)
        poly(c,[(225,-190),(300,-165),(225,-140)],ORG,9)
        if sleepy:line(c,[(170,-185),(212,-185)],9)
        else:el(c,192,-188,12,15,INK,0)
def local(c,t,cerrado=False):
    rr(c,130,560,820,840,14,hx('F2C48A'),14);rr(c,200,850,250,360,14,hx('BDE8FF') if not cerrado else hx('5E6C80'),12);rr(c,540,820,330,580,14,BR,13)
    for i in range(8):
        x=100+i*110;c.new_path();c.move_to(x,650);c.line_to(x+110,650);c.line_to(x+110,770);c.arc(x+55,770,55,0,pi);c.close_path();fs(c,RED if i%2 else WHITE,10)
    rr(c,170,470,740,170,24,INK,12);text(c,'CASA EXCUSA',540,555,112,YEL,maxw=680)
def s1(c,t,s):
    if t<s[1]:
        bg(c,hx('7A3FD0'),hx('F29AD0'));rays(c,540,850,YEL,t,18,.35,.3);floor(c,hx('4A2390'))
        lea(c,540,G,t,1.1,L=(-180,-45),R=(180,-45),bL=40,bR=-40,ex=('tir','chef'),eyes='happy',mouth='grin')
        globo(c,540,1095,360,130,'ES QUE...',84,.03*sin(t*5),YEL,.9+.1*pop(t,.05));el(c,540,1180,240,24,hx('DDE4EE'),10)
        for i in range(5):spark(c,[170,290,230,800,900][i],[620,780,960,700,880][i],52*pop(t,.3+i*.16)+.01,YEL)
    else:
        u=t-s[1];bg(c,hx('E8413C'),hx('FFB27A'));rays(c,540,900,INK,t,al=.08);floor(c,hx('8E1F2A'));j=5*sin(t*50)
        d=1-ease(u,0,.22);lea(c,540,G+10,t,.86,L=(-160,-440),R=(160,-440),bL=-30,bR=30,eyes='wide',mouth='wavy',sweat=True,look=(0,-.9))
        with at(c,540+j,700-500*d,1,.012*sin(t*40)):
            rr(c,-400,-200,800,300,60,WHITE,16);poly(c,[(-250,92),(-290,170),(-150,92)],WHITE,0);line(c,[(-250,100),(-290,170),(-150,100)],14);text(c,'ES QUE...',0,-45,190,INK)
        text(c,'1.000 KG',540,1330,0.1,INK) if 0 else None
    label(c,'TUS EXCUSAS SON',540,205,1,96,INK,WHITE,-.02);label(c,'BUENÍSIMAS' if t<s[1] else 'EL PROBLEMA',540,355,1 if t<s[1] else pop(t,s[1],.2),120,YEL if t<s[1] else WHITE,INK if t<s[1] else RED,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('17A79A'),hx('B9F2DC'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('0E6A66'));shadow(c,540,G,220)
        lea(c,540,G,t,1.25,L=(-40,-100),R=(150,-320+25*sin(t*14)),bL=60,bR=50,eyes='open',mouth='grin',look=(.3,0));label(c,'LEANDRO',540,330,pop(t,.12),160,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('CDEFF7'),hx('F2FCFF'))
        for i in range(7):
            for j in range(9):rr(c,i*165-20,j*130+20,150,115,10,hx('B5E2EE'),0)
        rr(c,-20,1200,620,800,0,hx('E9D9BD'),13);c.save();c.new_path();c.rectangle(606,1100,600,900);c.clip();water(c,1270,t);c.restore();line(c,[(606,1200),(606,1950)],14)
        nad(c,330,1200,t,1.05,L=(-120,-30),R=(120,-30),eyes='half',mouth='wavy',look=(.9,.8),sweat=True)
        for e in(-1,1):poly(c,[(330+e*50-20,1165),(330+e*50+30,1165),(330+e*50+95,1212),(330+e*50-30,1212)],GRN,10)
        if u>.6:
            for a,b in(((150,560),(240,640)),((150,560),(250,740)),((150,560),(180,800)),((196,600),(200,650)),((200,650),(168,680))):line(c,[a,b],5,hx('8796A8'))
        n=1 if u<1.1 else 2;k=pop(u,.15 if n==1 else 1.1,.25)
        with at(c,790,760,k*.98,.04):rr(c,-190,-200,380,400,26,WHITE,14);rr(c,-190,-200,380,110,26,RED,14);text(c,'AÑO',0,-143,84);text(c,str(n),0,50,230,INK)
        label(c,'APRENDER A NADAR',540,270,pop(u,.1),92,INK,WHITE,-.03)
        [el(c,760+i*70,1150-abs(sin(t*3+i))*14,1,None,WHITE,0) for i in range(0)]
        patito(c,850,1255+8*sin(t*4),.6,t,-1)
    else:
        u=t-s[2];bg(c,hx('F7B733'),hx('FFEDB8'));rays(c,540,900,WHITE,t,al=.25);floor(c,hx('B8651E'));local(c,t)
        steam(c,325,1000,t);el(c,325,1150,95,30,WHITE,9);globo(c,325,1085,190,80,'ES QUE',46,0,YEL)
        lea(c,705,G+20,t,.92,L=(-130,-60),R=(140,-300+20*sin(t*12)),bL=60,bR=50,ex=('tir','chef'),eyes='happy',mouth='grin')
        label(c,'¡MESA PARA TODOS!',540,290,pop(u,.5),92,GRN,WHITE,-.03)
def mesa(c,col):
    rr(c,-30,1130,1140,60,0,WHITE,12)
    c.new_path();c.rectangle(-30,1175,1140,800);fs(c,col,12)
    for i in range(8):rr(c,i*150-20,1181,75,800,0,(1,1,1,.35),0)
def s3(c,t,s):
    i=0 if t<s[1] else 1 if t<s[2] else 2;u=t-s[i];C1=[('3A6FE0','BFD2FF','2A4AA8'),('E0527A','FFC9D6','A02850'),('2FB59A','C9F5E6','15705F')][i]
    bg(c,hx(C1[0]),hx(C1[1]));dots(c,tuple(min(1,v*1.08) for v in hx(C1[0])),12);d=ease(u,0,.25)
    lea(c,540,1330,t,1.05,legs='none',L=(-210,-60),R=(210,-60),bL=30,bR=-30,ex=('tir','chef'),eyes=['happy','half','angry'][i],mouth=['talk','wavy','talk'][i],look=(0,.7))
    mesa(c,hx(C1[2]));y=1270;x=540+(1-d)*700
    if i==0:
        plate(c,x,y+30,1.15);clock(c,x,y-110,150,t*2,t*9,WHITE,hx('E9A85B'));
        for e in(-1,1):line(c,[(x+e*425,y-70),(x+e*425,y+110)],26);line(c,[(x+e*425,y-70),(x+e*425,y+110)],12,GREY)
        [line(c,[(x-425+q*20,y-130),(x-425+q*20,y-70)],12) for q in(-1,0,1)];poly(c,[(x+405,y-190),(x+445,y-150),(x+445,y-60),(x+405,y-60)],GREY,9)
        el(c,x+190,y-15,50,34,GRN,9);el(c,x-200,y-10,40,28,RED,9)
    elif i==1:
        plate(c,x,y+30,1.15)
        for q in range(13):
            with at(c,x-240+q*40,y-20-(q%3)*22,1,-.5+(q*.37)%1):rr(c,-14,-100,28,120,6,YEL,8)
        with at(c,x,y-70,.95,-.25+.04*sin(t*3)):_head(c,0,0,t,**{**LK,'eyes':'closed','mouth':'o'})
        for q in range(9):
            with at(c,x-220+q*55,y+22,1,1.2-(q*.7)%2.4):rr(c,-13,-55,26,105,6,YEL,8)
        for q in range(3):p=(t*.6+q/3)%1;text(c,'z',x+130+p*150,y-190-p*260,60+p*70,WHITE,8)
    else:
        plate(c,x,y+30,1.15);j=10*sin(t*9)
        poly(c,[(x-180,y),(x-160+j,y-210),(x+160+j,y-210),(x+180,y)],hx('5CC8F2'),13);poly(c,[(x-150+j*.8,y-195),(x-90+j,y-195),(x-110,y-20),(x-155,y-20)],(1,1,1,.5),0)
        with at(c,x+30+j*.5,y-100,1,.1*sin(t*5)):poly(c,[(-45,0),(-95,-34),(-95,34)],ORG,8);el(c,0,0,60,38,ORG,9);el(c,28,-8,9,None,INK,0)
        el(c,x+j,y-242,34,None,RED,10);curve(c,(x+j,y-272),(x+20+j,y-310),(x+50+j,y-320),9,GRN)
    label(c,['1º NO TENGO TIEMPO','2º CANSADO CON PATATAS','POSTRE: EL AGUA MOJA'][i],540,265,pop(u,.1),78,INK,YEL,[-.03,.02,-.02][i])
def sofa(c,x,y,k,col):
    d=tuple(v*.8 for v in col)
    with at(c,x,y,k):rr(c,-400,-420,800,330,70,col,14);rr(c,-360,-190,720,140,40,d,13);[rr(c,e*400-70,-300,140,270,60,col,14) for e in(-1,1)];[rr(c,e*330-24,-34,48,40,8,BR,10) for e in(-1,1)]
def s4(c,t,s):
    bg(c,hx('6B5B95'),hx('D4C6EE'));floor(c,hx('43366B'));m=t>=s[1];u=t-s[1]
    if not m:
        rays(c,540,850,WHITE,t,al=.08);sofa(c,540,G+10,1.18,hx('E07A3F'))
        lea(c,540,G-20,t,1.12,legs='sit',L=(-150,-60),R=(120,-330),bL=40,bR=50,eyes='angry',mouth='talk',brow=-6,hy=6)
        x,y=540+1.12*120,G-20-1.12*480;line(c,[(x,y),(x+4,y-62)],34);line(c,[(x,y),(x+4,y-62)],18,SKIN)
        label(c,'MUY SERIO',540,290,pop(t,.2),130,INK,WHITE,-.03)
    else:
        sofa(c,370,G+10,.88,hx('E07A3F'))
        lea(c,370,G-10,t,.85,legs='sit',L=(-60,-60),R=(115,-60),eyes='half',mouth='line',look=(.9,-.2))
        rr(c,440,1160,110,120,10,WHITE,10);[rr(c,452+i*30,1165,16,110,0,RED,0) for i in range(3)];[el(c,455+i*22,1150-(i%2)*18,20,None,CREAM,7) for i in range(5)]
        X=835
        for e in(-1,1):line(c,[(X+e*50,1100),(X+e*50,1370)],30);line(c,[(X+e*50,1100),(X+e*50,1370)],14,BLO)
        f=12*abs(sin(t*10));rr(c,X-105,1350,95,42,20,RED,9);rr(c,X+20,1350-f,95,42,20,RED,9)
        clock(c,X,940,195,t*2.4,t*14,WHITE,BLO)
        for e in(-1,1):el(c,X+e*62,890,34,40,WHITE,9);el(c,X+e*62-14,892,12,None,INK,0);line(c,[(X+e*100,820),(X+e*28,846)],14)
        for e in(-1,1):limb(c,(X+e*185,990),(X+e*150,1130),e*-60,24,BLO);el(c,X+e*140,1130,24,None,WHITE,8)
        label(c,'3 HORAS SIN TIEMPO',540,290,pop(u,.15),94,RED,WHITE,-.03)
def s5(c,t,s):
    m=t>=s[1];u=t-s[1];bg(c,hx('1C2147'),hx('4C4A8C'));poly(c,[(470,-20),(610,-20),(930,1400),(150,1400)],(1,.95,.6,.22),0);floor(c,hx('3B3F7A'));el(c,540,1400,390,60,(1,.95,.6,.25),0)
    if not m:
        poly(c,[(400,860),(680,860),(760,1390),(320,1390)],hx('B8925A'),14);line(c,[(540,870),(540,1385)],10);[el(c,575,960+i*120,14,None,INK,0) for i in range(3)]
        el(c,540,760,120,135,hx('2A2440'),12);poly(c,[(400,900),(470,790),(540,880),(610,790),(680,900)],hx('B8925A'),12);el(c,540,690,220,42,BR,12);c.new_path();c.move_to(-0+415,685);c.curve_to(420,520,660,520,665,685);c.close_path();fs(c,BR,12)
        for e in(-1,1):el(c,540+e*42,765,17,20,YEL,0)
        bigote(c,540,835,1.1);text(c,'?',850,780+20*sin(t*4),240,YEL,12);text(c,'?',225,850-20*sin(t*4),190,WHITE,12)
        label(c,'¿QUIÉN ES?',540,290,pop(t,.1),130,INK,WHITE,-.03)
    else:
        o=ease(u,.15,.5)
        for e in(-1,1):poly(c,[(540+e*(20+190*o),780),(540+e*(140+200*o),820),(540+e*(220+240*o),1390),(540+e*(10+230*o),1390)],hx('B8925A'),14)
        q=max(0,u-2.55);fall=min(q*q*900,190)
        miedo(c,540,1385,1.6,t,(0,0+fall*.62,.25*math.sin(u*9)*0+min(q*1.4,.35)) if u<2.55 or 1 else None,look=(0,.2+min(q*2,.7)))
        hy=870+145*ease(u,.1,.3);el(c,540,hy+10,200,38,BR,12);c.new_path();c.move_to(425,hy+5);c.curve_to(430,hy-150,650,hy-150,655,hy+5);c.close_path();fs(c,BR,12)
        label(c,'EL MIEDO',540,290,pop(u,1.15),150,VIO,WHITE,-.03);label(c,'(con bigote postizo)',540,450,pop(u,2.4),74,YEL,INK,.02)
def s6(c,t,s):
    P=hx('FF7FB5');bg(c,hx('19B5C9'),hx('C4F6F5'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('0E6E80'),1420);u=t-s[1];kk=1.75
    j=0 if t<s[1] else 0
    if t<s[1]:
        lea(c,430,1890,t,kk,legs='none',hand=False,L=(-110,-20),R=(110,-20),eyes='happy',mouth='wavy' if (t*7)%2<1 else 'line',hy=8*sin(t*22))
        with at(c,850,900,pop(t,.05),.2+.05*sin(t*6)):rr(c,-105,-230,210,460,24,P,14);rr(c,-105,-60,210,190,0,WHITE,10);text(c,'ES QUE',0,5,70,INK,maxw=185);text(c,'sabor',0,75,48,RED);[rr(c,-80+i*58,-270,44,60,8,CREAM,8) for i in range(3)]
        label(c,'UN CHICLE',540,290,pop(t,.3),130,INK,WHITE,-.03)
    else:
        b=u<1.35;lea(c,540,1890,t,kk,legs='none',hand=False,L=(-110,-20),R=(110,-20),eyes='wide' if b else 'half',mouth='o' if b else 'line',look=(0,.9 if b else 0))
        yy=1890-kk*(468)+kk*92
        if b:R=30+190*ease(u,.05,1.3);el(c,540,yy+R*.55,R,R*.95,P,13);el(c,540-R*.4,yy+R*.15,R*.2,R*.13,WHITE,0)
        else:
            p=[(540+(270+(80 if i%2 else -30)+18*sin(i*5))*cos(i*pi/9),yy-50+(200+(70 if i%2 else -20))*sin(i*pi/9)) for i in range(18)];poly(c,p,P,14);[el(c,540+e*85,yy-190,60,70,WHITE,11) for e in(-1,1)];[el(c,540+e*85,yy-175,16,None,INK,0) for e in(-1,1)];el(c,430,yy+30,40,22,(1,1,1,.7),0)
            line(c,[(470,yy+20),(610,yy+20)],15)
        label(c,'ALIMENTO: 0',540,290,pop(u,.75),124,RED,WHITE,-.03)
def lata(c,x,y,s_,col,k=1,r=0):
    with at(c,x,y,k,r):rr(c,-95,-62,190,124,28,col,11);text(c,s_,0,0,46,WHITE if col!=YEL else INK,0,maxw=165)
def s7(c,t,s):
    m=t>=s[1];u=t-s[1];bg(c,hx('FF8F3F') if not m else hx('E03E52'),hx('FFE0A0') if not m else hx('FFB59A'));rays(c,700,900,WHITE,t,al=.18 if not m else .3,sp=.15 if not m else 1.2);floor(c,hx('A8481E') if not m else hx('7E1A30'))
    j=(8*sin(t*60),6*sin(t*47)) if m else (0,0)
    with at(c,j[0],j[1],1):
        rr(c,470,480,520,920,36,hx('2F6FD8'),16);rr(c,500,510,460,120,20,INK,8);text(c,'EXCUSAS',730,570,92,YEL)
        rr(c,510,660,320,440,16,hx('DDF1FF'),12)
        for i in range(6):lata(c,592+(i%2)*158,735+(i//2)*145,['tiempo','sueño','lunes','lluvia','luego','ay'][i],[RED,GRN,VIO,ORG,TEAL,NAVY][i],.75)
        for i in range(4):rr(c,865,680+i*90,80,64,14,YEL if not((m and int(t*14)%4==i) or (not m and i==1 and t>.6)) else GRN,9)
        rr(c,520,1160,420,130,20,INK,10)
    W_=['es que...','luego','el lunes','no puedo','ya veré','hoy no']
    if not m:
        lea(c,250,G,t,1.0,L=(-110,-50),R=(170,-250) if t<.6 else (145,-215),bR=40,eyes='open',mouth='smile',look=(.9,-.2))
        if t>.8:q=ease(t,.8,.4);lata(c,700,1090+130*q,'es que...',RED,1.15,.1*sin(t*3))
        label(c,'FÁCIL, FÁCIL',540,280,pop(t,.3),118,INK,WHITE,-.03)
    else:
        lea(c,250,G,t,.95,L=(-150,-330),R=(140,-330),bL=-50,bR=50,eyes='wide',mouth='o',sweat=True,look=(.6,0))
        for i in range(16):
            a=u-i*.11
            if a>0:
                x=700-(220+(i*137)%420)*a;y=1200-(900+(i*71)%300)*a+1500*a*a;gy=1385-(i%3)*85
                if y>gy and a>.3:y=gy;x=max(90,min(1000,700-(220+(i*137)%420)*.75+(i%5-2)*60))
                lata(c,x,y,W_[i%6],[RED,GRN,VIO,ORG,TEAL,NAVY][i%6],1.1,.3*sin(i*3)+(a*5 if y<gy else 0))
        label(c,'MODO AUTOMÁTICO',540,280,pop(u,.1)*(1+.02*sin(t*30)),90,YEL,INK,.02)
def mari(c,x,y,k,t,r=0,fl=1):
    q=abs(cos(t*13))*.55+.45 if fl else .95
    with at(c,x,y,k,r):
        for e in(-1,1):
            with at(c,0,0,e*q,0,1):el(c,125,-60,125,95,YEL,12);el(c,95,70,85,66,ORG,12)
        rr(c,-20,-110,40,220,20,INK,0);[curve(c,(0,-100),(e*20,-150),(e*50,-170),9) for e in(-1,1)]
        [el(c,e*15,-72,14,None,WHITE,5) for e in(-1,1)]
        rr(c,-150,-35,300,84,20,WHITE,10);text(c,'ES QUE...',0,7,58,INK,maxw=270)
def s8(c,t,s):
    bg(c,hx('58C468'),hx('DDF7B8'))
    for i in range(6):cloud(c,i*220,1000+(i%2)*90,1.0,hx('2F8F4A'))
    floor(c,hx('1F6E3A'),1200);u=t-s[1]
    for i in range(9):x=i*140;[line(c,[(x,1460),(x+q*22,1385)],14,hx('48B060')) for q in(-1,0,1)]
    if t<s[1]:
        sw=.12*sin(t*3);X=330+30*t;lea(c,X,G,t,1.05,legs='walk',spd=5,L=(80,-150),R=(150,-190),ex=('tir','safari'),eyes='open' ,mouth='smile',look=(.9,-.5))
        with at(c,X+158,G-357,1,.55+sw):line(c,[(0,120),(0,-330)],28);line(c,[(0,120),(0,-330)],14,WOOD);c.new_path();c.move_to(-110,-420);c.curve_to(-100,-200,100,-200,110,-420);c.close_path();fs(c,(1,1,1,.6),10);el(c,0,-430,115,42,(1,1,1,.4),14)
        label(c,'1. CÁZALA',540,280,pop(t,1.1),140,GRN,WHITE,-.03);mari(c,840-60*sin(t*2),620+50*sin(t*5),.62,t,.15)
    elif u<1.95:
        x=lerp(1000,600,ease(u,0,1.4));y=760+60*sin(t*4);lea(c,290,G,t,1.0,L=(-110,-60),R=(175,-250),bR=30,ex=('tir','safari'),eyes='wide' if u<1.3 else 'angry',mouth='line',look=(.9,-.7));mari(c,x,y,1.15,t,.1*sin(t*5),u<1.45)
        if u>1.35:
            with at(c,x,y-70+0,pop(u,1.35,.2)*1.0):poly(c,[(-60+60*cos(pi/8+i*pi/4)*3.3+60,60*sin(pi/8+i*pi/4)*3.3+20) for i in range(8)],(.91,.25,.24,.94),18);text(c,'PARA',0,20,130,WHITE,0)
        label(c,'CUANDO DIGAS "ES QUE"',540,280,pop(u,.05),82,INK,YEL,-.02)
    else:
        v=u-1.95;rays(c,640,950,WHITE,t,al=.25);lea(c,250,G,t,.95,L=(-110,-60),R=(150,-300),bR=50,ex=('tir','safari'),eyes='happy',mouth='grin')
        k=pop(v,0,.3)
        with at(c,680,1010,k*1.0):rr(c,-240,-280,480,640,70,(.85,.96,1,.55),15);rr(c,-215,-350,430,90,20,RED,14);mari(c,10*sin(t*20),10,1.0,t);rr(c,-160,220,320,90,10,CREAM,10);text(c,'Nº 1',0,265,72,INK)
        label(c,'¡AHÍ HAY UNA!',540,280,pop(v,.1),116,YEL,INK,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('4B7BE5'),hx('C6D8FF'));floor(c,hx('27468F'));el(c,740,850,265,420,BLO,16);el(c,740,850,220,375,hx('DDF3FF'),10)
        c.save();c.new_path();c.save();c.translate(740,850);c.scale(214,369);c.arc(0,0,1,0,2*pi);c.restore();c.clip();lea(c,740,1370,t,1.0,eyes='angry',mouth='line',look=(-.8,0),L=(-150,-250),bL=-20);c.restore()
        line(c,[(740,1270),(740,1390)],30);line(c,[(620,1392),(860,1392)],30)
        lea(c,270,G,t,1.0,eyes='wide',mouth='wavy',look=(.9,0),sweat=True);label(c,'2. DI LA VERDAD',540,280,pop(t,.1),112,GRN,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];n=u>1.95;f=abs(cos(cl((u-1.75)/.4)*pi)) if 1.75<u<2.15 else 1;bg(c,hx('F2B632') if not n else hx('3DB878'),hx('FFEDB0') if not n else hx('D2F7DC'));rays(c,540,850,WHITE,t,al=.22);floor(c,hx('A8701A') if not n else hx('1E6E46'))
        lea(c,540,G+40,t,1.0,L=(-330,-330),R=(330,-330),bL=-60,bR=60,eyes='half' if not n else 'open',mouth='talk',look=(0,-.6))
        with at(c,540,660,1,.015*sin(t*4),max(.05,f)):
            rr(c,-420,-230,840,370,36,WHITE,16)
            if not n:text(c,'NO TENGO',0,-120,140,INK);text(c,'TIEMPO',0,35,150,RED)
            else:text(c,'NO LO PUSE',0,-120,136,INK);text(c,'PRIMERO',0,35,150,GRN)
        [el(c,540+e*330,810,28,None,SKIN,9) for e in(-1,1)]
        if u>1.45 and not n:X_(c,540,620,150,pop(u,1.4,.2),60)
        label(c,'CAMBIA LA FRASE',540,250,pop(u,.05),94,INK,YEL,-.02)
    else:
        u=t-s[2];bg(c,hx('F58A5B'),hx('FFE3B8'));el(c,830,520,100,None,YEL);floor(c,hx('D9A35A'));GC=hx('43A862')
        lea(c,400,G,t,1.1,L=(80,-240),R=(200,-120),eyes='wide',mouth='wavy',look=(.6,0),sweat=True,hr=.1,lean=.08,front='')
        rr(c,560,760,230,650,110,GC,15);limb(c,(790,1130),(930,960),50,70,GC);[line(c,[(610+i*55,830),(610+i*55,1370)],8,hx('2E8248')) for i in range(3)]
        for i in range(18):x=575+(i*67)%200;y=820+(i*93)%540;line(c,[(x-14,y-12),(x+14,y+12)],7,CREAM);line(c,[(x-14,y+12),(x+14,y-12)],7,CREAM)
        for y in(960,1110):curve(c,(470,y),(600,y+30),(720,y),36,CR,9);el(c,725,y,28,None,SKIN,9)
        rr(c,570,880,250,0.1,1,None,1) if 0 else None;el(c,675,750,40,None,hx('F0509A'),10)
        label(c,'LA VERDAD PICA',540,290,pop(u,.02,.2),110,INK,WHITE,-.03)
def raq(c,x,y,r,k=1):
    with at(c,x,y,k,r):
        line(c,[(0,30),(0,-90)],34);line(c,[(0,30),(0,-90)],18,RED);el(c,0,-190,100,120,(1,1,1,.5),20)
        for i in(-50,0,50):line(c,[(i,-285),(i,-95)],4);line(c,[(-85,-190+i),(85,-190+i)],4)
def s10(c,t,s):
    if t<s[2]:
        m=t>=s[1];u=t-s[1];bg(c,hx('2F9ED8'),hx('C8EEFF'));floor(c,hx('D9683F'),1180);line(c,[(-20,1440),(1100,1440)],14,WHITE);line(c,[(250,1185),(120,1480)],12,WHITE)
        hit=m and u>.85;a=.5+.08*sin(t*8) if not hit else lerp(-.9,1.1,ease(u,.85,.2))
        lea(c,300,G,t,1.05,L=(-120,-120),R=(165,-210),bR=30,eyes='angry' if m else 'open',mouth='smile',look=(.9,-.2),lean=.05 if not m else -.03)
        raq(c,300+173+9,G-378,a,1.15)
        if not m:
            label(c,'3. TEN LISTA',540,250,pop(t,.1),110,GRN,WHITE,-.03);label(c,'LA RESPUESTA',540,400,pop(t,.7),100,WHITE,INK,.02)
            rr(c,760,1000,240,400,20,GREY,14);el(c,880,1000,120,36,INK,12);rr(c,690,1080,120,90,40,INK,10);text(c,'EXCUSAS',880,1240,56,INK,maxw=210);[el(c,820+i*60,985-(i%2)*24,38,None,hx('D7F03C'),9) for i in range(3)]
        else:
            if not hit:q=cl(u/.85);x,y=lerp(1150,640,q),lerp(560,780,q)-120*sin(q*pi)
            else:q=cl((u-.85)/.75);x,y=lerp(640,700,ease(u,.85,.35)),lerp(780,640,ease(u,.85,.35))
            if hit:rays(c,700,640,WHITE,t,12,.5,.35)
            with at(c,x,y,1.0 if not hit else 1.0+.35*pop(u,.9,.3),.1*sin(t*6)):
                el(c,0,0,165,None,hx('D7F03C') if not hit else GRN,14)
                if not hit:text(c,'¡CANSADO!',0,0,66,INK,maxw=280)
                else:text(c,'10',0,-40,150,WHITE,8);text(c,'MINUTOS',0,70,66,WHITE,6)
            label(c,'¡DEVUELTA!' if hit else '¿CANSADO?',540,265,pop(u,.88 if hit else .02,.2),120,YEL if hit else INK,INK if hit else WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('4F5F85'),hx('A9BBD6'));[cloud(c,150+i*270,440+(i%2)*40,1.0,hx('3C4766')) for i in range(4)]
        for i in range(60):q=(t*1.9+i*.377)%1;x=(i*197)%1200-40;y=480+q*720;line(c,[(x,y),(x-25,y+70)],8,hx('CFE8FF'))
        nad(c,400,1530,t,1.15,legs='none',L=(-230,-170),R=(230,-170),bL=20,bR=-20,eyes='half' if u<1.2 else 'closed',mouth='line',look=(0,-.9))
        water(c,1190,t);patito(c,850,1190+10*sin(t*4),.72,t,-1);[(c.new_path(),c.save(),c.translate((i*211)%1080,1260+(i*83)%200),c.scale(1,.35),c.arc(0,0,20+((t*1.5+i*.3)%1)*50,0,2*pi),c.restore(),fs(c,None,7,(1,1,1,.7))) for i in range(8)]
        label(c,'¿MIEDO A MOJARTE?',540,270,pop(u,.5),92,YEL,INK,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('8E5BD0'),hx('E2CCFF'));floor(c,hx('4E2C85'));rr(c,520,520,430,880,14,hx('D94F43'),16);rr(c,560,560,350,130,12,GRN,10);text(c,'SALIDA',735,627,92,WHITE);el(c,590,1020,26,None,YEL,9)
        for i,(y,r) in enumerate(((800,-.16),(1000,.13),(1200,-.1))):
            k=pop(t,.15+i*.35,.2)
            if k>0:
                with at(c,735,y,k,r):rr(c,-290,-44,580,88,10,hx('E0AE6B'),13);[el(c,e*245,0,12,None,INK,0) for e in(-1,1)]
        a=-.9+1.1*abs(sin(t*9));lea(c,280,G,t,1.05,L=(-110,-40),R=(165,-230),bR=40,eyes='angry',mouth='smile',look=(.8,0))
        with at(c,453,G-399,1,a):line(c,[(0,60),(0,-140)],30);line(c,[(0,60),(0,-140)],15,WOOD);rr(c,-75,-200,150,80,14,GREY,12)
        label(c,'4. SIN SALIDA',540,280,pop(t,.1),118,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F9C846'),hx('FFF0C2'));rays(c,540,850,WHITE,t,al=.3);floor(c,hx('C27A1E'));clock(c,300,560,130,-pi*5/6*1.0,0,WHITE,RED)
        guy(c,740,G,t,1.1,L=(-150,-290),R=(110,-40),bL=-40,shirt=hx('F0509A'),pants=NAVY,tie=False,skin=hx('9A6040'),hair=INK,style='curly',must=True,eyes='open',mouth='talk',look=(-.8,0))
        x=lerp(-150,330,ease(u,.35,.8));lea(c,x,G+30,t,.98,legs='walk' if u<1.2 else 'stand',spd=16,L=(-110,-60),R=(150,-240 if u>1.2 else -90),eyes='happy',mouth='grin')
        rr(c,x-190,G-190,110,140,24,TEAL,11);line(c,[(x-160,G-190),(x-60,G-330)],14)
        label(c,'MARTES A LAS 7',540,280,pop(u,.55),112,INK,YEL,-.03)
def s12(c,t,s):
    bg(c,hx('9FDDEB'),hx('E6FAFF'))
    for i in range(7):
        for j in range(9):rr(c,i*165-20,j*130+20,150,115,10,hx('B9E8F2'),0)
    if t<s[1]:
        floor(c,hx('D9C6A0'));rr(c,250,560,580,850,14,WHITE,16);rr(c,290,600,500,800,10,DEEP,10);rr(c,200,420,680,150,24,INK,12);text(c,'PISCINA',540,497,118,hx('7FE8FF'))
        k=.8+.3*ease(t,0,1.2);nad(c,540,G+10,t,k,legs='walk',spd=7,L=(-120,-20),R=(120,-20),bL=60,bR=-60,eyes='angry',mouth='line');label(c,'MARTES',540,270,pop(t,.55),140,YEL,INK,-.04)
    else:
        u=t-s[1];floor(c,hx('D9C6A0'));j=7*sin(t*55);nad(c,400+j,G,t,1.12,L=(60,-170),R=(-60,-150),bL=60,bR=60,eyes='half' if u<1.8 else 'wide',mouth='wavy',look=(.4,.2),front='LR')
        if u>1.7:patito(c,400+j,G-185+8-260*(1-ease(u,1.7,.25)),1.0,t,1,True)
        for i in range(3):
            k=pop(u,[.1,.75,1.75][i])
            if k>0:
                with at(c,850,[640,820,1000][i],k,.03*(-1)**i):rr(c,-185,-70,370,140,24,WHITE,12);text(c,['SUEÑO','FRÍO','PATO'][i],-155,0,78,[VIO,DEEP,ORG][i],al=0,maxw=215);tick(c,120,4,28,1,28)
        if u>.75:
            for i in range(5):line(c,[(150,900+i*80),(110+(20 if i%2 else 0),930+i*80),(150,960+i*80)],10,DEEP)
        label(c,'Y FUE IGUAL',540,290,pop(u,.05),124,GRN,WHITE,-.03)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('FFD35C'),hx('FFF4CC'));rays(c,540,900,WHITE,t,al=.35);el(c,870,520,90,None,ORG);water(c,1080,t,AQ,18)
        for y in(1130,1430):
            for i in range(12):el(c,(i*110-t*420)%1320-100,y+8*sin(t*5+i),30,20,RED if i%2 else WHITE,8)
        x=470+90*t;y=1230+14*sin(t*6);a=t*7
        el(c,x-230,y+45,230,62,WHITE,12);[rr(c,x-400+i*70,y-8,30,104,6,NAVY,0) for i in range(5)]
        for i in range(9):q=(t*2.6+i/9)%1;el(c,x-460-q*130,y-30-150*sin(q*pi)+i*6,16+(i%3)*7,None,WHITE,7)
        q=(t*1.25)%1;X=x-20-300*cos(q*pi);Y=y+20-300*sin(q*pi);limb(c,(x-90,y+30),(X,Y),-50 if q<.5 else 50,42,SKIN);el(c,X,Y,32,None,SKIN)
        with at(c,x+40,y-40,1.15,.05*sin(t*8)):head2(c,0,0,t,ex=('gorro','gafas'),eyes='happy',mouth='grin',**{**LK,'style':'none'})
        c.new_path();c.rectangle(x-200,y+90,520,60);fs(c,AQ+(.75,),0)
        label(c,'¡NADA SOLO!',540,280,pop(t,.1),130,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('55607A'),hx('AEB8C8'));floor(c,hx('3A4258'));local(c,t,True)
        for q in((190,820,470,1230),(190,1230,470,820)):line(c,[q[:2],q[2:]],54);line(c,[q[:2],q[2:]],34,hx('C99A5E'))
        x=1200-420*u;el(c,x,1330-abs(sin(t*6))*50,72,None,None,9,BR);[el(c,x,1330-abs(sin(t*6))*50,72*abs(cos(t*4+i)),68,None,7,hx('C99A5E')) for i in(0,1,2)]
        k=pop(u,.75,.25);miedo(c,520,1385,.95,t,(0,0,0),look=(.3,.6))
        with at(c,520,1115,.8,.12):
            for a in((-60,-50,50),(0,-75,60),(60,-50,50)):el(c,*a,None,INK,16)
            for a in((-60,-50,50),(0,-75,60),(60,-50,50)):el(c,*a,None,WHITE,0)
            rr(c,-85,-40,170,70,12,WHITE,9)
        if k>0:
            with at(c,730,960,k,-.1+.06*sin(t*4)):line(c,[(-120,-60),(0,-150),(120,-60)],9);rr(c,-190,-65,380,140,18,RED,13);text(c,'CERRADO',0,5,88,WHITE)
        label(c,'0 CLIENTES',540,280,pop(u,2.2),120,INK,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('F08A5D'),hx('FFD9B0'));floor(c,hx('9E4A30'));go=t>1.75;rr(c,690,560,330,840,12,hx('BFEFFF') if go else BR,16)
        if go:el(c,900,700,55,None,YEL,9);poly(c,[(698,1392),(698,1180),(860,1100),(1012,1190),(1012,1392)],GRN,8)
        else:el(c,730,1000,24,None,YEL,9)
        sofa(c,300,G+10,.72,hx('4E86C9'));miedo(c,300,1290,1.05,t,(0,0,0),look=(.9 if go else 0,0));rr(c,140,1215,330,130,40,hx('F7C9D8'),13);[el(c,190+i*75,1255+(i%2)*45,16,None,RED,0) for i in range(4)]
        if go:
            v=t-1.75;x=lerp(650,850,cl(v/1.8));lea(c,x,G+10,t,lerp(1.0,.86,cl(v/1.8)),legs='walk',spd=9,L=(-140,-330+20*sin(t*14)),bL=-40,R=(120,-60),eyes='happy',mouth='grin',look=(-.8,0));globo(c,390,850,400,140,'¿Y el flan?' if 0 else '¿Tardarás?',72,0,WHITE,pop(v,.9))
        else:globo(c,430,860,420,150,'Es que...',90,.02*sin(t*8),WHITE,pop(t,.2))
        label(c,'ELLA SE QUEDA' if not go else 'TÚ SALES',540,280,pop(t,.15 if not go else 1.8,.25),120,INK if not go else GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('1F2A5C'),hx('6C6FD0'));rays(c,540,930,WHITE,t,al=.1);k=pop(u,.05)
        with at(c,540,930,k,.01*sin(t*2)):
            rr(c,-430,-370,860,790,30,WOOD,16);rr(c,-390,-330,780,710,14,hx('24473B'),10);text(c,'MENÚ DE EXCUSAS',0,-258,82,YEL)
            for i,q in enumerate(('No tengo tiempo','Estoy cansado','El lunes empiezo','El agua moja')):
                kk=ease(u,.35+i*.25,.25);y=-130+i*130
                if kk>0:rr(c,-340,y-34,68,68,10,None,8,WHITE);text(c,q,-235,y,68,WHITE+(kk,),al=0,maxw=580)
            if u>1.7:tick(c,-300,-130+130*(int((u-1.7)*2.2)%4),30,1,24)
        label(c,'¿Y TÚ?',540,300,pop(u,.05)*(1+.02*sin(t*6)),180,YEL,INK,-.04);label(c,'¿CUÁL ES LA TUYA?',540,1425,pop(u,.8),92,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
