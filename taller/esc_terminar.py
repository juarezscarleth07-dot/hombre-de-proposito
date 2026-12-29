from kit import *
from esc import floor,G
KEY=set('empezar terminar terminarlo gonzalo campeón guitarra araña bicicleta perchero pintar años moderno pereza chispa pozos agua gota pesa mochila sola congelador pausa segundo canción entera palada quince acábalo feo torcido libros pared mancha terminó distinto pequeño confiar semana primero tercero cuarto vida'.split())
SH=hx('16A5B8');HR=hx('241712');SK=hx('DE9C6E');WOOD=hx('B5713F');DW=hx('8A4B2A')
LK=dict(skin=SK,hair=HR,style='curly',beard=True)
def gon(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('5B4A7A'),tie=False),**LK,**h})
def esposa(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=hx('F25C7A'),pants=hx('3A3F6F'),tie=False,skin=hx('F2C6A0'),hair=hx('C2572B'),style='melena'),**h})
def guitar(c,x,y,k=1,r=0,web=False,vib=0):
    with at(c,x,y,k,r):
        rr(c,-26,-430,52,330,8,DW);rr(c,-42,-520,84,100,16,hx('5A2E18'))
        for i in range(3):
            for e in(-1,1):el(c,e*54,-500+i*30,13,10,YEL,6)
        c.new_path();c.move_to(0,-130);c.curve_to(110,-140,130,-60,85,-10);c.curve_to(190,30,170,210,0,210);c.curve_to(-170,210,-190,30,-85,-10);c.curve_to(-130,-60,-110,-140,0,-130);c.close_path();fs(c,hx('F0963C'),13)
        el(c,0,10,46,None,hx('3A1E12'),9);rr(c,-60,120,120,26,8,DW,8)
        for i in range(4):x=-15+i*10;d=vib*sin(i*2+vib*3);curve(c,(x,-420),(x+d*2,-140),(x,130),4,CREAM)
def spider(c,x,y,k,t):
    with at(c,x,y,k):
        for e in(-1,1):
            for i in range(4):
                a=-.7+i*.5+.18*sin(t*13+i*2+e);kx,ky=e*105*cos(a),105*sin(a)-50;line(c,[(e*30,0),(kx,ky),(kx+e*42,ky+85)],12)
        el(c,0,0,66,58,hx('6B4FA0'),11)
        for e in(-1,1):el(c,e*24,-12,21,24,WHITE,6);el(c,e*24,-8,8,None,INK,0)
        c.new_path();c.arc(0,14,22,.1*pi,.9*pi);fs(c,None,7);rr(c,-46,-74,92,20,8,RED,7);rr(c,-28,-112,56,46,8,RED,7)
def bike(c,x,y,k,t,sp=0):
    with at(c,x,y,k):
        rr(c,-250,-26,500,30,14,hx('3A3F4F'));line(c,[(-150,-30),(-60,-330)],44);line(c,[(-150,-30),(-60,-330)],24,RED);line(c,[(150,-30),(120,-460)],44);line(c,[(150,-30),(120,-460)],24,RED);line(c,[(-90,-220),(140,-250)],44);line(c,[(-90,-220),(140,-250)],24,RED)
        el(c,120,-130,112,None,hx('C9D2DE'),12);el(c,120,-130,62,None,hx('8E99A8'),8)
        for i in range(3):a=t*sp+i*2.09;line(c,[(120,-130),(120+100*cos(a),-130+100*sin(a))],8)
        rr(c,-135,-365,160,44,20,INK);line(c,[(120,-460),(60,-500),(20,-480)],30);el(c,-20,-110,40,None,GREY,9)
def roller(c,x,y,k=1,r=0,col=YEL):
    with at(c,x,y,k,r):line(c,[(0,150),(0,40),(95,40),(95,-40),(70,-40)],24);line(c,[(0,150),(0,40),(95,40),(95,-40),(70,-40)],10,GREY);rr(c,-20,60,40,130,14,RED,9);rr(c,-85,-82,160,84,22,col,11)
def web(c,x,y,r,sx=1,sy=1):
    with at(c,x,y,1):
        for i in range(4):a=i*pi/6;line(c,[(0,0),(sx*r*cos(a),sy*r*sin(a))],5,(1,1,1,.9))
        for q in(.35,.62,.9):line(c,[(sx*r*q*cos(i*pi/6),sy*r*q*sin(i*pi/6)) for i in range(4)],5,(1,1,1,.9))
def shovel(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):
        line(c,[(0,-250),(0,40)],32);line(c,[(0,-250),(0,40)],16,hx('C9935A'));rr(c,-50,-280,100,34,14,RED,9)
        c.new_path();c.move_to(-60,30);c.line_to(60,30);c.curve_to(62,120,30,160,0,185);c.curve_to(-30,160,-62,120,-60,30);c.close_path();fs(c,hx('AEB8C6'),11)
def shirt(c,x,y,k,col,r=0):
    with at(c,x,y,k,r):poly(c,[(-50,-90),(50,-90),(130,-20),(90,35),(62,12),(62,150),(-62,150),(-62,12),(-90,35),(-130,-20)],col,11);el(c,0,-88,30,16,INK,0)
def book(c,x,y,w,h,col,r=0):
    with at(c,x,y,1,r):rr(c,0,-h,w,h,8,col,9);line(c,[(10,-h+34),(w-10,-h+34)],7,YEL)
def confetti(c,t,n=34,y0=0):
    for i in range(n):
        y=y0+(i*271+t*(420+(i%5)*70))%1450
        with at(c,(i*197)%1080+20*sin(t*4+i),y,1,t*5+i):rr(c,-14,-9,28,18,3,[RED,YEL,GRN,ORG,hx('8C5BD6')][i%5],5)
def s1(c,t,s):
    m=t>=s[1]
    if not m:
        bg(c,hx('8C4BE0'),hx('F29BE0'));rays(c,540,1000,YEL,t,16,.6,.35);floor(c,hx('56249A'));b=1 if t>.35 else 0
        rr(c,330,1240,420,170,24,hx('3A3F4F'),13);el(c,540,1225+34*b,150,50,RED,12);el(c,540,1205+44*b,150,48,hx('FF6A5E'),12)
        gon(c,540,1200+44*b-60*abs(sin(t*7)),t,.85,L=(-150,-330),R=(150,-330),bL=-30,bR=30,eyes='happy',mouth='grin');confetti(c,t)
    else:
        u=t-s[1];bg(c,hx('27B27A'),hx('C6F5D8'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('C7513A'))
        for i in(0,1):line(c,[(200+i*680,1400),(200+i*680,560)],40);line(c,[(200+i*680,1400),(200+i*680,560)],22,WHITE)
        rr(c,150,520,780,170,16,WHITE,13)
        for i in range(13):
            for j in range(2):c.new_path();c.rectangle(158+i*59,(528,634)[j],59,48);c.set_source_rgba(*(INK if (i+j)%2 else WHITE));c.fill()
        text(c,'META',540,606,84,RED,8);x=lerp(330,560,ease(u,0,.8))
        gon(c,x,G,t,1.0,legs='walk',spd=15,lean=.1,L=(-150,-290),R=(150,-300),bL=-30,bR=30,eyes='closed',mouth='grin',sweat=True)
        d=min(1,max(0,u-.35)*2);y=1130+60*d
        for e in(-1,1):curve(c,(x,1080),(x+e*180,y-60*sin(t*13)),(540+e*330,1060+190*d),26,YEL,8)
        confetti(c,t,20)
    label(c,'EMPEZAR ES FÁCIL',540,205,1,96,INK,WHITE,-.02);label(c,'TERMINAR, NO TANTO',540,360,1,90,YEL,INK,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('FF9C4A'),hx('FFE3A6'));dots(c,hx('FFAE63'),16);floor(c,hx('B8561E'));shadow(c,540,G,220);gon(c,540,G,t,1.25,L=(-120,-60),R=(165,-300+25*sin(t*14)),bR=50,eyes='open',mouth='grin',look=(.2,0));label(c,'GONZALO',540,330,pop(t,.12),150,YEL,INK,-.04)
    else:
        u=t-s[1];bg(c,hx('3657C9'),hx('A9BEFF'));rays(c,540,800,YEL,t,16,.3,.25);floor(c,hx('1E2F7A'));rr(c,290,1160,500,240,14,WHITE,13);text(c,'1',540,1285,190,RED,8)
        gon(c,540,1165,t,1.0,L=(-140,-60),R=(225,-290),bR=40,eyes='happy',mouth='grin')
        with at(c,540+225,1165-440-40,1,.05*sin(t*8)):
            for e in(-1,1):el(c,e*78,-65,38,46,None,18)
            c.new_path();c.move_to(-85,-130);c.line_to(-40,-108);c.line_to(-5,-140);c.line_to(35,-104);c.line_to(85,-135);c.curve_to(80,-10,40,10,14,16);c.line_to(-14,16);c.curve_to(-40,10,-80,-10,-85,-130);c.close_path();fs(c,YEL,12);rr(c,-14,14,28,40,4,YEL,9);rr(c,-55,48,110,30,8,DW,9)
        guitar(c,150,1200,.75,-.15);roller(c,930,1230,1.0,.2)
        for i in range(3):rr(c,870+i*20-20*(i==1),1385-(i+1)*0,1,1,0,None,0)
        with at(c,540,330,pop(u,.1),-.02):
            poly(c,[(-430,-85),(350,-85),(430,-40),(385,5),(430,60),(370,90),(-430,90)],CREAM,13);text(c,'CAMPEÓN DE EMPEZ',-400,0,96,INK,al=0,maxw=770)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('E8413C'),hx('FFB08A'));rays(c,540,850,YEL,t,14,.5,.35);floor(c,hx('8E1F2A'))
        gon(c,520,G,t,1.15,L=(-150,-120),R=(60,-60+30*sin(t*24)),bR=60,eyes='closed',mouth='grin',front='',hr=.12*sin(t*12));guitar(c,560,1160,.95,-1.05,vib=6*sin(t*30))
        limb(c,(615,1020),(590,1160+26*sin(t*24)),40,38,SH);el(c,590,1165+26*sin(t*24),29,None,SK);el(c,250,985,29,None,SK)
        for i in range(3):q=(t*.9+i/3)%1;note(c,820+60*sin(q*7+i),900-q*420,1.8*min(1,(1-q)*4,q*6))
        label(c,'DÍA 1',540,290,pop(t,.05),130,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('4A3E6B'),hx('8A78B0'));floor(c,hx('2C2346'));el(c,540,900,430,None,(1,.95,.7,.13),0)
        web(c,0,0,420);web(c,1080,480,300,-1);guitar(c,540,1080,1.45,.06,vib=5*sin(t*28))
        with at(c,540,1080,1.45,.06):web(c,-85,-10,120,-1,-1);web(c,30,-330,110)
        spider(c,560,1060+8*sin(t*12),1.25,t)
        for i in range(4):q=(t*.8+i/4)%1;note(c,(800 if i%2 else 250)+50*sin(q*7+i),1000-q*420,1.8*min(1,(1-q)*4,q*6),YEL)
        bubble(c,790,1290,360,120,(-120,-120),'¡Gracias!',pop(u,1.75),72);label(c,'DÍA 400',540,290,pop(u,.1),130,INK,WHITE,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('2FB4E8'),hx('C8F2FF'))
        for i in range(7):x=1200-(i*190+t*1400)%1330;line(c,[(x,520+(i*137)%700),(x+170,520+(i*137)%700)],12,(1,1,1,.7))
        floor(c,hx('1D6E94'));bike(c,540,G,1.25,t,16);a=t*16
        gon(c,470,1290,t,1.0,legs='none',lean=.16,L=(170,-150),R=(200,-150),eyes='wide',mouth='grin',sweat=True,look=(.5,0))
        for q in(0,pi):fx,fy=520+60*cos(a+q),1255+60*sin(a+q);limb(c,(470,1145),(fx,fy),-60,42,hx('5B4A7A'));rr(c,fx-30,fy-16,90,40,18,hx('3A2A2A'),9)
        label(c,'¡QUÉ RITMO!',540,290,pop(t,.2),120,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('F5B8C8'),hx('FFE6EC'));[rr(c,i*180-30,-10,80,1500,0,(1,1,1,.3),0) for i in range(7)];floor(c,hx('A8566E'));bike(c,540,G,1.5,0)
        for i,(x,y,k,col,r) in enumerate(((455,930,1.05,WHITE,-.12),(700,870,1.1,hx('8C5BD6'),.1),(560,1000,1.0,GRN,.05),(770,1070,.8,ORG,.2),(350,1080,.8,hx('3C8FD9'),-.2))):
            q=ease(u,i*.12,.3)
            if q>0:shirt(c,x,y-700*(1-q),k,col,r)
        for i in range(3):rr(c,290+i*46,1200,34,84,12,[RED,YEL,GRN][i],8);rr(c,290+i*46,1262,58,30,14,[RED,YEL,GRN][i],8)
        k=pop(u,.95)
        if k>0:
            line(c,[(860,800),(900,640)],8)
            with at(c,820,590,k,.08):poly(c,[(-190,-80),(150,-80),(210,0),(150,80),(-190,80)],YEL,12);el(c,155,0,14,None,WHITE,7);text(c,'300 €',-25,0,110,INK)
        label(c,'PERCHERO DE LUJO',540,290,pop(u,.1),100,INK,WHITE,-.03)
def s5(c,t,s):
    bg(c,hx('F3E9D8'));m=t>=s[1];old=hx('D9C9AE');YL=hx('FFC928')
    c.new_path();c.rectangle(-20,-20,1130,1400);fs(c,hx('E8DCC4'),0)
    w=lerp(60,430,cl(t/1.3)) if not m else 430
    p=[(-20,480)]
    for i in range(6):p+=[(w-(i%2)*70,480+i*150),(w-(i%2)*70,600+i*150)]
    p+=[(-20,1380)];poly(c,p,YL,0);floor(c,hx('9A6A42'))
    if not m:
        yy=850+200*sin(t*7);gon(c,680,G,t,1.1,L=(-244,(yy-1225)/1.1),R=(130,-60),bL=30,eyes='open',mouth='whistle',look=(-.7,0));roller(c,400,yy-90,1.15,-.0,YL);el(c,411,yy+45,28,None,SK)
        rr(c,800,1290,150,120,14,GREY,11);el(c,875,1290,75,22,YL,9);label(c,'SOLO UN FINDE',540,290,pop(t,.1),110,GRN,WHITE,-.03)
    else:
        u=t-s[1];roller(c,330,1230,1.1,.5,hx('C99A22'));web(c,0,480,240);web(c,330,1200,120)
        if u<1.75:
            for i in range(3):
                k=pop(u,.1+i*.4,.25)
                if k>0:
                    with at(c,560+(i-1)*250+60,850,k,(i-1)*.06):rr(c,-105,-130,210,260,14,WHITE,11);rr(c,-105,-130,210,80,14,RED,11);text(c,'AÑO',0,-92,58);text(c,str(i+1),0,35,150,INK)
            gon(c,640,G+20,t,.55,eyes='half',mouth='line');label(c,'3 AÑOS DESPUÉS',540,290,pop(u,.05),110,INK,WHITE,-.03)
        else:
            q=u-1.75;rr(c,50,560,340,560,6,None,30,hx('C98A1B'));rr(c,30,540,380,600,6,None,8)
            esposa(c,740,G,t,1.15,L=(75,-120),R=(-75,-95),bL=50,bR=-50,eyes='half',mouth='talk',look=(-.9,0));k=pop(q,.15)
            if k>0:
                with at(c,300,1240,k):rr(c,-230,-65,460,130,10,CREAM,10);text(c,'"Casi" · Gonzalo',0,-22,50,INK);text(c,'Técnica: medio rodillo',0,30,40,INK)
            label(c,'ESTILO MODERNO',540,290,pop(q,.3),112,hx('8C5BD6'),WHITE,-.03)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('5FC2A8'),hx('D4F7E8'));floor(c,hx('2C7A66'));shadow(c,540,G,360)
        rr(c,190,860,700,430,90,hx('E8593C'),14);rr(c,250,1120,580,190,50,hx('F47B5E'),13)
        gon(c,540,1310,t,1.0,legs='none',eyes='closed',mouth='o',L=(-190,-60),R=(190,-60),hr=.2);rr(c,150,1060,150,290,60,hx('E8593C'),13);rr(c,780,1060,150,290,60,hx('E8593C'),13);rr(c,280,1230,520,140,40,hx('F47B5E'),13)
        for i in range(3):q=(t*.6+i/3)%1;text(c,'z',700+q*200,800-q*260,70+q*70,WHITE,8)
        X_(c,540,1030,230,pop(t,1.0,.3),90);label(c,'¿PEREZA?',540,290,pop(t,.1),140,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('1B1B47'),hx('4B3F8F'))
        for i in range(14):spark(c,(i*271)%1080,(i*173)%1300,7+(i%3)*4,WHITE,0)
        X,Y=690,820;el(c,X,Y,330+20*sin(t*9),None,(1,.8,.3,.25),0);line(c,[(X,Y),(X+90,1500)],34);line(c,[(X,Y),(X+90,1500)],16,GREY)
        for i in range(16):a=i*pi/8+t*2;R=130+70*sin(t*17+i*2.3);line(c,[(X+40*cos(a),Y+40*sin(a)),(X+R*cos(a),Y+R*sin(a))],16,YEL);spark(c,X+(R+45)*cos(a),Y+(R+45)*sin(a),20,WHITE,0)
        el(c,X,Y,58,None,WHITE,0);a=t*2.6+2.6;x,y=X-330+100*cos(a),Y+260+110*sin(a)
        with at(c,x,y,1,.12*sin(t*6)):
            f=.55+.45*abs(sin(t*22))
            for e in(-1,1):
                c.new_path();c.move_to(e*30,-190);c.curve_to(e*300*f,-420,e*340*f,-150,e*50,-120);c.close_path();fs(c,hx('E9D9B0'),12);c.new_path();c.move_to(e*30,-130);c.curve_to(e*240*f,-120,e*220*f,60,e*40,-50);c.close_path();fs(c,hx('CDB47A'),12);el(c,e*165*f,-250,24*f,30,ORG,7)
            gon(c,0,120,t,.72,L=(-120,-250),R=(150,-260),bL=-20,bR=20,eyes='wide',mouth='grin',look=(.8,-.5))
            for e in(-1,1):curve(c,(e*30,-330),(e*40,-400),(e*85,-430),10);el(c,e*88,-434,12,None,YEL,6)
        label(c,'¡CHISPA NUEVA!',540,290,pop(u,.35),116,YEL,INK,-.03)
def s7(c,t,s):
    E1,E2=hx('B5713F'),hx('8A4F2A');bg(c,hx('8FD8F5'),hx('E3F8FF'))
    if t<s[1]:
        el(c,900,480,90,None,YEL);n=int(cl(t/1.7)*10)
        c.new_path();c.rectangle(-20,800,1140,1200);fs(c,GRN,12);c.new_path();c.rectangle(-20,850,1140,1200);fs(c,E1,10)
        c.new_path();c.rectangle(-20,1180,1140,900);fs(c,E2,8);c.new_path();c.rectangle(-20,1400,1140,900);fs(c,hx('3C9BDC'),12)
        for i in range(10):
            x=25+i*104
            if i<=n:rr(c,x,780,78,150,22,hx('4A2A18'),9);c.new_path();c.rectangle(x-6,755,90,44);c.set_source_rgba(*tuple(lerp(p,q,.405) for p,q in zip(hx('8FD8F5'),hx('E3F8FF'))));c.fill();poly(c,[(x+68,802),(x+88,768),(x+106,802)],E1,7)
        x=64+min(n,9)*104;x=max(130,min(950,x));gon(c,x,800,t,.52,L=(60,-90),R=(110,-120-60*abs(sin(t*12))),eyes='wide',mouth='talk',sweat=True);shovel(c,x+85,690-30*abs(sin(t*12)),.5,.4)
        for i in range(4):el(c,130+i*270,1050+(i%2)*60,34,22,GREY,8)
        text(c,'~ AGUA ~',540,1460,70,WHITE,8);k=pop(t,.9)
        if k>0:line(c,[(540,960),(540,1360)],12,YEL);label(c,'FALTAN 9 METROS',540,1170,k,72,YEL,INK,.0)
        label(c,f'{min(n+1,10)} POZO'+('S' if n else ''),540,270,1,120,RED,WHITE,-.03)
    else:
        u=t-s[1];floor(c,E1,1180);[ (el(c,x,y,150,44,hx('4A2A18'),11)) for x,y in((150,1250),(930,1240),(880,1430),(190,1440))]
        gon(c,540,1420,t,1.15,L=(-150,-60),R=(150,-150),eyes='closed' if u<1.4 else 'half',mouth='talk' if u<1.4 else 'wavy',look=(.7,.4),sweat=True)
        with at(c,712,1125,1,lerp(0,2.6,ease(u,1.7,.6))):poly(c,[(-75,-10),(75,-10),(55,130),(-55,130)],GREY,12);el(c,0,-10,75,22,hx('4A4F5C'),9)
        el(c,712,1110,28,None,SK) 
        for i in range(5):q=(t*1.4+i/5)%1;el(c,430-q*190,800+q*q*300+i*14,12,17,hx('6EC8F5'),6) if u<2.3 else None
        shovel(c,330,1290,1.0,-.12)
        if u>2.3:text(c,'...',820,1330,100,INK)
        label(c,'AGUA: 0 GOTAS',540,300,pop(u,2.0),112,hx('3C8FD9'),WHITE,-.03);label(c,'SUDOR: 100%',540,300,pop(u,.1) if u<2.0 else 0,120,ORG,WHITE,.02)
def pack(c,x,y,k,t,eyes=False):
    with at(c,x,y,k,.02*sin(t*4)):
        guitar(c,-90,-390,.7,-.35);roller(c,140,-520,1.1,.3);el(c,30,-430,130,None,None,26);el(c,30,-430,130,None,None,10,GREY);[line(c,[(30,-430),(30+125*cos(a*1.05),-430+125*sin(a*1.05))],6) for a in range(6)]
        rr(c,-220,-400,440,470,110,hx('8C5BD6'),15);rr(c,-160,-150,320,180,40,hx('A77BEA'),11);line(c,[(-150,-260),(150,-260)],12);rr(c,-14,-275,28,52,8,YEL,7)
        if eyes:
            for ex,ey,r in((-110,-345,26),(-50,-350,26),(60,-330,32),(130,-328,32)):el(c,ex,ey,r,None,WHITE,7);el(c,ex+8+4*sin(t*3),ey,r*.4,None,INK,0)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('F27C4A'),hx('FFD9A8'));c.new_path();c.move_to(-60,1500);c.line_to(1160,1180);c.line_to(1160,2000);c.line_to(-60,2000);c.close_path();fs(c,hx('9E3F22'),12)
        pack(c,390,1150,1.15,t);gon(c,650,1330,t,1.0,legs='walk',spd=5,lean=.35,L=(90,-60),R=(130,-40),eyes='closed',mouth='wavy',sweat=True);label(c,'PESO: 1 TONELADA',540,270,pop(t,.9),98,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('3FA6A0'),hx('C6F0E6'));floor(c,hx('1D625E'));pack(c,400,1260,1.2,t,u>.7);gon(c,730,G,t,1.1,L=(-60,-150),R=(110,-40),eyes='open',mouth='whistle',look=(.9,-.3))
        q=(t*.8)%1;note(c,930,800-q*200,1.6*min(1,(1-q)*4,q*6))
        bubble(c,300,590,430,130,(-20,140),'¡Eh, tú! ¡Hola!',pop(u,.95),66);label(c,'YO NO MIRO',540,290,pop(u,.1),120,YEL,INK,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('2A2F6E'),hx('6D78D8'));floor(c,hx('171B4A'));X=540;poly(c,[(X-70,-20),(X+70,-20),(X+230,1200),(X-230,1200)],(1,.95,.6,.35),0)
        rr(c,60,1180,960,70,16,DW);[rr(c,130+i*760,1240,60,170,8,DW) for i in(0,1)]
        guitar(c,170,1050,.6,-.1);roller(c,540,1010-20*abs(sin(t*4)),1.25,0)
        with at(c,890,1130,1):el(c,-60,-50,52,None,None,12);el(c,80,-50,52,None,None,12);line(c,[(-60,-50),(0,-130),(60,-130),(80,-50),(10,-50),(-60,-50)],12,RED)
        if t>1.3:
            q=ease(t,1.5,.5);y=lerp(300,820,q);line(c,[(540,430),(540,y)],24);el(c,540,y,34,None,GREY,10)
            for e in(-1,1):line(c,[(540,y),(540+e*110,y+50),(540+e*70,y+130)],30);line(c,[(540,y),(540+e*110,y+50),(540+e*70,y+130)],14,GREY)
        label(c,'1. ELIGE UNA',540,270,pop(t,1.1),124,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FFD166'),hx('FFF0C2'));floor(c,hx('B8791E'));shadow(c,420,G,360)
        rr(c,110,480,600,910,40,WHITE,14);rr(c,160,530,500,810,24,hx('BDEBFA'),11);line(c,[(160,930),(660,930)],14)
        rr(c,190,590,200,320,20,hx('8FD8F5'),0);guitar(c,290,805,.5,0);rr(c,430,640,200,270,20,hx('8FD8F5'),0);spider(c,530,800,.75,0)
        with at(c,410,1290,.75):bike(c,0,20,.95,0)
        for x,y,w,h in((190,590,200,320),(430,640,200,270),(210,960,400,350)):rr(c,x,y,w,h,24,(.75,.93,1,.45),8,hx('5FB8DC'));line(c,[(x+26,y+60),(x+60,y+26)],9,WHITE)
        for i in range(9):x=175+i*56;poly(c,[(x,540),(x+36,540),(x+18,590+(i%3)*22)],WHITE,6)
        rr(c,690,480,120,910,30,hx('DDE6F0'),13);rr(c,715,860,30,160,12,GREY,8)
        gon(c,885,G,t,.95,L=(-120,-190),R=(80,-60),eyes='happy',mouth='smile',front='LR')
        for i in range(5):q=(t*.5+i/5)%1;el(c,170+q*380+i*30,1370+20*sin(q*9),46*(1-q)+8,20,(1,1,1,.7),0)
        k=pop(u,2.1)
        if k>0:
            with at(c,410,1120,k,-.05):rr(c,-270,-80,540,160,24,INK,12);text(c,'EN PAUSA',45,0,88,YEL,maxw=390);[rr(c,-232+e*34,-34,18,68,5,YEL,0) for e in(0,1)]
        label(c,'LAS DEMÁS, AL FRÍO',540,270,pop(u,.1),96,hx('3C8FD9'),WHITE,-.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('F26D85'),hx('FFD3C9'));floor(c,hx('8E2F4A'),1300);X=640+30*sin(t*2)
        line(c,[(X,1390),(X,640)],34);line(c,[(X,1390),(X,640)],16,WHITE);w=[ (X+20+i*85,650+16*sin(t*8-i)) for i in range(5)]
        for i in range(4):
            for j in range(3):poly(c,[(w[i][0],w[i][1]+j*70),(w[i+1][0],w[i+1][1]+j*70),(w[i+1][0],w[i+1][1]+j*70+70),(w[i][0],w[i][1]+j*70+70)],INK if (i+j)%2 else WHITE,5)
        gon(c,340,G,t,1.1,L=(-120,-50),R=((X-340)/1.1-10,-180),eyes='angry',mouth='smile',look=(.8,-.2));label(c,'2. PON LA META',540,290,pop(t,.1),114,GRN,WHITE,-.03)
    elif t<s[1]+1.95:
        u=t-s[1];bg(c,hx('5A6078'),hx('A9AFC4'));c.new_path();c.move_to(480,900);c.line_to(600,900);c.line_to(1000,1500);c.line_to(1000,2000);c.line_to(80,2000);c.line_to(80,1500);c.close_path();fs(c,hx('3A3F54'),12)
        for i in range(6):q=((i/6+t*.5)%1)**2;y=910+q*620;rr(c,540-5-14*q,y,10+28*q,14+60*q,3,WHITE,0)
        q=.55+.08*sin(t);
        with at(c,540,860,.42):line(c,[(-200,60),(-200,-160)],20);line(c,[(200,60),(200,-160)],20);rr(c,-230,-230,460,110,8,WHITE,14);text(c,'META',0,-175,90,RED)
        gon(c,540,1430,t,.85,legs='walk',spd=14,L=(-120,-130),R=(120,-130),eyes='closed',mouth='talk',sweat=True)
        label(c,'"APRENDER GUITARRA"',540,270,pop(u,.05),88,RED,WHITE,-.02);text(c,'∞ km',540,560,150,YEL,10,font='DejaVu Sans')
    else:
        u=t-s[1]-1.95;bg(c,hx('3B1E6E'),hx('A04BD0'));floor(c,hx('24104A'),1300);poly(c,[(430,-20),(650,-20),(900,1400),(180,1400)],(1,.95,.6,.35),0);el(c,540,1400,360,60,(1,.95,.6,.4),0)
        gon(c,540,G,t,1.1,L=(-150,-120),front='',eyes='happy',mouth='grin',hr=.05*sin(t*9));guitar(c,575,1170,.9,-1.05,vib=5*sin(t*30));limb(c,(630,1035),(600,1170+20*sin(t*20)),40,38,SH);el(c,600,1172+20*sin(t*20),28,None,SK);el(c,280,1005,28,None,SK)
        for i in range(6):x=100+i*180;el(c,x,1500+14*sin(t*13+i),70,80,hx('170A33'),0);[el(c,x+e*75,1400+30*abs(sin(t*13+i)),26,None,hx('170A33'),0) for e in(-1,1)]
        label(c,'1 CANCIÓN ENTERA',540,290,pop(u,.05),100,GRN,WHITE,-.03);tick(c,880,560,75,pop(u,.85),64)
def s11(c,t,s):
    if t<s[1]:
        u=t;D=lerp(230,560,cl(t/1.7));bg(c,hx('FFD98A'),hx('FFF3D0'));el(c,170,480,85,None,YEL);c.new_path();c.rectangle(-20,800,1140,1200);fs(c,GRN,12);c.new_path();c.rectangle(-20,850,1140,1200);fs(c,WOOD,10);c.new_path();c.rectangle(-20,1440,1140,900);fs(c,hx('3C9BDC'),12)
        rr(c,330,780,420,D+60,40,hx('4A2A18'),12);c.new_path();c.rectangle(320,745,440,58);c.set_source_rgba(*tuple(lerp(p,q,.4) for p,q in zip(hx('FFD98A'),hx('FFF3D0'))));c.fill();poly(c,[(760,804),(860,690),(960,804)],WOOD,11)
        y=800+D+30;a=abs(sin(t*6));gon(c,510,y,t,.66,L=(60,-100),R=(130,-160-50*a),eyes='open',mouth='smile',look=(.6,.5));shovel(c,610,y-140-30*a,.62,.2)
        for i in range(4):q=(t*1.3+i/4)%1;el(c,620+q*220,y-200-420*sin(q*pi*.8),20,16,WOOD,7)
        for i in range(4):
            k=pop(t,.1+i*.4,.25)
            if k>0:
                with at(c,130,900+i*140,k):rr(c,-100,-52,200,104,16,WHITE,10);text(c,f'DÍA {i+1}',0,0,58,INK)
        label(c,'3. UNA AL DÍA',540,290,pop(t,.1),120,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('4E5B78'),hx('98A6C2'));floor(c,hx('5A3A24'));cloud(c,300,500,1.3);cloud(c,800,470,1.4,hx('667189'))
        for i in range(26):q=(t*1.7+i*.37)%1;x=(i*83)%1080;y=560+q*840;line(c,[(x,y),(x-10,y+46)],8,hx('9ED8F7')) if not(230<x<770 and y>640) else None
        c.new_path();c.arc(500,860,290,pi,2*pi);[c.curve_to(790-i*145-40,810,790-i*145-105,810,790-(i+1)*145,860) for i in range(4)];c.close_path();fs(c,RED,13);line(c,[(500,570),(500,1200)],20);line(c,[(500,570),(500,1200)],8,GREY)
        gon(c,440,G,t,.9,L=(66,-150),R=(170,-110-40*abs(sin(t*6))),eyes='half',mouth='line',look=(.4,.5));shovel(c,610,1190-30*abs(sin(t*6)),.8,.15)
        clock(c,870,960,140,0,t*1.2,rim=YEL);label(c,'15 MIN',870,1160,pop(u,.1),80,INK,YEL,.02)
        line(c,[(880,1390),(880,1290)],14,hx('C9935A'));el(c,880,1285,18,24,INK,0);q=(t*.8)%1;el(c,880+10*sin(q*8),1250-q*70,10+14*q,None,(1,1,1,.7*(1-q)),0)
        label(c,'SIN CHISPA TAMBIÉN',540,250,pop(u,.8),94,YEL,INK,-.02)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('45B7A4'),hx('D0F5E6'));floor(c,hx('1F6A5C'));a=abs(sin(t*9))
        with at(c,690,900,1,.16):rr(c,-260,0,520,46,10,WOOD,12);[poly(c,[(e*180-20,46),(e*180+20,46),(e*180,120)],GREY,9) for e in(-1,1)]
        gon(c,300,G,t,1.1,L=(-110,-50),R=(224,-250+90*(1-a)-60),bR=40,eyes='angry',mouth='smile',look=(.8,-.4))
        hy=1225-1.1*(310-90*(1-a))
        with at(c,547,hy,1,.9-1.1*a):line(c,[(0,30),(0,-110)],26);line(c,[(0,30),(0,-110)],12,hx('C9935A'));rr(c,-60,-150,130,56,12,GREY,11)
        label(c,'4. ACÁBALO FEO',540,290,pop(t,.35),112,GRN,WHITE,-.03)
    elif t<s[1]+2.25:
        u=t-s[1];bg(c,hx('FFC25C'),hx('FFEBC0'));floor(c,hx('B06E1C'))
        with at(c,540,1000,1,.13+.01*sin(t*5)):
            rr(c,-400,0,800,54,10,WOOD,13);[poly(c,[(e*280-26,54),(e*280+26,54),(e*280,150)],GREY,10) for e in(-1,1)]
            for i,(x,w,h,col) in enumerate(((-370,80,300,RED),(-280,70,350,hx('3C8FD9')),(-200,95,280,GRN),(-95,70,330,hx('8C5BD6')),(-15,90,300,ORG),(85,75,360,hx('F25C7A')),(170,90,270,TEAL),(270,80,310,NAVY))):
                q=ease(u,i*.09,.25)
                if q>0:book(c,x,2-500*(1-q),w,h,col)
        gon(c,540,G+60,t,.62,L=(-150,-280),R=(150,-280),eyes='happy',mouth='grin');stamp(c,'¡AGUANTA!',540,460,pop(u,1.1),120,-.08,GRN)
    else:
        u=t-s[1]-2.25;bg(c,hx('7A86C9'),hx('D5DBF7'));floor(c,hx('3E4788'))
        for a in((720,1000,26),(680,920,36)):el(c,*a,None,WHITE,9)
        cloud(c,540,640,2.5,WHITE,8);rr(c,300,690,480,36,6,YEL,10);[spark(c,320+i*150,560+(i%2)*40,26,YEL) for i in range(4)]
        gon(c,540,G,t,1.0,L=(-110,-50),R=(110,-50),eyes='wide' if u>.7 else 'happy',mouth='wavy' if u>.7 else 'smile',look=(0,-.8) if u<1 else (0,.6))
        for i,(x,col) in enumerate(((380,RED),(500,GRN),(610,ORG))):
            v=max(0,u-.25-i*.2);y=620+1500*v*v;y=min(y,1385-(0));
            with at(c,x+(i-1)*150*cl(v*1.3),y,1,v*4 if y<1385 else pi/2):book(c,-40,60,80,180,col)
        label(c,'EL PERFECTO',540,290,pop(u,.05),110,RED,WHITE,-.03)
def s13(c,t,s):
    YL=hx('FFC928')
    if t<s[1]+2.35:
        bg(c,YL);u=t-s[1];w=cl(t/1.3)
        if t<s[1]:c.new_path();c.rectangle(lerp(430,1150,w),-20,1200,1400);c.set_source_rgba(*hx('E8DCC4'));c.fill()
        floor(c,hx('9A6A42'))
        if t<s[1]:
            x=lerp(330,830,w);yy=850+180*sin(t*10);gon(c,x-120,G,t,1.05,L=(-120,-60),R=(227,(yy-1233)/1.05),bR=30,eyes='angry',mouth='grin',look=(.8,0));roller(c,x+110,yy-100,1.1,0,YL);label(c,'¡A POR ELLA!',540,290,pop(t,.1),116,RED,WHITE,-.03)
        else:
            MC=hx('E39A1E')
            with at(c,690,760,1.25):
                c.new_path();c.move_to(-150,60);c.curve_to(-190,-20,-110,-50,-40,-30);c.curve_to(-30,-130,80,-140,90,-50);c.line_to(150,-35);c.line_to(92,-10);c.curve_to(120,90,40,130,-40,120);c.curve_to(-90,118,-130,100,-150,60);c.close_path();fs(c,MC,0)
                if u>.55:el(c,45,-62,15,None,WHITE,6);el(c,49,-62,6,None,INK,0)
            gon(c,300,G,t,1.0,L=(-110,-50),R=(150,-230),eyes='open',mouth='smile',look=(.9,-.4));esposa(c,800,G,t,.85,L=(-40,-190),R=(60,-190),bL=60,bR=-60,eyes='wide',mouth='grin',look=(-.2,-.8))
            bubble(c,770,560-60,380,120,(-60,130),'¿Es un pato?',pop(u,.6),66);label(c,'¡TERMINADA!',540,250,pop(u,1.35),130,GRN,WHITE,-.03)
    else:
        u=t-s[1]-2.35;bg(c,hx('5AA9C9'),hx('CDEFF8'));[rr(c,i*150-10,j*150-10,138,138,8,(1,1,1,.16),0) for i in range(8) for j in range(13)]
        rr(c,200,440,680,800,60,YEL,16);rr(c,245,485,590,710,40,hx('E6FAFF'),11);c.save();c.new_path();c.rectangle(250,490,580,700);c.clip();rays(c,540,850,YEL,t,14,.3,.55);gon(c,540,1390,t,1.15,eyes='open',mouth='smile',L=(-120,-20),R=(120,-20));c.restore();rr(c,245,485,590,710,40,None,11)
        line(c,[(290,640),(400,530)],16,WHITE);rr(c,120,1260,840,110,30,WHITE,13);el(c,540,1300,190,34,hx('BDEBFA'),9)
        for i in range(3):spark(c,(170,920,900)[i],(560,520,1130)[i],50*abs(sin(t*5+i)),WHITE)
        label(c,'HOLA, TÚ',540,300,pop(u,.15),120,INK,YEL,-.03)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('FF9E6B'),hx('FFE9B8'));rays(c,540,800,WHITE,t,al=.2);floor(c,WOOD,1250);k=ease(t,.15,.6);h=560*k
        for lw,q in((230,INK),(204,hx('4DB4EE')),(90,hx('BDE8FF'))):line(c,[(660,1330),(660,1330-h-60*abs(sin(t*8)))],lw,q)
        for i in range(12):q=(t*1.1+i/12)%1;e=1 if i%2 else -1;el(c,660+e*q*(230+i*12),1330-h-240*sin(q*pi)*1+q*q*620,18,25,hx('4DB4EE'),8)
        el(c,660,1345,190,42,None,13);rr(c,470,1320,380,130,20,GREY,13);[line(c,[(470+i*95,1325),(470+i*95,1445)],8) for i in(1,2,3)];line(c,[(475,1385),(845,1385)],8)
        gon(c,250,1420,t,1.0,L=(-140,-320),R=(130,-320),bL=-30,bR=30,eyes='happy',mouth='grin');label(c,'1 POZO, CON AGUA',540,260,pop(t,.9),104,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('6A35C9'),hx('D08BF0'));rays(c,540,930,WHITE,t,al=.13);k=pop(u,.05);p=.5+.42*ease(u,.5,1.8)
        gon(c,540,1010,t,.78,L=(-130,-60),R=(140,-60),bR=30,eyes='open',mouth='smile' if u<2 else 'grin',look=(0,.3),legs='stand')
        rr(c,110,1020,860,170,60,WHITE,16);rr(c,135,1045,810*p,120,44,GRN,9);text(c,f'{int(p*100)}%',540,1105,100,INK)
        label(c,'¿Y TÚ?',540,290,k*(1+.02*sin(t*6)),190,YEL,INK,-.04);label(c,'¿QUÉ VAS A TERMINAR?',540,1350,pop(u,.8),82,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
