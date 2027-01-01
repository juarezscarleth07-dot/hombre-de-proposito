from kit import *
import kit
from esc import floor,G
KEY=set('cuántos ejercicios guardados hecho pulgar forma ruperto chándal etiqueta prueba correr sofá sano hamburguesa madrugar tres consejos panadero cansa pepinillos aprender carta cenar mapa viajar información empezar sabes primero idea haces segundo pequeño hoy minuto torpe cajón tercero borra enfadar cuarto cuesta cuenta raya papel flexiones gritos fatal orgulloso sola cosa tú'.split())
SK=hx('F3B58C');HR=hx('F0C23C');JK=hx('2F62E0');JD=hx('2450BE');CE=hx('96600A');WOOD=hx('A5653A');SOF=hx('D9577A');VERD=hx('7DB83A')
_poly=kit.poly;_head=kit.head;TT=[0];TAG=[True]
def etiqueta(c,x,y,k,t,sucia=False,txt='NUEVO'):
    with at(c,x,y,k,.22*sin(t*5)):
        line(c,[(0,0),(0,40)],7);_poly(c,[(0,24),(46,58),(46,170),(-46,170),(-46,58)],hx('E6D9A8') if sucia else WHITE,9);el(c,0,62,9,None,RED,5);text(c,txt,0,118,30,RED,maxw=78)
        line(c,[(-26,146),(26,146)],6,GREY)
def _chaq(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        for e in(-1,1):line(c,[(e*88,-150),(e*94,0)],14,YEL)
        line(c,[(0,-200),(0,8)],12,WHITE);rr(c,-8,-120,16,34,6,GREY,5)
        for e in(-1,1):_poly(c,[(0,-188),(e*62,-226),(e*70,-180)],YEL,8)
        if TAG[0]:etiqueta(c,50,-172,.78,TT[0],TAG[0]=='s')
        return
    _poly(c,p,f,lw,st,close)
def rhead(c,x,y,t,k=1,r=0,cascos=True,**q):
    q={**dict(skin=SK),**q,'style':'none','hair':CE};_head(c,x,y,t,k=k,r=r,**q)
    with at(c,x,y,k,r):
        e_=q.get('eyes','half');up={'wide':-22,'happy':-12}.get(e_,0);b=q.get('brow');b=b if b is not None else {'angry':16,'half':-8,'wide':-14,'happy':-4}.get(e_,0)
        line(c,[(-20,-54+up+b),(20,-54+up+b)],13,CE)
        c.new_path();c.move_to(-130,10);c.curve_to(-150,-100,-120,-190,-40,-185);c.curve_to(-30,-262,120,-270,150,-170);c.curve_to(120,-195,95,-180,104,-150);c.curve_to(135,-110,136,-50,130,10);c.curve_to(112,0,112,-50,96,-88);c.curve_to(30,-118,-40,-112,-94,-88);c.curve_to(-110,-50,-112,0,-130,10);c.close_path();fs(c,HR,11)
        curve(c,(-20,-165),(20,-225),(90,-215),9,hx('B98512'));curve(c,(0,-135),(40,-170),(80,-165),9,hx('B98512'))
        if cascos:
            for lw,col in((40,INK),(20,RED)):
                c.new_path();c.arc(0,-40,152,pi*1.04,pi*1.96);c.set_source_rgba(*col);c.set_line_width(lw);c.stroke()
            for e in(-1,1):rr(c,e*140-30,-42,60,112,26,RED,10)
def rup(c,x,y,t,k=1,tag=True,**h):
    kit.poly=_chaq;kit.head=rhead;TT[0]=t;TAG[0]=tag
    try:guy(c,x,y,t,k,**{**dict(shirt=JK,pants=JD,skin=SK,hair=HR),**h})
    finally:kit.poly=_poly;kit.head=_head
def sofa(c,x,y,k=1,col=SOF,frente=False):
    d=tuple(v*.82 for v in col)
    with at(c,x,y,k):
        if not frente:rr(c,-330,-430,660,360,80,col,13);line(c,[(0,-410),(0,-180)],8,d)
        else:
            rr(c,-330,-190,660,130,50,col,13);rr(c,-330,-90,660,80,24,d,12)
            for e in(-1,1):rr(c,e*360-62,-290,124,280,58,col,13);rr(c,e*330-20,-16,40,40,8,WOOD,9)
def mini(c,x,y,k,t,col=RED):
    a=abs(sin(t*6))
    with at(c,x,y-26*a*k,k):
        for e in(-1,1):line(c,[(0,-60),(e*(14+34*a),0)],15);line(c,[(0,-120),(e*62,-120-70*(a*2-1))],15)
        line(c,[(0,-60),(0,-125)],38);line(c,[(0,-60),(0,-125)],22,col);el(c,0,-170,32,None,SK,8)
def card(c,x,y,k=1,r=0,i=0,t=0,cara=None):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-95,-62,190,124,20,[hx('FF9F45'),hx('5CC8E8'),hx('9AE07A'),hx('F58AB0'),hx('B79CF0')][i%5],10)
        if cara:
            for e in(-1,1):el(c,e*32,-10,13,16,WHITE,6);el(c,e*32+3,-8,6,None,INK,0)
            c.new_path();c.arc(0,16,20,.15*pi,.85*pi) if cara=='ok' else c.arc(0,36,18,1.2*pi,1.8*pi);fs(c,None,7)
        else:el(c,0,0,36,None,WHITE,8);_poly(c,[(-11,-18),(20,0),(-11,18)],RED,0)
def pesa(c,x,y,k=1,r=0,col=INK):
    with at(c,x,y,k,r):
        line(c,[(-90,0),(90,0)],26);line(c,[(-90,0),(90,0)],12,GREY)
        for e in(-1,1):rr(c,e*100-24,-62,48,124,14,col,9);rr(c,e*136-16,-42,32,84,10,col,9)
def pulgar(c,x,y,k,t):
    b=sin(t*7);o=-40*b
    with at(c,x,y,k):
        for e in(-1,1):
            sx,sy=e*130,-170;ex,ey=e*330,-150+o*.3;hxx,hy=e*300,-430+o
            for w,cc in((118,INK),(98,SK)):line(c,[(sx,sy),(ex,ey),(hxx,hy)],w,cc)
            el(c,(sx+ex)/2,(sy+ey)/2-46-12*b,88,58,SK,10);el(c,(sx+ex)/2,(sy+ey)/2-10,92,48,SK,0)
        line(c,[(-470,-460+o),(470,-460+o)],44);line(c,[(-470,-460+o),(470,-460+o)],24,GREY)
        for e in(-1,1):phone(c,e*470,-460+o,170,310,1,0,hx('BDF4FF'),lambda:mini(c,0,90,.9,t));el(c,e*300,-440+o,62,54,SK,10)
        c.new_path();c.move_to(-150,330);c.curve_to(-215,60,-165,-60,-165,-170);c.curve_to(-165,-400,165,-400,165,-170);c.curve_to(165,-60,215,60,150,330);c.close_path();fs(c,SK,14)
        c.new_path();c.move_to(-105,-210);c.curve_to(-110,-370,110,-370,105,-210);c.curve_to(60,-180,-60,-180,-105,-210);c.close_path();fs(c,hx('FFDCC8'),9)
        for e in(-1,1):el(c,e*55,-85,34,40,WHITE,9);el(c,e*55+6,-80,13,None,INK,0);line(c,[(e*18,-122),(e*92,-142)],16)
        c.new_path();c.arc(0,-20,50,0,pi);c.close_path();fs(c,WHITE,9)
        for i in range(2):c.new_path();c.arc(0,90+i*70,70,.25*pi,.75*pi);fs(c,None,8,hx('C98458'))
def s1(c,t,s):
    if t<s[1]:
        bg(c,hx('3C2E8C'),hx('8E6FE0'));rays(c,540,850,WHITE,t,al=.13);floor(c,hx('2B1F66'),1400)
        sofa(c,500,1500,1.45)
        rup(c,470,1590,t,1.55,legs='none',L=(-90,-60),R=(165,-175+8*sin(t*16)),bL=20,bR=30,eyes='wide' if t<1.9 else 'open',mouth='grin' if t<1.9 else 'line',look=(.8,.3) if t<1.9 else (.2,-.9),hr=.05*sin(t*5),tag=False)
        sofa(c,500,1500,1.45,frente=True)
        phone(c,850,1010,300,500,1,.07+.02*sin(t*22),hx('CFF6FF'),lambda:mini(c,0,150,1.5,t))
        for i in range(8):
            a=.0+i*.24;q=1 if t<0 else cl((t-a+.45)/.45)
            if t>a-.45:
                X=lerp(850,150+(i%2)*26,q);Y=lerp(900,1400-i*82,q)+170*sin(q*pi);card(c,X,Y,.5+.45*q,(-.1+.07*(i%3))+(1-q)*5,i)
        label(c,f'{304+int(min(8,t*4.2))} GUARDADOS',540,215,1+.04*abs(sin(t*13)) if t<1.9 else 1,110,YEL,INK,-.03)
        label(c,'HECHOS: 0',540,385,pop(t,1.75,.3),110,RED,WHITE,.02)
    else:
        u=t-s[1];bg(c,hx('FF7A3D'),hx('FFD05C'));rays(c,540,900,WHITE,t*3,16,.2,.25);floor(c,hx('C4431F'),1330)
        if u<1.35:pulgar(c,540,1120,.82*pop(u+.2,0,.3)+.05*sin(t*14),t)
        else:
            pulgar(c,730,1150,.52,t);rup(c,200,1400,t,.95,L=(-120,-20),R=(110,-20+10*sin(t*9)),eyes='half',mouth='wavy',look=(1,-.5),tag=False)
        label(c,'TU PULGAR',540,215,pop(u+.15,0,.3),130,INK,YEL,-.03);label(c,'¡EN FORMA!',540,390,pop(u,.75),110,RED,WHITE,.03)
def pedestal(c,t,x,y,tapa=1,lift=0):
    _poly(c,[(x-150,y),(x+150,y),(x+110,y-330),(x-110,y-330)],hx('EDE3FA'),12);rr(c,x-150,y-370,300,54,12,WHITE,11)
    if tapa:
        Y=y-370-lift;c.new_path();c.move_to(x-170,Y+40);c.curve_to(x-120,Y-60,x-150,Y-330,x,Y-340);c.curve_to(x+150,Y-330,x+120,Y-60,x+170,Y+40)
        for i in range(5):xx=x+170-i*68;c.curve_to(xx-12,Y+80,xx-52,Y+80,xx-68,Y+40)
        c.close_path();fs(c,hx('C93B6E'),12);text(c,'?',x,Y-140,200,YEL,11)
def s2(c,t,s):
    if t<1.95:
        bg(c,hx('35B9A4'),hx('C2F5E4'));floor(c,hx('1C7A6C'));rr(c,620,500,360,820,40,hx('C9935A'),13);rr(c,655,535,290,750,26,hx('D9F6FF'),9)
        c.save();c.new_path();c.rectangle(655,535,290,750);c.clip();rup(c,800,1340,t,.92,flip=-1,L=(-95,-20),R=(105,-235),bR=60,eyes='happy',mouth='grin',cascos=True);c.restore();line(c,[(690,760),(760,590)],12,WHITE)
        rup(c,330,G,t,1.2,L=(-95,-20),R=(140,-245+8*sin(t*8)),bL=60,bR=70,eyes='open',mouth='grin',look=(.9,-.1));label(c,'CHÁNDAL NUEVO',540,260,pop(t,.1),104,YEL,INK,-.03)
        for i in range(4):spark(c,110+i*290,430+(i%2)*90,40*abs(sin(t*5+i)),WHITE)
    elif t<s[1]:
        u=t-1.95;bg(c,hx('FFC928'),hx('FFF0B0'));rays(c,600,800,WHITE,t,al=.35);floor(c,hx('D1962A'),1480)
        with at(c,330,1950,1):rup(c,0,0,t,2.3,L=(-95,-20),R=(95,-10),eyes='wide',mouth='o',look=(.9,.3),tag=False)
        etiqueta(c,800,560,2.9*max(.2,pop(u,0,.3)),t);X_(c,800,905,1,0);label(c,'¿Y LA ETIQUETA?',540,260,pop(u,.1),104,RED,WHITE,-.02)
    else:
        u=t-s[1];bg(c,hx('43307F'),hx('A678D8'));floor(c,hx('2A1C57'));_poly(c,[(700,-20),(900,-20),(1030,1370),(430,1370)],(1,.95,.7,.28),0)
        pedestal(c,t,730,G-20,1,14*abs(sin(t*6)) if u>1.1 else 0)
        rup(c,290,G,t,1.08,lean=.14,L=(-90,-30),R=(205,-165),eyes='wide' if u>1.1 else 'open',mouth='o',look=(1,-.1));label(c,'LA PRUEBA',540,240,pop(u,.1),130,YEL,INK,-.03);label(c,'AL FINAL',730,520,pop(u,.55),84,WHITE,INK,.03)
def corredor(c,x,y,k,t,col,sk,i):guy(c,x,y,t+i*.2,k,legs='walk',spd=17,lean=.16,L=(-120+60*sin(t*17),-130),R=(120+60*sin(t*17),-140),shirt=col,pants=hx('2A2733'),skin=sk,hair=hx('3A2418'),style=['flat','tuft','curly'][i],tie=False,eyes='open',mouth='talk',look=(.9,0))
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('5CC4F2'),hx('D8F5FF'));cloud(c,220,520,.8,WHITE,8);cloud(c,860,470,.6,WHITE,8);floor(c,hx('D8623C'),830)
        for i in range(3):line(c,[(-20,1180+i*120),(1100,1180+i*120)],9,WHITE)
        for i in range(3):corredor(c,(-260+t*820+i*330)%1700-200,900+i*12,.56,t,[RED,GRN,YEL][i],[hx('8C5230'),hx('F6C9A4'),hx('B9794E')][i],i)
        sofa(c,520,1470,1.1);rup(c,500,1480,t,1.0,legs='none',L=(-75,-60),R=(120,-175),eyes='open',mouth='smile',look=(.8,.1),tag=True);sofa(c,520,1470,1.1,frente=True);phone(c,665,1110,150,260,1,.06,hx('CFF6FF'),lambda:mini(c,0,80,.8,t))
        label(c,'CORRER',540,250,pop(t,.1),140,RED,WHITE,-.03);rr(c,380,1295,280,110,14,WHITE,10);text(c,'Nº 7',520,1350,76,INK)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('8FD96A'),hx('E6FAC8'));dots(c,hx('A5E384'));floor(c,hx('4D8C33'))
        rup(c,380,1560,t,1.45,legs='none',L=(-60,-130),R=(70,-130),bL=50,bR=-50,eyes='happy',mouth='talk' if u>1 else 'grin',tag=False)
        phone(c,850,880,300,500,1,.05*sin(t*3),WHITE,lambda:(el(c,0,-60,90,70,GRN,9),el(c,-70,-10,60,52,GRN,9),el(c,70,-10,60,52,GRN,9),rr(c,-32,10,64,120,20,hx('B6E08A'),9),text(c,'SANO',0,185,66,INK)))
        y=1310-240*(1-pop(u,.35,.4)) if u<.8 else 1310+6*sin(t*9)
        with at(c,400,y,1.1,.03*sin(t*5)):
            rr(c,-290,60,580,90,40,hx('E39A45'),13);rr(c,-310,15,620,62,28,hx('7A3E22'),12);_poly(c,[(-300,10),(300,10),(220,62),(150,14),(40,70),(-60,14),(-180,60)],YEL,9);c.new_path();c.move_to(-310,-5);[c.curve_to(-310+i*78+20,35,-310+i*78+58,35,-310+i*78+78,-5) for i in range(8)];c.close_path();fs(c,GRN,10)
            c.new_path();c.move_to(-295,-12);c.curve_to(-280,-210,280,-210,295,-12);c.close_path();fs(c,hx('EFAA52'),13);[el(c,a,b,13,8,CREAM,4) for a,b in((-140,-90),(-50,-125),(50,-110),(140,-80),(0,-70))]
        label(c,'COMER SANO',540,250,pop(u,.1),130,GRN,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('0F1440'),hx('28307A'));el(c,200,520,80,None,hx('FFF1B8'));[spark(c,(i*271+380)%1080,400+(i*133)%330,9+(i%3)*4,WHITE,0) for i in range(12)]
        rr(c,80,830,920,500,50,WOOD,13);el(c,540,1120,420,None,(.7,.95,1,.25),0);rr(c,210,930,660,290,90,WHITE,12)
        rhead(c,500,1050,t,1.35,0,eyes='wide',mouth='grin',look=(.5,.6));c.new_path();c.move_to(60,1220);c.curve_to(300,1150,780,1150,1020,1220);c.line_to(1040,1560);c.line_to(40,1560);c.close_path();fs(c,hx('E06A4A'),12)
        phone(c,760,1230,230,380,1,.1,hx('FFF0B0'),lambda:(el(c,0,0,48,None,YEL,8),[line(c,[(68*cos(a*pi/4),68*sin(a*pi/4)),(92*cos(a*pi/4),92*sin(a*pi/4))],9,ORG) for a in range(8)],text(c,'¡ARRIBA!',0,125,46,INK)))
        rr(c,620,600,350,170,30,INK,12);text(c,'3:00',795,688,140,RED if (u*2)%1<.7 else hx('5A1A22'));label(c,'MADRUGAR',540,290,pop(u,.1),130,YEL,INK,-.03)
def panadero(c,x,y,t,k,**h):
    guy(c,x,y,t,k,**{**dict(shirt=WHITE,pants=hx('7C8798'),skin=hx('B9794E'),hair=hx('2B211E'),style='none',must=True,tie=False),**h})
    hy=y-k*(468);rr(c,x-120*k,hy-175*k,240*k,80*k,16,WHITE,11)
    for a,b,r in((-80,-200,60),(0,-225,72),(80,-200,60)):el(c,x+a*k,hy+b*k,r*k,None,WHITE,11)
    rr(c,x-108*k,hy-190*k,216*k,60*k,14,WHITE,0)
def pan(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):rr(c,-170,-34,340,68,34,hx('E0A04A'),11);[line(c,[(-100+i*66,-16),(-76+i*66,16)],9,CREAM) for i in range(4)]
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('F7B267'),hx('FFE9C4'));rr(c,40,620,1000,40,10,WOOD,11);[pan(c,160+i*190,585,.5,0) for i in range(5)];floor(c,hx('B5713F'))
        a=sin(t*7);panadero(c,790,1330,t,1.0,L=(-50,-90+14*a),R=(60,-90-14*a),bL=50,bR=-50,eyes='half',mouth='line',look=(-.9,0))
        rup(c,290,1380,t,1.08,L=(-150,-225-40*a),R=(150,-225+40*a),bL=-60,bR=60,eyes='open',mouth='talk',look=(.8,0))
        for e,z in((-1,-a),(1,a)):pan(c,290+e*165,1380-162-243+43*z*1,.75,.1*z)
        rr(c,540,1180,620,290,16,hx('C98A4B'),13);el(c,800,1180,100,40,CREAM,10)
        bubble(c,590,420,620,180,(-170,170),'¡Esa espalda, recta!',pop(t,.35),72);label(c,'CONSEJOS GRATIS',540,215,pop(t,.1),96,RED,WHITE,-.02)
    else:
        u=t-s[1];bg(c,hx('E8413C'),hx('FF9A6B'));rays(c,540,900,WHITE,t*4,18,.2,.2);floor(c,hx('9C2230'));j=7*sin(t*45)
        rup(c,430+j,1510,t,1.42,lean=.06*sin(t*11),L=(70,-120),R=(215,-205),bL=-50,bR=40,eyes='angry' if u<2.1 else 'closed',mouth='wavy' if u<2.1 else 'o',sweat=True,skin=hx('F08A72'),look=(.8,.6),tag=False)
        x=700+j*1.6
        rr(c,x-140,960,280,330,44,(.72,.92,.62,.85),13);rr(c,x-120,905,240,70,16,YEL,12)
        for i in range(3):
            y=1180-12*abs(sin(t*3+i));rr(c,x-102+i*72,y-110,58,180,29,VERD,9)
        for e in(-1,1):rr(c,x-2+e*17-15,1100-12*abs(sin(t*3+1)),30,20,7,INK,0)
        c.new_path();c.arc(x-1,1140,12,0,pi);fs(c,None,6)
        for p,q in(((150*1.5*0+x-150,1200),(x-150,1100)),):el(c,p[0],p[1],42,None,hx('F08A72'),11)
        el(c,x+40,905,48,40,hx('F08A72'),11)
        label(c,'PEPINILLOS 1',540,225,pop(u,.1),104,GRN,WHITE,-.03);label(c,'RUPERTO 0',540,385,pop(u,1.3),104,INK,WHITE,.03)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('F2C84B'));rays(c,540,900,WHITE,t,al=.3);floor(c,hx('B8862A'));rup(c,540,1480,t,1.45,L=(-90,-20),R=(75,-190),bR=60,eyes='open',mouth='wavy',look=(.4,-1));[text(c,'?',230+i*620,520+40*sin(t*6+i),220,RED,11) for i in(0,1)]
    else:
        u=t-s[1];bg(c,hx('4FB3F0'),hx('CDEEFF'));rays(c,540,900,YEL,t,16,.2,.35);floor(c,hx('3E9C58'),1230)
        for e in(-1,1):rr(c,540+e*450-35,520,70,880,12,WHITE,12);[rr(c,540+e*450-35,520+i*110,70,55,0,INK,0) for i in range(8)]
        rr(c,60,430,960,160,20,RED,13);text(c,'META',540,512,130,WHITE,9)
        sofa(c,540,1440,1.25);rup(c,540,1460,t,1.15,legs='none',L=(-150,-280+14*sin(t*9)),R=(150,-280-14*sin(t*9)),bL=-40,bR=40,eyes='happy',mouth='grin',tag=True);sofa(c,540,1440,1.25,frente=True)
        q=ease(u,.25,.5);_poly(c,[(95,1130),(440,1190+20*q),(640,1190+20*q),(985,1130),(985,1180),(640,1245+20*q),(440,1245+20*q),(95,1180)],YEL,10)
        for i in range(34):
            yy=(i*97+u*520)%1500;rr(c,(i*167)%1060+20*sin(t*4+i),yy,26,38,5,[RED,YEL,GRN,hx('B79CF0'),WHITE][i%5],5)
        label(c,'¡HE VISTO UN VIDEO!',540,255,pop(u,.55),92,INK,YEL,-.02)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('7A2E4A'),hx('D97A7A'));floor(c,hx('4F1A30'));rup(c,540,1400,t,1.25,legs='none',L=(-175,-150),R=(175,-150),bL=10,bR=-10,eyes='open',mouth='talk',look=(0,.7),tag=False)
        rr(c,300,1010,480,330,14,CREAM,13);line(c,[(540,1010),(540,1340)],8);text(c,'CARTA',420,1070,64,RED);text(c,'POLLO',660,1070,64,INK);[line(c,[(340+k_*240,1135+i*52),(500+k_*240,1135+i*52)],9,GREY) for i in range(4) for k_ in(0,1)]
        [el(c,690+i*42,1008+(i%2)*6,24,None,hx('B45A5E'),0) for i in range(3)]
        el(c,540,1400,460,90,WHITE,13);el(c,540,1385,180,40,hx('E8EDF4'),10);text(c,'ñam',820,760-30*abs(sin(t*8)),96,YEL,9);label(c,'LEER NO ES CENAR',540,255,pop(t,.1),98,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F0A868'),hx('FFE6C2'));floor(c,hx('9C5A34'),1300)
        rr(c,110,440,860,520,14,hx('8FD3F5'),14)
        for p in(((180,520),(380,490),(450,640),(300,760),(190,690)),((560,520),(860,500),(900,680),(700,800),(590,660)),((400,830),(560,800),(600,920),(430,920))):_poly(c,p,hx('A9D98A'),8)
        c.set_dash([24,20]);line(c,[(300,620),(520,720),(760,620)],12,RED);c.set_dash([])
        X=540;rup(c,X,1400,t,1.0,L=(-170,-170+50*sin(t*8)),R=(170,-170-50*sin(t*8)),eyes='open',mouth='grin',look=(.5,-.2),cascos=False,tag=True)
        el(c,X,1400-468-20,128,74,(.7,.95,1,.35),24);el(c,X,1400-468-20,128,74,None,14,ORG);line(c,[(X+140,1000),(X+175,960),(X+175,740)],40);line(c,[(X+140,1000),(X+175,960),(X+175,740)],20,ORG)
        el(c,X,1245,170,58,None,40);el(c,X,1245,170,58,None,24,hx('FFD84A'));el(c,X,1245,170,58,None,24,hx('FFD84A'))
        label(c,'MIRAR NO ES VIAJAR',540,255,pop(u,.1),94,INK,YEL,-.03)
def tarro(c,x,y,w,h,f,col,txt,t,n=0):
    rr(c,x-w/2,y-h,w,h,50,(1,1,1,.45),0)
    c.save();rr(c,x-w/2+8,y-h+8,w-16,h-16,44,None,0);c.clip();c.new_path();c.rectangle(x-w/2,y-h*f,w,h);fs(c,col,0)
    for i in range(n):card(c,x-w*.3+(i*89)%(w*.66),y-60-(i//3)*88,.62,(i%5-2)*.2,i)
    c.restore();rr(c,x-w/2,y-h,w,h,50,None,14);rr(c,x-w/2+20,y-h-40,w-40,46,14,GREY,11) if f<.5 else None
    rr(c,x-w/2+20,y-120,w-40,92,14,WHITE,9);text(c,txt,x,y-74,62,INK,maxw=w-70)
def s7(c,t,s):
    m=t>=s[1];bg(c,hx('3D9BE0'),hx('CFEBFF'));floor(c,hx('1F5F96'),1290);rr(c,-30,1290,1140,70,0,WOOD,13)
    tarro(c,300,1290,400,640,.95,hx('FFE38A'),'LO QUE SÉ',t,18)
    for i in range(6):
        q=(t*.9+i/6)%1;card(c,300+(140+i*16)*(1 if i%2 else -1)*q,660-220*sin(q*pi)+q*q*640,.6*cl((1-q)*6),q*4,i)
    tarro(c,790,1290,380,640,.03,hx('FFC89A'),'LO QUE HAGO',t)
    a=t*3;fx,fy=790+110*cos(a),930+70*sin(a*1.7)
    for e in(-1,1):el(c,fx+e*18,fy-20,20,12,(1,1,1,.8),5)
    el(c,fx,fy,20,15,INK,0);el(c,fx+14,fy-6,7,None,RED,0)
    if not m:label(c,'¡NO CABE MÁS!',540,300,pop(t,.1),120,YEL,INK,-.03)
    else:
        u=t-s[1];label(c,'¿Y AQUÍ?',540,300,pop(u,.05),140,RED,WHITE,-.03);b=20*sin(t*10);line(c,[(790,430+b),(790,560+b)],52);line(c,[(790,430+b),(790,560+b)],28,RED);_poly(c,[(710,540+b),(870,540+b),(790,630+b)],RED,11);line(c,[(790,500+b),(790,550+b)],26,RED)
def cardpie(c,x,y,i,t,paso=0):
    for e in(-1,1):line(c,[(x+e*34,y+50),(x+e*34+(16*sin(t*10+e) if paso else 0),y+120)],15)
    card(c,x,y,1,.04*sin(t*5+i),i,t,'mal' if i else 'ok')
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('F58AB0'),hx('FFDCE8'));floor(c,hx('A83E6C'));o=90*ease(t,1.2,.6)
        for i in range(1,5):cardpie(c,500+i*190-o*.6,1290-(0),i,t)
        for x in(560,960):line(c,[(x,1400),(x,1130)],26);line(c,[(x,1400),(x,1130)],12,YEL);el(c,x,1120,24,None,YEL,9)
        curve(c,(560,1150),(760,1290),(960,1150),20,RED,8)
        rup(c,250,G,t,1.1,L=(-95,-20),R=(150,-200),bL=60,eyes='open',mouth='smile',look=(.9,0));cardpie(c,450,1010-20*abs(sin(t*4)),0,t)
        rr(c,660,620,340,220,24,INK,12);text(c,'TURNO',830,680,64,WHITE);text(c,'1',830,772,120,GRN);label(c,'1. UNA IDEA CADA VEZ',540,260,pop(t,.1),88,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('3FAE8C'),hx('CFF5E2'));floor(c,hx('226B55'));h=u>1.9;ph=max(0,sin((u-.5)*5.2)) if u>.5 else 0
        d=90*ph;k=1.05
        # sentadilla
        with at(c,330,G,k):
            for e in(-1,1):limb(c,(e*36,-150+d),(e*62,-22),e*(-10-d*.75),36,JD);rr(c,e*62-40+e*6,-34,84,40,20,hx('3A2A2A'),9)
        rup(c,330,G+d*k,t,k,legs='none',L=(-60,-185),R=(150,-185),eyes='open' if not h else 'happy',mouth='o' if ph>.4 else 'grin',sweat=True)
        phone(c,790,960,400,700,1,0,hx('DDE6F5'),lambda:(card(c,0,-30,1.5,0,1),))
        k2=1 if not h else max(0,1-ease(u,1.9,.35))
        if k2>0.02:
            with at(c,790,960,1.0,(.12*sin(t*20) if u>1.5 else 0)):
                op=-50*ease(u,1.55,.25);c.new_path();c.arc(0,-90+op,80,pi,2*pi);c.line_to(80,-20);c.move_to(-80,-20+op);c.line_to(-80,-90+op);c.set_source_rgba(*INK);c.set_line_width(56);c.stroke()
                c.new_path();c.arc(0,-90+op,80,pi,2*pi);c.line_to(80,-20);c.move_to(-80,-20+op);c.line_to(-80,-90+op);c.set_source_rgba(*GREY);c.set_line_width(32);c.stroke()
                rr(c,-130,-30,260,210,30,YEL,14);el(c,0,55,28,None,INK,0);_poly(c,[(-14,60),(14,60),(22,120),(-22,120)],INK,0)
        else:tick(c,790,1190,70,pop(u,2.1),60)
        label(c,'PRIMERO, HAZLA',540,260,pop(u,.1),110,INK,WHITE,-.03) if not h else label(c,'AHORA SÍ: SIGUIENTE',540,260,pop(u,1.95),92,GRN,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('FFA94D'),hx('FFE6B8'));rays(c,540,1000,WHITE,t,al=.25);floor(c,hx('B8622A'),1340);rr(c,-30,1230,1140,80,0,WOOD,13)
        rup(c,420,1470,t,1.45,legs='none',lean=.1,L=(-60,-130),R=(200,-165-50*ease(t,.9,.8)),bR=30,eyes='wide',mouth='o',look=(1,.3),tag=False)
        x,y=420+1.45*205,1470-1.45*(315+50*ease(t,.9,.8))+10
        for e in(-1,1):line(c,[(x-10,y),(x+100,y+e*14)],20);line(c,[(x-10,y),(x+100,y+e*14)],8,GREY)
        pesa(c,x+124,y,.3,0,RED);el(c,x+124,y,95,None,(1,1,1,.25),9,WHITE)
        rr(c,230,1230,840,80,0,WOOD,0) if 0 else None;rr(c,-30,1250,1140,230,0,WOOD,13)
        label(c,'2. PEQUEÑO Y HOY',540,260,pop(t,.1),104,GRN,WHITE,-.03)
        if t>1.2:text(c,'¡pin!',x+120,y-150,80,RED,8)
    else:
        u=t-s[1];bg(c,hx('6A5AD8'),hx('D2C9FF'));floor(c,hx('3B2E96'))
        rr(c,50,960,440,430,16,WOOD,13);rr(c,80,1200,380,150,12,hx('C98A4B'),11);el(c,270,1275,20,None,YEL,8)
        rr(c,110,800,320,300,14,CREAM,11);text(c,'PLAN',270,860,64,INK);text(c,'PERFECTO',270,925,54,INK,maxw=270)
        for e in(-1,1):c.new_path();c.arc(270+e*55,985,22,.1*pi,.9*pi);fs(c,None,8)
        rr(c,65,1040,410,150,12,hx('C98A4B'),12);el(c,270,1115,20,None,YEL,8)
        for i in range(3):p=(t*.5+i/3)%1;text(c,'z',400+p*60,780-p*260,50+p*70,WHITE,8)
        for i in range(4):line(c,[(65,1040),(65+[130,105,60,10][i],1040-[6,60,110,135][i])],5,WHITE)
        for r in(50,90):line(c,[(65+r,1038),(65+r*.8,1040-r*.5),(65+r*.45,1040-r*.82),(65+r*.08,1040-r)],5,WHITE)
        a=.13*sin(t*7)
        with at(c,770,G,1,a):
            limb(c,(0,-150),(10,-22),0,38,JD);rr(c,-25,-34,92,40,20,hx('3A2A2A'),9);limb(c,(40,-150),(190,-190+30*sin(t*9)),-20,38,JD);rr(c,180,-225+30*sin(t*9),44,92,20,hx('3A2A2A'),9)
            rup(c,0,0,t,1.0,legs='none',L=(-180,-200+50*sin(t*8)),R=(175,-270-40*sin(t*8)),eyes='wide',mouth='talk',sweat=True)
        label(c,'1 MINUTO TORPE',540,260,pop(u,.1),110,YEL,INK,-.03);tick(c,770,560,80,pop(u,1.9),64)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('27B3C4'),hx('C8F6F7'));floor(c,hx('137684'));phone(c,760,940,440,780,1,.03*sin(t*26),WHITE,lambda:None)
        rup(c,270,G,t,1.1,L=(-90,-40),R=(150,-140+8*sin(t*26)),eyes='angry',mouth='grin',look=(.9,0),lean=-.06)
        mx,my=480,1010
        for i in range(15):
            q=cl((t-.35-i*.14)/.4);X,Y=640+(i%3)*120,680+(i//3)*125
            if q<1:card(c,lerp(X,mx,q*q),lerp(Y,my,q*q),.62*(1-q*.75),q*5,i)
        curve(c,(260,1390),(300,1180),(440,1060),62,hx('4A4F5C'),RED and INK,8) if 0 else None
        curve(c,(120,1330),(330,1420),(430,1060),44,hx('4A4F5C'),INK and 9)
        _poly(c,[(400,1090),(450,1120),(560,1040),(480,930)],RED,12);el(c,420,1095,34,None,SK,10)
        rr(c,20,1230,200,160,60,RED,13);el(c,70,1390,34,None,INK,0);el(c,170,1390,34,None,INK,0)
        label(c,'3. BORRA LO QUE SOBRA',540,260,pop(t,.1),86,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FFD45C'),hx('FFF4C9'));rays(c,540,900,WHITE,t,al=.35);floor(c,hx('D1962A'))
        for i in range(3):
            x=250+i*290;y=980+(i%2)*120+18*sin(t*6+i)
            for e in(-1,1):line(c,[(x+e*45,y+80),(x+e*45,y+200)],20)
            a=-1.0+.5*sin(t*12+i);line(c,[(x+130,y+10),(x+130+110*cos(a),y+10+110*sin(a))],20);el(c,x+130+110*cos(a),y+10+110*sin(a),22,None,WHITE,9);card(c,x,y,1.45,.05*sin(t*6+i),i+1,t,'ok')
        bubble(c,540,620,620,170,(-150,190),'¡Sin rencores!',pop(u,.15),92);label(c,'NADIE SE ENFADA',540,300,pop(u,.1),104,INK,WHITE,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('2F8F5B'),hx('A9E8BE'));floor(c,hx('1B5E3A'));rr(c,110,470,860,470,30,INK,15);rr(c,140,500,385,410,18,hx('3A3550'),0);rr(c,555,500,385,410,18,hx('3A3550'),0)
        v=t>2.2;text(c,'LO QUE SÉ',332,560,68,WHITE,maxw=350);text(c,'LO QUE HAGO',747,560,68,WHITE,maxw=350)
        text(c,'312',332,740,190,GREY if v else YEL);text(c,'0' if t<1.7 else '1',747,740,230*(1+.25*max(0,1-abs(t-1.8)*5)),RED if t<1.7 else hx('7CF09A'))
        if t>2.9:line(c,[(170,860),(170+330*ease(t,2.9,.3),860-240*ease(t,2.9,.3))],26,RED)
        rup(c,540,G+60,t,.92,L=(-90,-40) ,R=(150,-250) if t>1.5 else (95,-30),bR=50,eyes='open',mouth='line' if t<1.7 else 'grin',look=(.5,-.9));label(c,'4. CUENTA LO QUE HACES',540,275,pop(t,.1),84,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('E87F5A'),hx('FFD7B0'));dots(c,hx('EE9470'));rr(c,150,420,780,900,12,hx('FFFDF2'),14);[line(c,[(190,620+i*110),(890,620+i*110)],5,hx('A9C9EE')) for i in range(6)];rr(c,460,390,160,70,12,YEL,11)
        text(c,'DÍAS CUMPLIDOS',540,540,76,INK);n=min(9,4+max(0,(u-.2)/.42));px,py=0,0
        for i in range(10):
            q=cl(n-i);row=i//5;j=i%5;x=270+j*115;y=700+row*310
            if q<=0:break
            a,b=((x,y),(x+8*((i*7)%3-1),y+210)) if j<4 else ((240,y+190),(660,y+20))
            e=(lerp(a[0],b[0],q),lerp(a[1],b[1],q));line(c,[a,e],26,RED if i>3 else hx('3C66D0'));px,py=e
        with at(c,px,py,1,.5+.05*sin(t*20)):
            _poly(c,[(0,0),(-34,-80),(34,-80)],hx('F2D0A0'),10);_poly(c,[(0,0),(-12,-28),(12,-28)],INK,0);rr(c,-34,-430,68,350,6,YEL,11);el(c,20,-180,64,56,SK,11);limb(c,(60,-180),(420,60),20,92,JK)
        label(c,'UNA RAYA AL DÍA',540,260,pop(u,.1),108,INK,YEL,-.03)
def flexion(c,x,y,k,t,d,grito,**h):
    """d: 0 arriba, 1 abajo"""
    with at(c,x,y,k):
        sx,sy=170,-250+150*d;hpx,hpy=-120,-170+75*d
        limb(c,(hpx,hpy),(-420,-40),-6,40,JD);rr(c,-470,-70,44,84,18,hx('3A2A2A'),9)
        limb(c,(sx-30,sy+20),(sx-10,-8),60*d,34,JK);rr(c,sx-40,-26,84,34,16,SK,9)
        for w,cc in((190,INK),(170,JK)):line(c,[(hpx+20,hpy-5),(sx-20,sy-5)],w*.9,cc)
        line(c,[(hpx-10,hpy-50),(sx-30,sy-50)],13,YEL);etiqueta(c,sx-90,sy+55,.6,t)
        limb(c,(sx+10,sy+20),(sx+60,-8),60*d,34,JK);rr(c,sx+30,-26,84,34,16,SK,9)
        rhead(c,sx+130,sy-70,t,.85,.12+.05*sin(t*40)*grito,**h)
def s12(c,t,s):
    if t<s[1]:
        m=t>2.25;bg(c,hx('E5402F') if m else hx('58B8E8'),hx('FFB05C') if m else hx('D6F2FF'));rays(c,760,900,YEL if m else WHITE,t*(5 if m else 1),18,.2,.4);floor(c,hx('8C2430') if m else hx('2C6E96'),1300)
        j=12*sin(t*50) if m and t>2.5 else 0
        rr(c,40+j,1330,1000,60,24,hx('F2C84B'),11)
        d=sin(cl((t-.55)/1.3)*pi) if not m else lerp(1,.0,ease(t,3.1,.6))+.05*sin(t*45)
        flexion(c,530+j,1345,1.05,t,cl(d),1 if m else 0,eyes='angry' if m else 'open',mouth='talk' if m else 'line',look=(.6,.3),sweat=True,skin=hx('F08A72') if m else SK)
        if m:
            bubble(c,560+j,560,780*(1+.03*sin(t*30)),210,(210,190),'¡¡AAAAAAARGH!!',pop(t,2.45,.2),100,YEL,RED,-.03)
        label(c,'FLEXIONES: '+('1' if t<2.25 else '2'),540,250,pop(t,.1),116,INK,WHITE,-.02)
    else:
        u=t-s[1];bg(c,hx('FFC928'),hx('FFF0B0'));rays(c,540,850,WHITE,t,al=.4);floor(c,hx('D1962A'));rup(c,420,G,t,1.3,L=(-165,-265),R=(165,-265+10*sin(t*12)),bL=-70,bR=70,eyes='happy',mouth='grin',sweat=True)
        with at(c,880,820,pop(u,.15),.08*sin(t*6)):text(c,'3',0,0,420,RED,18)
        label(c,'AL DÍA SIGUIENTE',540,250,pop(u,.02,.25),104,INK,WHITE,-.02)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('A7C957'),hx('EEF7C2'));floor(c,hx('5F8030'))
        for i in range(6):
            q=(t*.45+i/6)%1;x=150+i*110+20*sin(i);y=1150-q*720;c.new_path();c.move_to(x,y+140);c.curve_to(x+60,y+90,x-60,y+50,x,y);fs(c,None,26,(.38,.55,.1,.75*(1-q)))
        rup(c,380,G,t,1.28,tag='s',L=(-112,-30),R=(112,-30),bL=80,bR=-80,eyes='closed',mouth='grin',hr=-.06,hy=-8,shirt=hx('3A5FBE'))
        [el(c,x,y,a,b,(.35,.3,.12,.45),0) for x,y,a,b in((330,1140,30,16),(440,1170,24,13),(345,1030,18,12))]
        for i in range(3):a=t*5+i*2;x,y=380+230*cos(a),760+150*sin(a*1.3);[el(c,x+e*12,y-12,14,9,(1,1,1,.85),4) for e in(-1,1)];el(c,x,y,14,11,INK,0)
        r=-1.35*ease(t,1.2,.5)
        with at(c,830,1380,1,0):
            _poly(c,[(-90,-150),(90,-150),(66,0),(-66,0)],hx('D9653B'),12)
            w=ease(t,.9,.9)
            for e,b in((-1,1),(0,1.25),(1,1)):curve(c,(0,-150),(e*40,-300*b),(e*70+120*w,-340*b+250*w),22,hx('4C9A3E') if w<.6 else hx('9A9A3E'),8);el(c,e*70+120*w,-340*b+250*w,36,30,hx('F58AB0') if w<.6 else hx('B08A7A'),9)
            for e in(-1,1):X_(c,e*30,-95,10,1 if w>.7 else 0,9);el(c,e*30,-95,10,None,INK,0) if w<=.7 else None
            c.new_path();c.arc(0,-45,16,1.15*pi,1.85*pi);fs(c,None,7)
        label(c,'HUELE A CONSTANCIA',540,270,pop(t,.35),90,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('7A5AE0'),hx('D8C8FF'));rays(c,700,800,WHITE,t,al=.2);floor(c,hx('43309A'),1480)
        rup(c,330,1960,t,2.3,tag=False,L=(-95,-20),R=(95,-10),eyes='happy',mouth='grin',shirt=hx('3A5FBE'));etiqueta(c,800,540,2.9*max(.3,pop(u,0,.3)),t,True,'¿NUEVO?');el(c,770,950,34,20,(.35,.3,.12,.5),0);el(c,850,790,22,15,(.35,.3,.12,.5),0);label(c,'SIGUE AHÍ',540,270,pop(u,.3),130,RED,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        v=t>=1.0;bg(c,hx('43307F'),hx('A678D8'));rays(c,700,780,YEL,t,16,.25,.25 if v else .08);floor(c,hx('2A1C57'))
        pedestal(c,t,720,G-20,0 if v else 1)
        if v:
            k=pop(t,1.0);q=t-1.0
            with at(c,720,760+6*sin(t*4),k,.03*sin(t*3)):
                rr(c,-270,-230,540,430,30,WHITE,14);text(c,'HAZ',0,-150,104,INK);text(c,'1 COSA',0,-20,160,RED);text(c,'AHORA',0,120,110,INK)
            if q<.8:
                with at(c,720+900*q,800-900*q+700*q*q,1,q*3):_poly(c,[(-150,100),(-90,-130),(60,-160),(160,70),(40,30)],hx('C93B6E'),12)
            for i in range(5):spark(c,[440,1000,500,980,720][i],[560,520,1010,1010,480][i],40*abs(sin(t*5+i)),YEL)
        rup(c,245,G,t,1.0,tag='s',L=(-90,-30),R=(150,-230) if v else (190,-190),bR=40,eyes='happy' if v else 'open',mouth='talk',look=(.9,-.3));label(c,'TU PRUEBA',540,250,pop(t,.1),140,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('FF7A3D'),hx('FFD98A'));rays(c,540,900,WHITE,t,al=.25);floor(c,hx('C4431F'))
        rup(c,540,1560,t,1.5,tag='s',L=(-110,-30),R=(95,-150),bL=40,bR=50,eyes='open',mouth='talk' if u<3 else 'smile');z=1+.06*sin(t*7);x,y=540+1.5*95,1560-1.5*300
        with at(c,x,y,1.5*z):rr(c,-40,-38,80,76,30,SK,9);el(c,0,-8,27,None,SK,9);el(c,0,-8,12,None,hx('FFDCC8'),0)
        label(c,'¿Y TÚ?',540,280,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04)
        k1,k2=pop(u,.9),pop(u,2.0)
        if k1>0:
            with at(c,190,1180,k1,-.05):rr(c,-150,-105,300,210,24,WHITE,12);text(c,'LO SABES',0,-52,60,INK);tick(c,0,38,34,1,34)
        if k2>0:
            with at(c,890,1180,k2,.05):rr(c,-150,-105,300,210,24,WHITE,12);text(c,'¿LO HACES?',0,-52,54,INK);text(c,'?',0,38,110,RED)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
