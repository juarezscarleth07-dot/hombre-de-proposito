from kit import *
import kit
from esc import floor,G
KEY=set('medianoche comprando pelador piñas piña aurelio comprar feliz acuerda repartidor taza linternas remo barca ilusión caja impulso vendedor prisa mañana desinfla primero espera día lista risa segundo guardar compres tercero difícil dedos tarjeta ganas cuarto cuesta cansado aburrido caminar amigo casco gatos gato tachado preocupado café regaló mandas botón tú usado'.split())
SH=hx('FFE27A');HR=hx('C4512B');SK=hx('F8CBA6');LUN=hx('3D4FA8');CART=hx('D9A05B');CART2=hx('B97E3E');PIN=hx('F7B52C');HOJ=hx('3FA45B');UNI=hx('2F9E8F');BTN=hx('F0394B');WOOD=hx('9A5A30')
_poly=kit.poly;_head=kit.head
# Aurelio: pelo rojizo, pecas, pijama amarillo con lunas azules y antifaz rosa en la frente
def luna(c,x,y,r):
    c.new_path();c.arc(x,y,r,.6,2*pi-.6);c.curve_to(x-r*.1,y-r*.4,x-r*.1,y+r*.4,x+r*cos(.6),y+r*sin(.6));c.close_path();fs(c,LUN,0)
def _pij(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        for x,y in((-58,-140),(58,-120),(-62,-50),(62,-30),(-44,-95),(44,-170)):luna(c,x,y,14)
        line(c,[(0,-190),(0,8)],7)
        for y in(-140,-85,-30):el(c,0,y,9,None,LUN,5)
        for e in(-1,1):_poly(c,[(0,-180),(e*52,-216),(e*62,-168)],WHITE,8)
        return
    _poly(c,p,f,lw,st,close)
def aur(c,x,y,t,k=1,mask=True,**h):
    def hd(c,x,y,t,k=1,r=0,**q):
        _head(c,x,y,t,k=k,r=r,**q)
        with at(c,x,y,k,r):
            for a,b in((-84,34),(-66,48),(-92,54),(84,34),(66,48),(92,54)):el(c,a,b,5,None,hx('D07A4A'),0)
            if mask:
                line(c,[(-122,-86),(122,-86)],16);rr(c,-88,-124,176,58,28,hx('F06AA0'),9)
                for e in(-1,1):c.new_path();c.arc(e*42,-102,17,.15*pi,.85*pi);fs(c,None,7)
    kit.poly=_pij;kit.head=hd
    try:guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('F2C94A'),skin=SK,hair=HR,style='tuft'),**h})
    finally:kit.poly=_poly;kit.head=_head
def rep(c,x,y,t,k=1,**h):
    """repartidor: gorra roja, bigote, uniforme verde azulado"""
    guy(c,x,y,t,k,**{**dict(shirt=UNI,pants=hx('24546B'),skin=hx('A86B43'),hair=hx('231A1C'),style='cap',must=True,tie=False),**h})
def caja(c,x,y,w,h,r=0,k=1,cara=None,t=0,lazo=False,abierta=False,tx=None):
    """caja de carton; (x,y)=centro de la base"""
    if k<=0:return
    with at(c,x,y,k,r):
        if abierta:
            poly(c,[(-w/2,-h),(-w*.72,-h-h*.3),(-w*.3,-h-h*.34),(0,-h)],CART2);poly(c,[(w/2,-h),(w*.72,-h-h*.3),(w*.3,-h-h*.34),(0,-h)],CART2)
        rr(c,-w/2,-h,w,h,10,CART)
        if not abierta:rr(c,-w*.09,-h,w*.18,h*.34,3,hx('F3DDAE'),6)
        if tx:text(c,tx,0,-h*.38,h*.28,INK,maxw=w*.85)
        if cara:
            for e in(-1,1):el(c,e*w*.16,-h*.45,w*.075,w*.09,WHITE,6);el(c,e*w*.16+w*.02*sin(t*3),-h*.45,w*.032,None,INK,0)
            c.new_path();c.arc(0,-h*.28 if cara=='s' else -h*.12,w*.1,*((.1*pi,.9*pi) if cara=='s' else (1.15*pi,1.85*pi)));fs(c,None,7)
def pina(c,x,y,k,t,cara='enfado',look=(0,0),r=0):
    with at(c,x,y,k,r):
        for a in(-.9,-.5,.5,.9,-.22,.22,0):
            with at(c,0,-190,1,a+.04*sin(t*4+a*5)):c.new_path();c.move_to(-34,10);c.curve_to(-50,-80,-20,-140,0,-190);c.curve_to(20,-140,50,-80,34,10);c.close_path();fs(c,HOJ if abs(a)>.3 else hx('57C072'),9)
        c.new_path();c.save();c.scale(170,215);c.arc(0,0,1,0,2*pi);c.restore();c.save();c.clip_preserve();c.set_source_rgba(*PIN);c.paint()
        for i in range(-6,7):line(c,[(i*62-230,-230),(i*62+230,230)],7,hx('D98A1A'));line(c,[(i*62+230,-230),(i*62-230,230)],7,hx('D98A1A'))
        c.restore();el(c,0,0,170,215,None,13)
        if not cara:return
        w=cara=='susto'
        for e in(-1,1):
            el(c,e*58,-30,40 if not w else 50,46 if not w else 60,WHITE,9);el(c,e*58+look[0]*16,-26+look[1]*16,16 if not w else 11,None,INK,0)
            if cara=='enfado':line(c,[(e*18,-68),(e*104,-104)],18)
            if cara=='llora':
                line(c,[(e*18,-104),(e*104,-76)],16)
                for i in range(3):q=(t*1.3+i/3+(.15 if e>0 else 0))%1;el(c,e*(78+60*q),20+170*q,15,20,hx('6EC8F5'),6)
        c.new_path()
        if cara in('enfado','llora'):c.arc(0,112,42,1.15*pi,1.85*pi);fs(c,None,12)
        elif w:el(c,0,90,26,34,hx('7A1F2B'),10)
        else:c.arc(0,50,54,.12*pi,.88*pi);fs(c,None,12)
def pelador(c,x,y,k,r=0,sp=0,lazo=False):
    """tubo con espiral cortante y mango en T"""
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-22,-150,44,260,14,hx('DDE6F0'));rr(c,-130,-200,260,62,30,BTN,11)
        for i in range(4):
            yy=-60+i*44;q=.5+.5*cos(sp+i);el(c,0,yy,86,17,hx('B9C6D6'),8);el(c,-50+100*q,yy-4,14,5,WHITE,0)
        poly(c,[(-70,110),(70,110),(52,142),(30,116),(8,146),(-14,116),(-36,144),(-56,116)],hx('DDE6F0'),8)
        if lazo:
            for e in(-1,1):c.new_path();c.move_to(0,-215);c.curve_to(e*50,-300,e*130,-270,e*110,-215);c.curve_to(e*120,-170,e*50,-170,0,-215);c.close_path();fs(c,hx('F06AA0'),9)
            el(c,0,-215,22,None,hx('F06AA0'),8)
def boton(c,x,y,w,h,s,k=1,f=BTN,down=0):
    with at(c,x,y,k):rr(c,-w/2,-h/2+14,w,h,h*.4,hx('9E1628'));rr(c,-w/2,-h/2+14*down,w,h,h*.4,f);text(c,s,0,14*down,h*.56,WHITE,maxw=w-40)
def mano(c,x,y,k,r=0,col=SK):
    """mano con el indice; (x,y)=punta del dedo"""
    with at(c,x,y,k,r):
        rr(c,-10,170,190,420,40,SH);rr(c,-30,100,220,170,70,col);rr(c,-36,-10,72,210,36,col);rr(c,-24,0,46,42,18,tuple(min(1,v*1.08) for v in col),5)
        for i in range(3):rr(c,38+i*50,92,56,90,26,col,9)
def tienda(c,t,sp=0,on=False,x0=0):
    bg(c,WHITE,hx('FFF1D6'));rr(c,-300,-600,600,170,0,hx('F06AA0'),0);text(c,'¡SOLO HOY!',0,-500,96,WHITE,maxw=520)
def remo(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):line(c,[(0,-330),(0,170)],36);line(c,[(0,-330),(0,170)],18,hx('C9935A'));line(c,[(-34,-330),(34,-330)],34);line(c,[(-34,-330),(34,-330)],16,hx('C9935A'));rr(c,-52,140,104,210,46,RED);line(c,[(-48,235),(48,235)],16,WHITE)
def lint(c,x,y,k,r,t,on=True,seed=0):
    if k<=0:return
    with at(c,x,y,k,r):
        if on:poly(c,[(-40,-120),(40,-120),(170,-520),(-170,-520)],(1,.95,.55,.45),0)
        rr(c,-34,-60,68,190,16,[RED,TEAL,ORG][seed%3]);poly(c,[(-34,-60),(34,-60),(58,-128),(-58,-128)],GREY)
        for e in(-1,1):el(c,e*15,10,13,16,WHITE,5);el(c,e*15,10,5,None,INK,0)
        c.new_path();c.arc(0,42,12,.1*pi,.9*pi);fs(c,None,5)
def carpa(c,x,y,k,t,col=hx('57B85A')):
    if k<=0:return
    with at(c,x,y,k,0):poly(c,[(-300,0),(-60,-330),(300,0)],col,13);poly(c,[(-190,0),(-60,-330),(60,0)],hx('2F6E3A'),11);poly(c,[(-190,0),(-60,-330),(-100,0)],hx('8BE08E'),9)
def taza(c,x,y,k,s,t=0,f=WHITE):
    with at(c,x,y,k):
        c.new_path();c.arc(118,-100,48,-pi/2,pi/2);fs(c,None,34);c.new_path();c.arc(118,-100,48,-pi/2,pi/2);fs(c,None,14,f)
        rr(c,-120,-200,240,200,28,f,12);text(c,s,0,-96,60,RED,maxw=210)
        for i in range(3):q=(t*.6+i/3)%1;a=-50+i*50;c.new_path();c.move_to(a,-215-q*110);c.curve_to(a+24,-235-q*110,a-24,-265-q*110,a,-290-q*110);fs(c,None,10,(1,1,1,1-q))
def cama(c,y,col=hx('8C5BD6')):
    rr(c,60,y-330,110,440,30,WOOD);rr(c,120,y-130,900,240,50,WHITE);rr(c,150,y-190,300,120,50,CREAM)
def manta(c,x,y,w,h,col=hx('8C5BD6')):
    rr(c,x,y,w,h,60,col);rr(c,x,y,w,64,32,hx('C9AEF5'))
def reloj(c,x,y,k,s,t):
    with at(c,x,y,k):rr(c,-150,-70,300,140,30,hx('2A2733'),12);text(c,s,0,0,98,hx('FF5A4D') if (t*2)%1<.75 else hx('B03A33'))
def hoja(c,x,y,w,h,r=0,k=1,tit='LISTA'):
    c.save();c.translate(x,y);c.rotate(r);c.scale(max(k,.001),max(k,.001));rr(c,-w/2+14,-h/2+16,w,h,20,(0,0,0,.25),0);rr(c,-w/2,-h/2,w,h,20,hx('FFFDF6'),12)
    for i in range(6):el(c,-w/2+w*(i+.5)/6,-h/2,16,26,GREY,8)
    text(c,tit,0,-h/2+95,84,BTN,maxw=w-60)
def gato(c,x,y,k,t,casco=True,look=(0,0),flip=1,walk=False):
    F=hx('6F7788')
    with at(c,x,y,k*flip,0,k):
        curve(c,(-110,-60),(-230,-90),(-210,-230+30*sin(t*5)),30,F,9)
        for i,e in enumerate((-95,-35,45,100)):rr(c,e-26+(18*sin(t*14+i*2) if walk else 0),-60,52,64,20,F)
        c.new_path();c.move_to(-120,-40);c.curve_to(-140,-240,120,-240,125,-40);c.close_path();fs(c,F)
        with at(c,60,-300,1,.04*sin(t*3)):
            for e in(-1,1):poly(c,[(e*130,-60),(e*120,-190),(e*30,-130)],F)
            el(c,0,0,160,130,F)
            for e in(-1,1):el(c,e*62,-8,40,34,hx('F4F27A'),8);el(c,e*62+look[0]*16,-8,9,26,INK,0);line(c,[(e*20,-52),(e*110,-44)],16);[line(c,[(e*70,46+j*16),(e*165,36+j*26)],6) for j in(0,1)]
            poly(c,[(-16,36),(16,36),(0,54)],hx('F08AA0'),6);c.new_path();c.arc(0,96,26,1.15*pi,1.85*pi);fs(c,None,9)
            if casco:
                c.new_path();c.move_to(-172,-40);c.curve_to(-180,-250,180,-250,172,-40);c.close_path();fs(c,BTN,13);rr(c,-180,-64,360,34,16,WHITE,9);poly(c,[(-30,-196),(30,-196),(22,-66),(-22,-66)],YEL,8);line(c,[(-160,-30),(-90,110),(90,110),(160,-30)],12) if 0 else None
def noche(c,a='3A2F7A',b='7A5BC0'):
    bg(c,hx(a),hx(b))
    for i in range(14):spark(c,(i*397+60)%1080,(i*i*97+i*53)%640+130,8+(i%3)*4,WHITE,0)
def confeti(c,t,n=34,v=700):
    for i in range(n):
        x=(i*197)%1080;y=((i*331)%1500+t*v)%1560
        with at(c,x+20*sin(t*6+i),y,1,t*5+i):rr(c,-13,-8,26,16,4,[RED,YEL,GRN,TEAL,hx('F06AA0')][i%5],0)
def s1(c,t,s):
    if t<1.0:
        noche(c);el(c,840,900,520,None,(.75,.95,1,.22),0)
        aur(c,370,1800,t,2.0,legs='none',L=(-60,20),R=(150,-110),bR=30,eyes='wide',mouth='o',look=(.95,.25))
        phone(c,840,960+8*sin(t*20),380,700,1,.08,WHITE,lambda:(rr(c,-300,-500,600,300,0,hx('F06AA0'),0),text(c,'¡SOLO HOY!',0,-250,62,WHITE),pelador(c,0,20,.95,.15*sin(t*8),t*12),boton(c,0,250,290,92,'COMPRAR',1+.06*sin(t*16))))
        for i in range(6):spark(c,840+290*cos(i*1.05+t*3),950+430*sin(i*1.05+t*3),24,YEL)
        manta(c,-60,1400,1200,700);reloj(c,240,1360,1,'00:00',t);label(c,'¿PELADOR DE PIÑAS?',540,215,1,100,YEL,INK,-.03)
    elif t<2.2:
        u=t-1.0;bg(c,hx('F06AA0'),hx('FFC2D8'));rays(c,540,720,WHITE,t,16,.8,.4);pelador(c,540,820,2.0+.1*sin(t*14),.25*sin(t*6),t*14)
        boton(c,540,1290,760,190,'COMPRAR',1+.03*sin(t*16));mano(c,640-20*sin(t*8),lerp(1720,1350,ease(u,.1,.9)),1.05,-.12)
        label(c,'¡SOLO HOY!',540,215,1+.04*sin(t*18),130,INK,YEL,-.04)
    elif t<s[1]:
        u=t-2.2;bg(c,hx('FFB02E'),hx('FFE79A'));rays(c,540,850,WHITE,t,14,.5,.4)
        aur(c,540,1760,t,1.9,legs='none',L=(-215,-330),R=(215,-330),bL=-40,bR=40,eyes='happy',mouth='grin',hr=.08*sin(t*14));manta(c,-60,1400,1200,700);confeti(c,t)
        label(c,'¡COMPRADO!',540,240,pop(u,0,.2),140,GRN,WHITE,-.04)
    elif t<s[1]+1.15:
        u=t-s[1];bg(c,hx('2FB49A'),hx('BFF2E2'));rays(c,760,900,WHITE,t,al=.2)
        aur(c,290,1600,t,1.45,legs='none',L=(-60,-60),R=(110,-150),bR=60,eyes='half',mouth='wavy',look=(.9,.1),hr=-.12);floor(c,hx('1B7768'),1330)
        pina(c,780,980,1.35*pop(u,-.12,.3),t,'enfado',(-.9,0),.04*sin(t*10));label(c,'¡PUAJ!',300,280,pop(u,.1),130,BTN,WHITE,-.06)
    else:
        u=t-s[1]-1.15;bg(c,hx('4A6FD0'),hx('B9CCFF'));pina(c,540,960,1.75,t,'llora',(0,-.6),.03*sin(t*22));label(c,'¿Y ENTONCES?',540,250,pop(u,0,.2),124,INK,WHITE,-.03)
def s2(c,t,s):
    if t<s[1]:
        noche(c,'2B2A6B','5D4FB0');el(c,860,420,90,None,hx('FFF1B8'));floor(c,hx('241F55'))
        q=t<1.0;cama(c,1240);aur(c,520,1440,t,1.15,legs='none',eyes='open' if q else 'happy',mouth='smile',look=(.5,.8),L=(-20,-120),R=(70,-120),bL=50,bR=-50,hr=0 if q else .12)
        phone(c,560,1160,150,250,1,.1,WHITE,lambda:boton(c,0,10,120,70,'COMPRAR' if t<.75 else '¡YA!',1,BTN if t<.75 else GRN,1 if .55<t<.75 else 0))
        manta(c,330,1200,680,190)
        if not q:
            for i in range(3):p=((t)*.6+i/3)%1;text(c,'z',700+p*200,860-p*330,70+p*80,WHITE,8)
        label(c,'CLIC',540,240,pop(t,.55,.2),150,BTN,WHITE,-.05)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('FFD66B'),hx('FFF4CF'));rr(c,640,330,360,380,16,hx('9BDDF7'),14);el(c,820,520,90,None,YEL);line(c,[(820,330),(820,710)],12);floor(c,hx('D49B3A'));cama(c,1240)
        aur(c,520,1440,t,1.25,legs='none',eyes='open',mouth='line',look=(.7*sin(t*4),-.6),L=(-130,-60),R=(118,-300+12*sin(t*16)),bR=50,hr=.08);manta(c,300,1220,700,190)
        for i in range(3):text(c,'?',250+i*110,560-60*(i==1),130*max(.01,pop(u,.15+i*.15)),BTN,10)
        label(c,'¿YO? ¿COMPRAR?',540,230,pop(u,.5),108,INK,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('46B4E6'),hx('CDEFFF'));rays(c,540,900,WHITE,t,al=.25);floor(c,hx('2C7FA8'));rep(c,360,G,t,1.3,L=(-110,-60),R=(120,-60),eyes='happy',mouth='grin')
        for i,(w,r) in enumerate(((330,0),(270,.04),(220,-.05),(170,.06))):caja(c,790+6*sin(t*9)*i,G-i*205,w,205,r*(1+sin(t*9)),pop(u,-.2+i*.1,.2))
        label(c,'¡DING DONG!',540,230,pop(u,.05,.2),130,YEL,INK,-.03)
def s3(c,t,s):
    if t<s[1]:
        d=int(t/.4);bg(c,[hx('FF9F6B'),hx('7FD0A0'),hx('9FA8F5'),hx('FFD25E')][d%4],WHITE);floor(c,hx('8A5A44'));rr(c,300,480,480,920,20,hx('5C3A2A'),14);rr(c,350,530,380,870,10,hx('CDEFFF'),10)
        rep(c,540,G,t,1.15,L=(-70,-150),R=(70,-150),bL=40,bR=-40,eyes='happy' if d%2 else 'open',mouth='grin',hr=.08*(-1)**d);caja(c,540,1240,230,170,.05*(-1)**d)
        for i in range(d+1):caja(c,[150,930,160,920][i],G-(i//2)*180,240,180,.04*(-1)**i)
        label(c,['LUNES','MARTES','MIÉRCOLES','JUEVES'][min(3,d)],540,280,pop(t,d*.4-.12,.2),140,BTN,WHITE,-.04)
    else:
        u=t-s[1];bg(c,hx('F5C16C'),hx('FFF0CC'));dots(c,hx('F7CC82'));floor(c,hx('A86A2E'));rr(c,40,1330,1000,70,14,WOOD);rep(c,300,1500,t,1.2,legs='none',L=(-60,-150),R=(110,-190),eyes='closed',mouth='smile',hr=.05*sin(t*4))
        rr(c,40,1330,1000,70,14,WOOD);taza(c,720,1330,2.3*pop(u,-.05,.3),'REPARTIDOR',t);label(c,'¡SU PROPIA TAZA!',540,240,pop(u,.35),108,INK,YEL,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('7CC7C0'),hx('D8F5EF'));floor(c,hx('3F8580'));rr(c,130,420,820,970,20,hx('5C3420'),16)
        for e in(-1,1):poly(c,[(540+e*410,425),(540+e*520,360),(540+e*520,1450),(540+e*410,1385)],WOOD,13)
        line(c,[(140,860),(940,860)],22);line(c,[(140,860),(940,860)],8,WOOD)
        for i in range(3):lint(c,320+i*220,720,1.0*pop(t,.7+i*.2,.25),.25*sin(t*5+i*2),t,True,i)
        carpa(c,540,1370,1.12*pop(t,2.0,.3)*(1+.02*sin(t*20)),t)
        q=cl((t-3.35)/.4)
        if q>0:
            remo(c,lerp(760,620,q),lerp(700,950,q),1.35,lerp(.1,-.7,q*q))
        lb=0 if t<2 else 1 if t<3.3 else 2;label(c,['3 LINTERNAS','1 TIENDA DE CAMPAÑA','1 REMO'][lb],540,230,pop(t,[.6,2.0,3.35][lb],.25),[124,92,150][lb],[YEL,GRN,RED][lb],[INK,WHITE,WHITE][lb],-.03)
    else:
        u=t-s[1];bg(c,hx('FFB38A'),hx('FFE8D2'));floor(c,hx('C46A4A'));el(c,540,1400,470,60,hx('E98A9A'));a=.5*sin(t*5)*(u<.9)
        aur(c,500,1430,t,1.2,legs='none',L=(40,-150),R=(130,-150),bL=30,eyes='wide' if u<.9 else 'half',mouth='talk' if u<.9 else 'wavy',look=(.8,0) if u<.9 else (0,.1));remo(c,720,1130,1.1,-.35+a)
        caja(c,500,1430,620,250,.02*sin(t*5),tx='BARCA');label(c,'NO TIENE BARCA',540,240,pop(u,.55),112,INK,WHITE,-.03)
        for i in range(2):text(c,['¡chof!','¡chof!'][i],200+i*640,1000-40*i,70,WHITE,9) if (u*3+i)%2<1 and u<.9 else None
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('8E6BE0'),hx('D9C8FF'));floor(c,hx('4F3596'));aur(c,540,G,t,1.15,eyes='wide',mouth='line',look=(0,-1),R=(118,-290),bR=50)
        for i,(x,y) in enumerate(((-190,-160),(-110,-270),(30,-290),(150,-210),(130,-80),(20,0),(20,150))):caja(c,540+x*.85,340+y*.8+130,98,90,.1*sin(t*8+i),pop(t,-.1+i*.05,.2))
    else:
        u=t-s[1]
        if u<1.35:
            bg(c,hx('F2743B'),hx('FFD28A'));rays(c,540,900,WHITE,t,al=.2);caja(c,540,1330,560,430,.03*sin(t*8),pop(u,-.1,.25),'t',t);X_(c,540,1110,220,pop(u,.5,.25),90);label(c,'NO SON LAS COSAS',540,270,pop(u,.1,.25),104,INK,WHITE,-.03)
        else:
            v=u-1.35;bg(c,hx('3B2C86'),hx('B46BD8'));rays(c,540,900,YEL,t,18,.5,.25);el(c,540,960,340,None,(1,.9,.5,.35),0)
            with at(c,540,980,pop(v,-.1,.3),.04*sin(t*5)):
                rr(c,-230,-260,460,600,90,(.85,.97,1,.45),15);rr(c,-190,-340,380,90,20,BTN,13);spark(c,0,-20+14*sin(t*6),150+12*sin(t*9),YEL,12)
                for e in(-1,1):el(c,e*30,-25,11,15,INK,0)
                c.new_path();c.arc(0,5,24,.1*pi,.9*pi);fs(c,None,8);rr(c,-200,170,400,110,16,WHITE,10);text(c,'ILUSIÓN',0,225,86,BTN,maxw=360)
            for i in range(8):spark(c,540+390*cos(i*.8+t),960+430*sin(i*.8+t),26*abs(sin(t*4+i))+3,YEL)
            label(c,'UN RATITO',540,260,pop(v,.15),124,YEL,INK,-.03)
def barra(c,x,y,h,q,t):
    rr(c,x-60,y-h,120,h,50,WHITE,14);c.save();rr(c,x-46,y-h+14,92,h-28,40,None,0);c.clip();c.new_path();c.rectangle(x-60,y-h*q,120,h*q+20);c.set_source_rgba(*(hx('FFC928') if q>.3 else GREY));c.fill();c.restore()
def s6(c,t,s):
    m=t>=s[1]+.75;q=1 if not m else max(.03,1-(t-s[1]-.75)*2)
    bg(c,hx('FF9BC0') if not m else hx('8C96A8'),hx('FFE3EE') if not m else hx('CDD3DE'));floor(c,hx('C4507E') if not m else hx('5B6476'))
    if not m:
        j=abs(sin(t*9))*50;rays(c,430,900,WHITE,t,al=.25);aur(c,430,G-j,t,1.2,L=(-40,-120),R=(80,-120),bL=60,bR=-60,eyes='happy',mouth='grin');caja(c,455,G-1.2*165-j,250,210,.06*sin(t*12))
    else:
        u=t-s[1]-.75;aur(c,330,G,t,1.15,L=(-100,-30),R=(100,-30),eyes='half',mouth='line',look=(.7,.5));caja(c,680,G,300,230,abierta=True);pelador(c,680,G-300,.75,.35)
        for i in range(4):v=(u*.9+i/4)%1;cloud(c,680+(i-1.5)*90,1060-v*260,.18+.2*v,(1,1,1,.7),0)
    barra(c,940,1250,640,q*(1+.02*sin(t*20)) if not m else q,t);label(c,'ILUSIÓN AL 100 %' if not m else 'ILUSIÓN: 0 %',540,250,1 if not m else pop(t,s[1]+.75,.25),104,YEL if not m else INK,INK if not m else WHITE,-.03)
def vend(c,x,y,t,k,ky=None,r=0,mouth='talk',eyes='wide'):
    with at(c,x,y,k,r,ky):
        guy(c,0,0,t,1,L=(-160,-190+50*sin(t*23)),R=(165,-210+50*sin(t*19)),bL=-30,bR=30,shirt=hx('E0459B'),pants=hx('4A2A6B'),skin=hx('F2C08E'),hair=hx('3A2230'),style='flat',must=True,eyes=eyes,mouth=mouth,legs='walk',spd=16)
        el(c,0,-618,150,28,hx('4A2A6B'),10);rr(c,-88,-760,176,145,16,hx('4A2A6B'),11);line(c,[(-84,-645),(84,-645)],20,YEL)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('F4D03A'),hx('FFF3B5'));rays(c,540,900,ORG,t,18,1.2,.3);floor(c,hx('C98A1A'));vend(c,540+60*sin(t*7),G,t,1.1)
        for i,(x,y,q) in enumerate(((215,560,'¡YA!'),(865,560,'¡CORRE!'),(200,960,'¡ÚLTIMO!'),(880,980,'¡YA, YA!'))):bubble(c,x,y+8*sin(t*12+i),300,140,(110 if i%2==0 else -110,110),q,pop(t,.1+i*.45,.25),68,[WHITE,hx('9AF0C0')][i%2])
        label(c,'EL IMPULSO',540,230,pop(t,-.1),128,BTN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('5BC0BE'),hx('D5F5F0'));floor(c,hx('2C7F7C'));aur(c,280,G,t,1.15,L=(-110,-40),R=(190,-190),bR=20,eyes='half',mouth='smile' if u>1.6 else 'talk',look=(.9,0))
        bubble(c,400,470,640,190,(-90,200),'Vuelve mañana',pop(u,.35,.25),84)
        d=cl((u-1.6)/1.3)
        if d<=0:vend(c,790,G,t,.85,eyes='wide',mouth='o' if u>.8 else 'talk')
        else:
            for i in range(5):el(c,790+110*d+50*cos(i*2+t*20),G-150+40*sin(i*3+t*20),18,None,(1,1,1,.8),5)
            vend(c,790+20*sin(t*30)*(1-d),G,t*.3,.85*(1+.25*d),.85*(1-.86*d),.0,'wavy','half');text(c,'pffffff...',790,760,80,WHITE,9)
def s8(c,t,s):
    if t<s[1]:
        a=t*2.1-2.2;dia=cos(a+pi)>0 if 0 else sin(a)>-.05
        n=.5+.5*sin(a);mix=lambda p,q:tuple(lerp(p[i],q[i],cl(n)) for i in range(3));bg(c,mix(hx('2C2A6E'),hx('6CC8F2')),mix(hx('6A55B5'),hx('E2F7FF')))
        for e,cc in((0,YEL),(pi,hx('FFF1B8'))):
            x,y=540-430*cos(a+e),1000-470*sin(a+e)
            if e==0:rays(c,x,y,YEL,t,10,.3,.12) if y<1100 else None
            el(c,x,y,95,None,cc)
            if e:el(c,x+30,y-20,18,None,hx('E3CF85'),0);el(c,x-30,y+26,24,None,hx('E3CF85'),0)
        floor(c,mix(hx('1F5A3A'),hx('57B85A')),1240);caja(c,540,1380,520,330,.01*sin(t*4));rr(c,475,1200,130,110,18,YEL);c.new_path();c.arc(540,1200,42,pi,2*pi);fs(c,None,20)
        aur(c,540,1172,t,.8,legs='none',L=(-70,-20),R=(70,-20),bL=50,bR=-50,eyes='half' if n>.5 else 'closed',mouth='whistle');label(c,'1. ESPERA UN DÍA',540,230,pop(t,1.2),108,GRN,WHITE,-.03)
    elif t<s[1]+2.95:
        u=t-s[1];noche(c,'40327F','8463C9');hoja(c,540,800,780,900,-.02,1,'LISTA')
        for i,q in enumerate(('pelador de piñas','casco para gatos','otra linterna')):
            yy=-170+i*170;line(c,[(-320,yy+60),(320,yy+60)],5,hx('C9D3E6'));n=int(cl((u-.05-i*.5)/.45)*len(q));text(c,q[:n],-310,yy,82,LUN,al=0) if n else None
        i=min(2,int(max(0,u-.05)/.5));f=cl((u-.05-i*.5)/.45);px,py=-300+560*f,-160+i*170+10*sin(t*40)
        if u<1.6:
            with at(c,px,py,1,.5):rr(c,-18,-190,36,170,8,ORG,9);poly(c,[(-18,-24),(18,-24),(0,10)],CREAM,7)
        c.restore()
        if u>1.7:
            k=pop(u,1.7,.25);aur(c,540,1850,t,1.25,legs='none',eyes='closed',mouth='smile',L=(-60,-40),R=(60,-40),hr=.1) if 0 else None
            with at(c,540,1290,k):rr(c,-440,-110,880,240,90,CREAM);head(c,-60,0,t,'closed','smile',k=1.0,r=-1.25,skin=SK,hair=HR);rr(c,120,-60,340,190,60,hx('8C5BD6'))
            for i in range(3):p=(u*.6+i/3)%1;text(c,'z',640+p*230,1130-p*260,60+p*80,WHITE,8)
    else:
        u=t-s[1]-2.95;bg(c,hx('FFD23F'),hx('FFF2BE'));rays(c,540,800,WHITE,t,al=.4);j=14*abs(sin(t*16));aur(c,430,1640-j,t,1.6,legs='none',L=(-90,-90),R=(150,-130),bL=60,bR=-20,eyes='happy',mouth='grin',hr=.1*sin(t*16));floor(c,hx('D9822B'),1400)
        hoja(c,850,1130,340,430,.1+.03*sin(t*16),1,'LISTA');[line(c,[(-120,-60+i*70),(120,-60+i*70)],12,LUN) for i in range(3)];c.restore()
        for i,(x,y) in enumerate(((190,560),(860,520),(880,760))):text(c,'¡JA!',x,y+20*sin(t*14+i*2),110*max(.01,pop(u,.05+i*.15)),BTN,11)
        label(c,'¿ESO QUERÍA YO?',540,230,pop(u,.3),104,INK,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('6EA8F0'),hx('DCEBFF'));floor(c,hx('3A62A8'));poly(c,[(110,700),(540,410),(970,700)],BTN,16);rr(c,170,700,740,690,8,CREAM,16);line(c,[(170,1040),(910,1040)],18)
        for i,(x,y,w,h) in enumerate(((250,1031,140,120),(400,1031,150,190),(560,1031,140,140),(700,1031,130,230),(840,1031,120,150),(330,910,130,100),(570,880,130,110),(250,1380,140,250),(840,1380,120,230),(250,1130,120,80))):caja(c,x,y,w,h,.03*sin(t*7+i),1,'s' if i%3==0 else None,t)
        x=540+70*sin(t*3.4);aur(c,x,G-8,t,.5,legs='walk',spd=14,flip=1 if cos(t*3.4)>0 else -1,L=(-60,-290),R=(60,-290),bL=-50,bR=50,eyes='wide',mouth='o',sweat=True,look=(sin(t*6),0));caja(c,x,G-8-.5*640,190,110,.08*sin(t*14))
        label(c,'2. ¿DÓNDE LO GUARDO?',540,240,pop(t,.1),96,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F58A6B'),hx('FFE0CC'));floor(c,hx('A8432E'));fall=cl((u-2.05)/.6)**2
        tl=.05*sin(t*6)+(.0 if u<2.05 else .5*fall)
        aur(c,250,G,t,1.0,L=(-60,-100),R=(150,-260),bR=20,eyes='wide',mouth='wavy' if u<2 else 'o',look=(.8,-.4),sweat=True)
        with at(c,690,1000,1,tl):
            remo(c,0,0,1.05,pi/2);y=-20
            for i,(w,h) in enumerate(((260,150),(200,130),(150,120),(110,90))):
                k=pop(u,.1+i*.35,.2);caja(c,14*sin(t*8+i)+260*fall*i,y+i*0+500*fall*i*.5,w,h,.03*(-1)**i+fall*i,k);y-=h
        for e in(-1,1):rr(c,690+e*250-18,1010,36,390,8,WOOD) if u<2.05 else None
        X_(c,690,820,190,pop(u,2.15,.25),84);label(c,'¿ENCIMA DEL REMO?' if u<2.1 else '¡NO LO COMPRES!',540,240,pop(u,.5 if u<2.1 else 2.1,.25),100,INK if u<2.1 else BTN,WHITE,-.03)
def dedos(c,x,y,k,t,j=0,run=True):
    """mano que corre con dos dedos"""
    with at(c,x,y-j,k):
        for e in(0,1):
            a=.65*sin(t*14+e*pi) if run and j<5 else (.8 if e else -.8)
            with at(c,-30+e*60,-190,1,a):rr(c,-32,-20,64,210,32,SK);rr(c,-22,140,44,42,16,hx('FFE3CC'),5)
        rr(c,-140,-370,250,230,80,SK)
        for i in range(2):rr(c,-150+i*2,-330+i*62,84,56,26,SK,8)
        rr(c,-150,-560,270,220,30,SH);[luna(c,-90+i*75,-450,15) for i in range(3)]
        for e in(-1,1):el(c,20+e*36,-270,24,28,WHITE,7);el(c,28+e*36,-268,10,None,INK,0)
        c.new_path();c.arc(24,-214,16,0,pi);c.close_path();fs(c,hx('7A1F2B'),7)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('57C98A'),hx('DDF9E4'));floor(c,hx('D2703A'));o=t*430
        for i in range(8):x=(i*180-o)%1440-180;line(c,[(x,1460),(x+90,1460)],12,WHITE)
        X=330;j=0
        for i in range(5):
            x=620+i*430-o
            if -100<x<1200:
                for e in(-1,1):line(c,[(x+e*70,G),(x+e*70,1190)],24)
                rr(c,x-100,1150,200,64,10,WHITE);[rr(c,x-96+a*66,1156,33,52,0,RED,0) for a in range(3)]
            d=abs(x-X);j=max(j,250*cos(d/215*pi/2)) if d<215 else j
        dedos(c,X,G,1.05,t,j);boton(c,900,760,280,130,'COMPRAR',1+.05*sin(t*12));label(c,'3. PÓNSELO DIFÍCIL',540,240,pop(t,.1),104,GRN,WHITE,-.03)
    elif t<s[1]+2.15:
        u=t-s[1];bg(c,hx('5468D8'),hx('BFCBFF'));dots(c,hx('6678E0'));phone(c,540,880,620,1020,1,0,WHITE,lambda:(text(c,'MIS TARJETAS',0,-390,72,INK),rr(c,-250,130,500,130,30,GRN),text(c,'0 GUARDADAS' if u>1.3 else '1 GUARDADA',0,195,60,WHITE)))
        q=cl((u-.75)/.55);tx,ty=lerp(540,830,q),lerp(770,1330,q)-260*sin(q*pi)
        if q<1:
            with at(c,tx,ty,1-.65*q,q*5):rr(c,-230,-145,460,290,34,hx('F06AA0'),13);rr(c,-180,-80,90,66,12,YEL,8);line(c,[(-180,50),(100,50)],16,WHITE);line(c,[(-180,95),(0,95)],12,WHITE)
        for lw in(1,):
            poly(c,[(720,1240),(960,1240),(930,1470),(750,1470)],GREY,13);[line(c,[(790+i*50,1275),(795+i*46,1440)],9) for i in range(3)];rr(c,700,1200-60*(0<q<1),280,46,16,hx('7E8798'),12)
        label(c,'BORRA LA TARJETA',540,215,pop(u,.1),104,BTN,WHITE,-.03)
    else:
        u=t-s[1]-2.15;bg(c,hx('8FD4F2'),hx('EAF9FF'));poly(c,[(420,1420),(800,560),(1180,1420)],hx('7E8CA8'),14);poly(c,[(722,735),(800,560),(880,735),(830,700),(795,745),(760,700)],WHITE,10);floor(c,hx('4F9A63'))
        with at(c,800,520,1,.05*sin(t*4)):rr(c,-85,-60,170,120,18,hx('8A4B2A'));rr(c,20,-22,80,46,14,YEL,8)
        rr(c,30,1090,560,220,60,hx('D9486A'));rr(c,10,1210,600,180,50,hx('F0668A'))
        aur(c,310,1360,t,1.0,legs='none',L=(-120,-20),R=(150,-190) if u<1.7 else (120,-20),eyes='wide' if u<1.7 else 'half',mouth='o' if u<1.7 else 'wavy',look=(.8,-.7) if u<1.7 else (0,.2),hr=0 if u<1.7 else -.12);rr(c,10,1290,600,110,50,hx('F0668A'))
        label(c,'LA CARTERA',790,390,pop(u,.15) if u<2.3 else 0,64,WHITE,INK,.03);bubble(c,330,640,330,150,(-20,150),'Bah...',pop(u,1.85,.25),92)
        label(c,'¡QUÉ PEREZA!',540,215,pop(u,2.3),120,INK,YEL,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('D9483F'),hx('FFAF8A'));rays(c,540,850,WHITE,t,al=.16);floor(c,hx('8A1F2A'));j=6*sin(t*45);aur(c,360+j*.5,G,t,1.2,lean=-.1,L=(-120,-60),R=(215,-170+j),bR=4,eyes='closed',mouth='wavy',sweat=True,hr=-.1);phone(c,745+j,1000+j,190,340,1,.15+.03*sin(t*40),WHITE,lambda:boton(c,0,0,150,80,'COMPRAR',1+.08*sin(t*14)))
        label(c,'4. EL QUE MÁS CUESTA',540,240,pop(t,.0),94,GRN,WHITE,-.03)
    elif t<s[1]+3.35:
        u=t-s[1]
        if u<1.55:
            bg(c,hx('7A86A6'),hx('C6CDDD'));floor(c,hx('4A5470'));rr(c,110,980,860,260,80,hx('3F9E9A'));aur(c,540,1420,t,1.15,legs='none',L=(-230,-20),R=(230,-20),bL=0,bR=0,eyes='half',mouth='o' if u>.8 else 'line',hr=.22,look=(0,.7));rr(c,70,1180,940,220,70,hx('57BDB8'))
            label(c,'CANSADO' if u<.72 else 'ABURRIDO',540,300,pop(u,.1 if u<.72 else .72,.2),140,INK,WHITE,-.05 if u<.72 else .04)
        else:
            v=u-1.55;bg(c,hx('FFC85C'),hx('FFF0C9'));floor(c,hx('B5742A'));rr(c,130,470,820,930,16,hx('F06AA0'),16);rr(c,190,650,700,740,8,hx('FFF1D6'),12)
            for i in range(3):caja(c,320+i*220,1380,180,160,0,1,'s',t)
            pelador(c,430,1080,.7);lint(c,680,1070,.9,.1,t,False,1)
            q=ease(v,.35,.4);h=740*q
            if h>5:
                rr(c,190,650,700,h,4,GREY,12);[line(c,[(196,650+i*50),(884,650+i*50)],7) for i in range(1,int(h/50)+1)]
            for i in range(8):poly(c,[(130+i*102.5,470),(232.5+i*102.5,470),(232.5+i*102.5,590),(130+i*102.5,590)],BTN if i%2 else WHITE,9)
            stamp(c,'CERRADO',540,1010,pop(v,.75,.25),150);label(c,'HOY NO SE COMPRA',540,260,pop(v,.2),102,INK,WHITE,-.03)
    else:
        u=t-s[1]-3.35;bg(c,hx('62C3F0'),hx('E0F6FF'));el(c,880,470,90,None,YEL)
        for i in range(5):x=(i*330-u*300)%1650-200;line(c,[(x,1330),(x,1050)],50);line(c,[(x,1330),(x,1050)],28,WOOD);cloud(c,x,920,1.15,GRN,9)
        floor(c,hx('7CCB62'),1300);tel=u>1.25
        aur(c,480,1420,t,1.15,legs='walk',spd=9,mask=False,shirt=hx('FFE27A'),L=(-120-30*sin(t*9),-70),R=(118,-275) if tel else (120+30*sin(t*9),-70),bR=60 if tel else -30,eyes='happy',mouth='talk' if tel else 'whistle',look=(.5,0))
        if tel:phone(c,480+1.15*128,1420-1.15*470,70,140,1,.12);bubble(c,800,640,430,170,(-150,120),'¡Cuánto tiempo!',pop(u,1.4,.25),62)
        elif 1:
            for i in range(3):q=(t*.7+i/3)%1;note(c,640+q*280,840-q*220,1.5*min(1,(1-q)*4,q*6))
        label(c,'CAMINA' if not tel else 'O LLAMA A UN AMIGO',540,230,pop(u,.05 if not tel else 1.25,.25),130 if not tel else 98,GRN,WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('4CC2A8'),hx('D6F8EC'));rays(c,540,900,WHITE,t,al=.25);floor(c,hx('23806E'));aur(c,330,G,t,1.2,L=(-110,-50),R=(190,-240),bR=10,eyes='open',mouth='smile',look=(.8,-.1));hoja(c,760,900,470,640,.04*sin(t*4),1,'LISTA');[line(c,[(-170,-90+i*95),(-170+340*cl((t-i*.25)/.3),-90+i*95)],16,LUN) for i in range(4)];c.restore()
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F7A8C4'),hx('FFE8F0'));rays(c,560,950,WHITE,t,al=.3);floor(c,hx('C25A86'));m=u>1.85;v=max(0,u-2.4)
        gato(c,500+v*560,G,1.7*(1 if m else pop(u,-.1,.3)),t,True,(sin(t*4),0) if m else (0,0),walk=v>0)
        label(c,'CASCO PARA GATOS' if not m else '¿QUÉ GATO?',540,250,pop(u,.15 if not m else 1.85,.25),102 if not m else 130,INK if not m else BTN,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('FFCB45'),hx('FFF0BF'));hoja(c,540,830,820,760,.02,1,'LISTA');text(c,'casco para gatos',0,30,100,LUN,maxw=700);line(c,[(-360,40),(-360+720*cl((u+.05)/.25),15)],26,BTN);c.restore();stamp(c,'¡TACHADO!',560,1130,pop(u,.2,.2),150)
def s13(c,t,s):
    if t<s[1]:
        u=t;bg(c,hx('8C7BE8'),hx('E3DCFF'));floor(c,hx('5140A8'))
        rr(c,570,470,430,930,20,hx('5C3A2A'),15);rr(c,615,515,340,885,10,hx('E98A3A'),12);el(c,900,980,22,None,YEL,8)
        kn=abs(sin(t*14))*30 if t<2.3 else 0;rep(c,310,G,t,1.2,L=(-110,-40),R=(190+kn*.5,-190),bR=10,eyes='wide',mouth='wavy',look=(.8,0),sweat=True)
        if t<2.3:
            for i in range(2):text(c,'¡TOC!',[700,860][i],[800,660][i],100*(1 if (t*4+i)%2<1 else .01),WHITE,10)
        else:bubble(c,480,460,640,180,(-120,170),'¿Estás bien?',pop(t,2.35,.25),88)
        label(c,'7 DÍAS SIN PAQUETES',540,230,pop(t,.2),94,BTN,WHITE,-.03)
    else:
        u=t-s[1];g=u>2.35;bg(c,hx('FFB765'),hx('FFF0D0'));dots(c,hx('FFC27C'));floor(c,hx('B5642E'))
        if g:rays(c,790,850,WHITE,t,16,.5,.4)
        aur(c,270,1460,t,1.15,legs='none',L=(-60,-120),R=(150,-180) if g else (150,-150),eyes='happy',mouth='smile')
        rep(c,810,1460,t,1.15,legs='none',L=(-120,-270) if g else (-130,-160),R=(110,-270) if g else (70,-130),bL=-40 if g else 30,bR=40,eyes='wide' if g else 'happy',mouth='grin' if g else 'smile',hy=-10*abs(sin(t*12)) if g else 0)
        rr(c,30,1290,1020,80,14,WOOD);rr(c,120,1370,60,120,8,WOOD);rr(c,900,1370,60,120,8,WOOD)
        if not g:taza(c,560,1290,1.35*pop(u,.1,.3),'REPARTIDOR',t);label(c,'CAFÉ EN SU TAZA',540,240,pop(u,.4),110,INK,WHITE,-.03)
        else:
            taza(c,350,1290,.7,'REPARTIDOR',t);pelador(c,560,1110+10*sin(t*8),1.05*pop(u,2.35,.3),.08*sin(t*6),t*5,True);label(c,'¡PARA TI!',540,240,pop(u,2.45),150,GRN,WHITE,-.04)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('3FA7E8'),hx('D3EEFF'));rays(c,540,850,YEL,t,16,.3,.35);floor(c,hx('2566A8'));k=ease(t,.9,.35)
        rr(c,130,1250,820,170,40,hx('8A93A6'));y=1230;c.new_path();c.move_to(230,1262);c.line_to(230,1150+30*k);c.curve_to(230,1070+30*k,850,1070+30*k,850,1150+30*k);c.line_to(850,1262);c.close_path();fs(c,BTN,14);text(c,'COMPRAR',540,1195+15*k,110,WHITE)
        aur(c,540,1115+25*k,t,1.05,L=(-120,-150) if t>.9 else (-110,-40),R=(120,-150) if t>.9 else (110,-40),bL=60,bR=-60,eyes='open',mouth='smile' if t>.9 else 'line',look=(0,.3),hr=.03*sin(t*4));label(c,'MANDAS TÚ',540,250,pop(t,.95),150,YEL,INK,-.04)
        with at(c,850,900,pop(t,1.9,.25),.1):text(c,'¡OFERTA!',0,0,80,GREY,9);line(c,[(-160,8),(160,-8)],16,BTN)
    else:
        u=t-s[1];bg(c,hx('5B3FA8'),hx('C99AF0'));rays(c,540,950,WHITE,t,al=.12);floor(c,hx('37236E'));o=pop(u,.75,.3)
        if o>0:pelador(c,370,1090-150*o,.75,-.3+.06*sin(t*5),t*3);lint(c,560,1010-130*o,1.0,.05*sin(t*6),t,True,1);remo(c,760,1130-190*o,.75,2.8) 
        caja(c,540,G,640,400,0,1,'s',t,abierta=u>.75)
        for a in((230,1000),(230,1000)):[line(c,[(222,995),(222+130*cos(b),995+130*sin(b))],5,WHITE) for b in(.1,.5,.9,1.3)];[line(c,[(222+r*cos(b),995+r*sin(b)) for b in(.1,.5,.9,1.3)],5,WHITE) for r in(50,90,125)]
        label(c,'¿Y TÚ?',540,250,pop(u,.02,.25)*(1+.02*sin(t*6)),190,YEL,INK,-.04);label(c,'¿QUÉ COMPRASTE?',540,1440,pop(u,.7),88,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
