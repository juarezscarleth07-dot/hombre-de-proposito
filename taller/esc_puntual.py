from kit import *
import kit
from esc import floor,G
KEY=set('llegando ducha roba quince minutos florencio toalla calcetín excusa postre cine final tren adiós boda arroz nueve ocho diez cinco acordeón estiran tarde espera tiempo vale bolsillo devolver primero atrás sales duchas segundo cojín semáforo lluvia vecino tercero calle vestido cuarto cuesta última planta ladrón esperar roto reloj puntual cuidar tú cuántos'.split())
SK=hx('FFCFA3');HR=hx('8A3F1C');SHI=hx('E0483E');PAN=hx('3E5C8A');WOOD=hx('A5653A');MINT=hx('A8E6CF');AZ=hx('49A9E0');VI=hx('6A4BC4');ARE=hx('F2C55C')
ASK=hx('8C5230');AHR=hx('231A24');AJ=hx('E9B12C')
_poly=kit.poly;_head=kit.head;MODO=[None]
def _cuadros(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        c.save();c.new_path();c.move_to(-72,-215);c.curve_to(-112,-205,-112,-60,-98,12);c.line_to(98,12);c.curve_to(112,-60,112,-205,72,-215);c.close_path();c.clip()
        for i in range(5):line(c,[(-88+i*44,-230),(-88+i*44,20)],15,hx('FFE3B0'))
        for i in range(6):line(c,[(-120,-196+i*42),(120,-196+i*42)],15,hx('FFE3B0'))
        for i in range(5):line(c,[(-88+i*44,-230),(-88+i*44,20)],4,hx('8E1F2A'))
        for i in range(6):line(c,[(-120,-196+i*42),(120,-196+i*42)],4,hx('8E1F2A'))
        c.restore()
        c.new_path();c.move_to(-72,-215);c.curve_to(-112,-205,-112,-60,-98,12);c.line_to(98,12);c.curve_to(112,-60,112,-205,72,-215);c.close_path();fs(c,None,10)
        for e in(-1,1):_poly(c,[(0,-196),(e*58,-222),(e*66,-172)],WHITE,8)
        return
    _poly(c,p,f,lw,st,close)
def espuma(c,t):
    B=[(-100,-95,50),(-62,-150,58),(0,-178,62),(62,-150,58),(104,-92,48),(30,-215,46),(-34,-222,42),(4,-262,32)]
    for a in B:el(c,*a,None,INK,20)
    for a in B:el(c,*a,None,WHITE,0)
    for a,b,d in((-60,-150,22),(40,-190,24),(-10,-225,16),(85,-100,16)):c.new_path();c.arc(a,b,d,pi*.9,pi*1.6);fs(c,None,7,hx('A9D8F0'))
def fhead(c,x,y,t,k=1,r=0,**q):
    q={**dict(skin=SK,hair=HR,must=True),**q,'style':'none'};_head(c,x,y,t,k=k,r=r,**q)
    with at(c,x,y,k,r):
        for e in(-1,1):
            for a,b in((78,20),(98,30),(88,42)):el(c,e*a,b,5,None,hx('D98A55'),0)
        if MODO[0]=='espuma':espuma(c,t);return
        c.new_path();c.move_to(-146,34);c.curve_to(-170,-120,-120,-222,0,-222);c.curve_to(120,-222,170,-120,146,34);c.curve_to(135,44,118,42,110,30);c.curve_to(112,-10,112,-40,108,-74);c.line_to(-108,-74);c.curve_to(-112,-40,-112,-10,-110,30);c.curve_to(-118,42,-135,44,-146,34);c.close_path();fs(c,HR,11)
        for i in range(5):line(c,[(-72+i*36,-84),(-62+i*31,-118)],7,hx('5E2810'))
        curve(c,(-84,-130),(-60,-188),(0,-194),12,hx('C26A38'))
def flo(c,x,y,t,k=1,modo=None,**h):
    kit.poly=_cuadros;kit.head=fhead;MODO[0]=modo
    try:guy(c,x,y,t,k,**{**dict(shirt=SHI,pants=PAN,skin=SK,hair=HR),**h})
    finally:kit.poly=_poly;kit.head=_head;MODO[0]=None
def ami(c,x,y,t,k=1,**h):
    guy(c,x,y,t,k,**{**dict(shirt=AJ,pants=hx('4A3B5C'),skin=ASK,hair=AHR,style='curly',beard=True,tie=False),**h})
def mojado(c,x,y,t,k=1,calc=1,corre=False,toalla=True,modo='espuma',**h):
    with at(c,x,y,k):
        hh=abs(sin(t*16))*12 if corre else 0
        for s in(-1,1):
            p=t*16+(0 if s>0 else pi);fx,fy=(95*cos(p),-max(0,sin(p))*60) if corre else (s*50,0)
            limb(c,(s*38,-150-hh),(fx,fy-24),0,36,SK)
            if calc and s>0:line(c,[(fx*.75+s*9.5,fy-62),(fx,fy-24)],56);line(c,[(fx*.75+s*9.5,fy-62),(fx,fy-24)],38,hx('7AC74F'))
            rr(c,fx-34,fy-34,88,38,19,hx('7AC74F') if calc and s>0 else SK,9)
    flo(c,x,y,t,k,modo,**{**dict(legs='none',shirt=SK,tie=False),**h})
    if toalla:
        with at(c,x,y-hh*k,k):
            rr(c,-116,-196,232,128,16,hx('FF8FB0'),11);line(c,[(-104,-96),(104,-96)],10,WHITE);poly(c,[(40,-196),(96,-196),(86,-120)],hx('FFB3C8'),9)
def azulejos(c,a='7FD0E8',b='D6F4FB'):
    bg(c,hx(a),hx(b))
    for i in range(8):
        for j in range(14):rr(c,i*145-20,j*145-20,133,133,12,(1,1,1,.32),0)
def chorro(c,x,y,t,n=24,an=420,al=1100):
    for i in range(n):
        q=(t*2.3+i*.37)%1;a=((i*67)%100/100-.5);line(c,[(x+a*150+a*an*q,y+q*al),(x+a*150+a*an*(q+.05),y+(q+.045)*al)],9,hx('3C9BDC'))
def alcachofa(c,x,y,k=1):
    with at(c,x,y,k):line(c,[(-40,-400),(-40,-130),(0,-50)],46);line(c,[(-40,-400),(-40,-130),(0,-50)],24,GREY);poly(c,[(-50,-70),(50,-70),(120,20),(-120,20)],GREY,13)
def burb(c,t,n=10):
    for i in range(n):q=(t*.35+i/n)%1;x=(i*283)%1000+40+20*sin(t*3+i);el(c,x,1450-q*1100,18+(i%4)*9,None,(1,1,1,.55),6);el(c,x-7,1443-q*1100,5,None,WHITE,0)
def msg(c,x,y,w,h,s,f,size=60,lado=1,k=1,al=.5):
    if k<=0:return
    with at(c,x,y,k):
        poly(c,[(lado*(w/2-60),h/2-10),(lado*(w/2+22),h/2+34),(lado*(w/2-16),h/2-40)],f,9);rr(c,-w/2,-h/2,w,h,38,f,10);poly(c,[(lado*(w/2-64),h/2-16),(lado*(w/2-10),h/2-4),(lado*(w/2-14),h/2-50)],f,0)
        ls=s.split('\n');[text(c,q,0,(i-(len(ls)-1)/2)*size*1.08,size,INK,maxw=w-44) for i,q in enumerate(ls)]
def chat(c,t,n=2,w=560,wet=True):
    """pantalla centrada en 0,0"""
    rr(c,-w/2,-600,w,1200,0,hx('CDEBDD'),0);rr(c,-w/2,-600,w,210,0,hx('2F8F83'),8)
def mesa(c,x,y,w=620,f=WHITE):
    rr(c,x-26,y,52,420,10,WOOD);rr(c,x-w/2,y-26,w,54,20,f,12);poly(c,[(x-w/2+16,y+26)]+[(x-w/2+16+(w-32)*i/8,y+(120 if i%2 else 84)) for i in range(9)]+[(x+w/2-16,y+26)],f,11)
def planta(c,x,y,k,t,cara='triste',look=(0,0)):
    with at(c,x,y,k):
        sw=.06*sin(t*3)
        with at(c,0,-130,1,sw):
            line(c,[(0,0),(0,-120)],26);line(c,[(0,0),(0,-120)],11,GRN)
            for a in(-1.15,-.45,.45,1.15):
                with at(c,0,-80-40*(abs(a)<.6),1,a):
                    c.new_path();c.move_to(0,0);c.curve_to(-64,-70,-46,-170,0,-215);c.curve_to(46,-170,64,-70,0,0);c.close_path();fs(c,GRN if abs(a)<.6 else hx('5CC878'),11);line(c,[(0,-20),(0,-160)],6,hx('1F7A3F'))
        poly(c,[(-105,-140),(105,-140),(78,0),(-78,0)],hx('D9703C'),12);rr(c,-118,-166,236,46,12,hx('E98A52'),11)
        for e in(-1,1):el(c,e*34,-82,20,24,WHITE,7);el(c,e*34+look[0]*8,-82+look[1]*9,9,None,INK,0)
        if cara=='mal':[line(c,[(e*12,-106),(e*56,-118)],9) for e in(-1,1)]
        c.new_path();c.arc(0,(-20 if cara!='feliz' else -56),20,*((1.2*pi,1.8*pi) if cara!='feliz' else (.15*pi,.85*pi)));fs(c,None,8)
def regadera(c,x,y,k,t,mask=True,r=0,sil=False,look=(0,0)):
    f=hx('2A2050') if sil else hx('37B5A6')
    with at(c,x,y,k,r):
        c.new_path();c.arc(-120,-130,105,.45*pi,1.75*pi);fs(c,None,56);c.new_path();c.arc(-120,-130,105,.45*pi,1.75*pi);fs(c,None,32,f)
        line(c,[(120,-60),(300,-240)],84);line(c,[(120,-60),(300,-240)],60,f);poly(c,[(250,-250),(300,-190),(380,-260),(320,-330)],f,12)
        poly(c,[(-140,-250),(140,-250),(165,0),(-165,0)],f,14);el(c,0,-250,140,30,f if sil else hx('1F7F75'),12)
        for e in(-1,1):line(c,[(e*70,0),(e*70+20*sin(t*12+e*1.5),62)],40);line(c,[(e*70,0),(e*70+20*sin(t*12+e*1.5),62)],20,f);rr(c,e*70-36+20*sin(t*12+e*1.5),52,82,34,16,hx('3A2A2A'),9)
        if mask:rr(c,-150,-186,300,84,36,INK,0);poly(c,[(-146,-160),(-216,-196),(-206,-132)],INK,8)
        for e in(-1,1):el(c,e*56,-144,30,28,WHITE,8 if not sil else 0);el(c,e*56+look[0]*11,-144+look[1]*9,12,None,INK,0)
        if not sil:c.new_path();c.arc(0,-74,40,.1*pi,.9*pi);c.close_path();fs(c,WHITE,9)
def saco(c,x,y,k,s='15 MIN',r=0,f=hx('C9A36A')):
    with at(c,x,y,k,r):
        c.new_path();c.move_to(-40,-170);c.curve_to(-200,-90,-190,100,-90,110);c.line_to(90,110);c.curve_to(190,100,200,-90,40,-170);c.close_path();fs(c,f,13);poly(c,[(-40,-170),(-74,-232),(0,-208),(74,-232),(40,-170)],f,11);line(c,[(-44,-170),(44,-170)],20,RED);text(c,s,0,-10,84,INK,maxw=250)
def bloq(c,x,y,w,h,f,r=10):rr(c,x,y,w,h,r,f,12)
def resta(c,t,a='FFB36B',b='FFE7BF',f='9E4A2E'):
    bg(c,hx(a),hx(b));floor(c,hx(f),1330)
    for x in(200,540,880):
        line(c,[(x,120),(x,420+6*sin(t*2+x))],9);poly(c,[(x-80,500),(x+80,500),(x+40,420),(x-40,420)],RED,11);el(c,x,505,34,16,YEL,8)
def relojd(c,x,y,s,f=INK,k=1,sz=110,col=GRN,r=0):
    if k<=0:return
    with at(c,x,y,k,r):rr(c,-sz*1.55,-sz*.8,sz*3.1,sz*1.6,26,f,13);text(c,s,0,0,sz*1.05,col)
def puerta(c,x,y,w,h,f,ab=0):
    rr(c,x-w/2-26,y-h-26,w+52,h+30,10,WHITE,12);rr(c,x-w/2,y-h,w,h,4,hx('BFEBFF'),10)
    ww=w*(1-.72*ab);rr(c,x-w/2,y-h,ww,h,6,f,12)
    if ab<.5:rr(c,x-w/2+40,y-h+50,ww-80,h*.34,8,None,9);rr(c,x-w/2+40,y-h*.5,ww-80,h*.4,8,None,9)
    el(c,x-w/2+ww-30,y-h*.5,17,None,YEL,8)
def s1(c,t,s):
    B=s[1]
    if t<.85:
        azulejos(c);chorro(c,330,470,t,30,620,1000);alcachofa(c,330,450,1.1)
        limb(c,(640,1500),(850,1290),30,90,SK);MODO[0]='espuma';c.new_path();c.move_to(190,2050);c.curve_to(120,1200,300,1180,440,1180);c.curve_to(600,1180,780,1200,710,2050);c.close_path();fs(c,SK,13)
        burb(c,t,8);fhead(c,400,1010,t,1.7,.04*sin(t*10),eyes='happy' if t>.5 else 'open',mouth='grin',look=(.9,.1),blush=True,seed=1);MODO[0]=None
        def p():chat(c,t);msg(c,0,-20,330,210,'¡Ya estoy\nllegando!',hx('9CF08A'),72);text(c,'21:00',90,120,44,INK)
        phone(c,845,1020,420,720,1+.03*sin(t*24),.08,WHITE,p)
        for e in range(4):rr(c,660,1060+e*66,84,58,28,SK,9)
        label(c,'¡YA LLEGO!',560,270,1+.03*sin(t*22),165,RED,WHITE,-.04)
    elif t<1.65:
        u=t-.85;bg(c,hx('F2A93B'),hx('FFE2A0'));rays(c,540,900,WHITE,t,16,.6,.25)
        def p():
            chat(c,t,w=800);el(c,-270,-470,52,None,ASK,8);text(c,'Amigo',-190,-470,70,WHITE,al=0)
            msg(c,-90,-240,500,150,'¿Dónde estás?',WHITE,70,-1);msg(c,60,40,560,230,'¡Ya estoy\nllegando!',hx('9CF08A'),100,1,pop(u,.02,.2));msg(c,-180,330,320,140,'¡Genial!',WHITE,76,-1,pop(u,.35,.2))
        phone(c,540,960,820,1160,1,-.04+.02*sin(t*9),WHITE,p)
        for i,(x,y) in enumerate(((250,1180),(850,640),(820,1290),(240,1330),(600,1400))):el(c,x,y+u*60,20,30,hx('8FD8F5'),8)
        label(c,'ENVIADO',540,270,1,140,GRN,WHITE,-.03)
    elif t<B:
        u=t-1.65;resta(c,t);ami(c,540,1560,t,1.45,L=(-120,-40),R=(150,-300+30*sin(t*16)),bR=50,eyes='happy',mouth='grin');mesa(c,540,1330,900)
        label(c,'¡QUÉ BIEN, YA VIENE!',540,270,pop(t,1.62,.18),100,WHITE,INK,.02)
    elif t<B+1.35:
        u=t-B;azulejos(c,'F58AB0','FFDCE8');alcachofa(c,560,470);chorro(c,560,490,t,26,520,900)
        mojado(c,540,1560,t,1.35,0,toalla=False,L=(-150,-250+20*sin(t*12)),R=(150,-260-20*sin(t*12)),bL=60,bR=-60,eyes='closed',mouth='talk',hr=.12*sin(t*8))
        o=ease(u,0,.3)*210
        for x in(-60-o*.0,840+o*.0):pass
        for i in range(4):rr(c,-60+i*60,420,80,1100,20,[YEL,ORG][i%2],10);rr(c,860+i*60,420,80,1100,20,[YEL,ORG][i%2],10)
        rr(c,150,1230,780,400,60,WHITE,14)
        for i in range(9):el(c,190+i*88,1225+8*sin(t*6+i),58,None,WHITE,9)
        rr(c,160,1250,760,300,40,WHITE,0);line(c,[(-20,415),(1100,415)],30);line(c,[(-20,415),(1100,415)],14,GREY)
        for i in range(3):q=(t*.7+i/3)%1;note(c,[330,770,700][i],950-q*320,1.7,VI)
        label(c,'¡SIGUES EN LA DUCHA!',540,260,pop(t,B-.08,.2),100,RED,WHITE,-.03)
    else:
        u=t-B-1.35;bg(c,hx('1E1B45'),hx('5A3FA0'));floor(c,hx('15123A'),1330);el(c,560,1330,430,80,(1,.95,.6,.3),0);poly(c,[(440,130),(640,130),(990,1330),(130,1330)],(1,.95,.6,.22),0)
        x=lerp(330,720,cl(u/2.4));saco(c,x-330,1180,1,'15 MIN',.1*sin(t*10));regadera(c,x+60,1270,1.0,t,False,.06*sin(t*10),True,(1,0))
        for i,(a,b) in enumerate(((180,620),(900,660),(860,980))):text(c,'?',a,b+18*sin(t*5+i),190,YEL,12)
        label(c,'¿QUIÉN TE ROBA',540,250,pop(u,.05,.25),108,INK,YEL,-.03);label(c,'15 MINUTOS?',540,440,pop(u,.9,.25),120,YEL,INK,.02)
def s2(c,t,s):
    if t<1.35:
        azulejos(c,'8FD8C8','E0FAF2');floor(c,hx('3B8F80'))
        rr(c,60,760,26,360,8,GREY);line(c,[(70,780),(330,780)],22);rr(c,780,760,240,300,16,hx('FF8FB0'),12);line(c,[(740,755),(1060,755)],22)
        mojado(c,480,G,t,1.2,0,True,False,L=(-170,-190+40*sin(t*9)),R=(170,-200-40*sin(t*9)),eyes='closed',mouth='wavy',hr=.1*sin(t*7));
        with at(c,480,G,1.2):rr(c,-130,-200,260,140,60,WHITE,11);[el(c,-100+i*50,-196,34,None,WHITE,8) for i in range(5)];rr(c,-122,-190,244,110,50,WHITE,0)
        burb(c,t,7);label(c,'¿Y LA TOALLA?',540,290,pop(t,.02,.25),124,hx('FF5C8A'),WHITE,-.03)
    elif t<2.25:
        u=t-1.35;bg(c,hx('F9D65C'),hx('FFF1BD'));dots(c,hx('FBE080'));floor(c,hx('C98A3A'));
        for i in range(7):
            q=(u*1.1+i*.143)%1;a=i*.9+t*2
            with at(c,120+i*140,1250-sin(q*pi)*640,1,a):
                f=[AZ,ORG,VI,RED,MINT,GREY,NAVY][i];line(c,[(0,-60),(0,30),(50,50)],66);line(c,[(0,-60),(0,30),(50,50)],44,f);line(c,[(-20,-62),(20,-62)],12,WHITE)
        mojado(c,540,G,t,1.15,1,modo=None,L=(-150,-280),R=(150,-280+20*sin(t*18)),bL=50,bR=-50,eyes='wide',mouth='o',look=(0,-.8));label(c,'FALTA UNO',540,290,pop(u,.0,.22),140,INK,YEL,-.03)
    elif t<s[1]:
        u=t-2.25;bg(c,VI,hx('C4B0FF'));rays(c,540,1000,WHITE,t,16,.3,.14);floor(c,hx('3D2A86'));flo(c,540,G+60,t,1.15,L=(-110,-50),R=(75,-245),bR=80,eyes='half',mouth='line',look=(sin(t*5),-.7))
        for i,(q,x,y,f) in enumerate((('Un atasco',260,560,WHITE),('El ascensor',800,620,YEL),('Un ovni',185,850,hx('9CF08A')))):
            bubble(c,x,y,400 if i<2 else 300,140,(60 if x<540 else -60,110),q,pop(u,.05+i*.33,.22),70,f,INK,-.04+.04*i)
        label(c,'ELIGE UNA',540,290,pop(u,.0,.22),136,RED,WHITE,-.03)
    else:
        u=t-s[1];resta(c,t,'FF9F7A','FFE0C0');ami(c,640,1540,t,1.3,L=(-170,-170),R=(130,-110),bL=-30,eyes='half',mouth='line',look=(-.3,-.6));mesa(c,540,1300,960)
        for i in range(6):el(c,850,1262-i*26,120,26,[WHITE,hx('CDEBFA')][i%2],9)
        poly(c,[(200,1250),(420,1250),(390,1120),(230,1120)],hx('F2A65C'),11);el(c,310,1110,112,50,hx('FFD86B'),11);el(c,310,1068,30,None,RED,8);el(c,310,1262,160,24,WHITE,9)
        label(c,'PLATO Nº 6',540,290,pop(u,.05),134,INK,WHITE,-.03)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('2B1638'),hx('5C2A5E'));rr(c,90,330,900,620,16,hx('FFF8E0'),16);c.save();c.new_path();c.rectangle(98,338,884,604);c.clip()
        L=['FIN','Luces: Pepe','Sonido: Merche','Bocadillos: Toño','Gracias por venir','(a los puntuales)']
        for i,q in enumerate(L):text(c,q,540,560+i*135-t*150,[150,80,80,80,84,70][i],INK if i else RED,maxw=820)
        c.restore();poly(c,[(0,1480),(0,1480)],None,0)
        flo(c,760,1480,t,1.0,L=(-120,-130),R=(70,-120),eyes='open' if t>1.4 else 'happy',mouth='grin' if t<1.4 else 'wavy',look=(-.6,-.7));poly(c,[(700,1110),(880,1110),(850,1290),(730,1290)],WHITE,11);[poly(c,[(730+i*50,1110),(755+i*50,1110),(758+i*36,1290),(738+i*36,1290)],RED,0) for i in range(3)];[el(c,715+i*34,1100-(i%2)*20,26,None,hx('FFF0B0'),7) for i in range(5)]
        for i in range(4):rr(c,-40+i*300,1330,250,260,60,hx('B3263A'),13)
        label(c,'¿ME PERDÍ ALGO?',540,210,pop(t,1.2,.25),104,RED,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('7FD0F0'),hx('E4F8FF'));cloud(c,250,420,.7,WHITE,8);floor(c,hx('8A93A6'),1250);rr(c,-30,1290,1140,60,0,YEL,10);x=180+u*520
        for j in range(2):
            a=x+j*640;rr(c,a,700,600,480,60,[GRN,hx('2F9A55')][j],14);[rr(c,a+50+i*180,780,140,160,20,hx('DFF6FF'),11) for i in range(3)];[el(c,a+130+i*340,1200,60,None,INK) for i in range(2)];line(c,[(a+10,1040),(a+590,1040)],22,YEL)
            if j==0:head(c,a+300,880,t,'open','line',k=.5,style='cap',look=(-1,0))
        rr(c,-30,1320,1140,400,0,hx('B9C0CF'),12)
        flo(c,270,1500,t,1.1,L=(-120,-50),R=(160,-330+30*sin(t*9)),bR=40,eyes='half',mouth='frown',look=(1,-.1));hx_,hy=270+176,1500-165-363+33*sin(t*9)
        poly(c,[(hx_,hy),(hx_+150,hy-60+26*sin(t*14)),(hx_+170,hy+50+26*sin(t*14+1)),(hx_+20,hy+60)],WHITE,10)
        for i in range(4):q=(t+i/4)%1;el(c,x-20-q*160,760-q*120,20+50*q,None,(1,1,1,1-q),0)
        label(c,'¡ADIÓS, TREN!',540,290,pop(u,.05),128,YEL,INK,-.03)
    else:
        u=t-s[2];bg(c,hx('FFC7DB'),hx('FFF0F5'));floor(c,hx('D98CA8'),1260);poly(c,[(560,430),(820,250),(1080,430)],WHITE,13);rr(c,590,430,500,840,10,hx('FFF6E5'),13);c.new_path();c.arc(840,900,140,pi,2*pi);c.line_to(980,1260);c.line_to(700,1260);c.close_path();fs(c,WOOD,13);el(c,840,560,56,None,hx('8FD8F5'),11)
        k=max(.25,1-u*.22);car(c,250+u*30,1230,WHITE,t,.55*k+.1);[line(c,[(100+u*30,1215),(40+i*14,1240+10*sin(t*20+i))],5) for i in range(2)]
        a=.35*sin(t*8);flo(c,600,1500,t,1.1,lean=.1,L=(20+70*sin(t*8),-120),R=(80+70*sin(t*8),-60),bL=30,bR=20,eyes='half',mouth='frown',look=(0,.9))
        with at(c,600+66+77*sin(t*8),1290,1,-.2*sin(t*8)):line(c,[(0,-190),(0,150)],30);line(c,[(0,-190),(0,150)],13,hx('D9A05A'));poly(c,[(-60,150),(60,150),(90,235),(-90,235)],YEL,11)
        for i in range(60):x=(i*173)%1000+40;y=1420+(i*71)%100;line(c,[(x,y),(x+14,y-7)],13);line(c,[(x,y),(x+14,y-7)],8,WHITE)
        for i in range(14):q=(t*1.6+i*.21)%1;x=720+(i*37)%260*q;y=1440-sin(q*pi)*170;line(c,[(x,y),(x+14,y-9)],14);line(c,[(x,y),(x+14,y-9)],8,WHITE)
        label(c,'¡VIVAN LOS NOVIOS!',540,250,pop(u,.1),104,hx('FF5C8A'),WHITE,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('2FAE9A'),hx('BDF0DF'));rays(c,540,900,WHITE,t,al=.18)
        P=[(200,1020,hx('F2C6A0'),hx('F2C84B'),'melena',hx('E0588A')),(880,1000,hx('E0A070'),hx('4A2C1A'),'flat',hx('3C8FD9')),(540,1080,ASK,AHR,'curly',AJ)]
        for i,(x,y,sk,h,st,f) in enumerate(P):
            c.new_path();c.move_to(x-170,2050);c.curve_to(x-180,y+150,x-60,y+130,x,y+130);c.curve_to(x+60,y+130,x+180,y+150,x+170,2050);c.close_path();fs(c,f,13);head(c,x,y,t,'half','line',k=1.25,skin=sk,hair=h,style=st,beard=i==2,look=(sin(t*3)*.0,-.6),r=.08*sin(t*6+i))
        label(c,'OTRA VEZ...',540,330,pop(t,.05,.22),140,INK,YEL,-.03)
    elif t<5.0:
        bg(c,hx('3B4FC0'),hx('A9B8FF'));dots(c,hx('4A5FD0'));k2=pop(t,2.75,.25);k1=pop(t,s[1],.25)
        label(c,'LA CENA',300,360,k1,84,WHITE,INK,-.03);relojd(c,740,360,'21:00',INK,k1,120,WHITE)
        label(c,'A ÉL LE DICEN',300,700,k2,64,YEL,INK,.03);relojd(c,740,700,'20:00',INK,k2,120,YEL)
        for i,x in enumerate((160,900)):head(c,x,1250,t,'angry' if i else 'happy','grin',k=.95,skin=[ASK,hx('F2C6A0')][i],hair=[AHR,hx('F2C84B')][i],style=['curly','melena'][i],beard=i==0,look=(1-2*i,0))
        bubble(c,540,1000,420,140,(-200,130),'Shhh...',pop(t,3.3,.25),90)
    else:
        u=t-5.0;resta(c,t,'FFD166','FFF1C4');puerta(c,540,1480,520,1040,RED,1);flo(c,560,1480,t,1.25,L=(-150,-280),R=(150,-280),bL=50,bR=-50,eyes='happy',mouth='grin');relojd(c,540,290,'22:00',INK,pop(u,.0,.2)*(1+.04*sin(t*20)),150,RED,-.03)
def acordeon(c,x,y,w,t,k=1):
    with at(c,x,y,k):
        n=11;c.save()
        P=[(-w/2+w*i/n,-150-(26 if i%2 else 0)-30*sin(pi*i/n)) for i in range(n+1)]+[(w/2-w*i/n,150+(26 if (n-i)%2 else 0)+10*sin(pi*i/n)) for i in range(n+1)]
        poly(c,P,hx('FFE3B0'),12);[poly(c,[P[i],P[i+1],P[2*n-i],P[2*n+1-i]],[hx('F2A93B'),hx('FFE3B0')][i%2],8) for i in range(n)];c.restore()
        for e in(-1,1):rr(c,e*w/2-(110 if e<0 else 0),-175,110,350,24,hx('B3263A'),13);[el(c,e*(w/2+56),-110+i*56,17,None,WHITE,7) for i in range(5)]
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('F2743B'),hx('FFD28A'));rays(c,540,900,WHITE,t,16,.4,.2);c.new_path();c.move_to(200,2050);c.curve_to(180,1230,380,1200,540,1200);c.curve_to(700,1200,900,1230,880,2050);c.close_path();fs(c,SHI,13);fhead(c,540,960,t,2.1,.05*sin(t*10),eyes='wide',mouth='wavy',look=(0,.3));[text(c,'?',x,y+14*sin(t*10+i),200,WHITE,12) for i,(x,y) in enumerate(((150,560),(930,540),(140,1250),(940,1240)))]
    else:
        u=t-s[1];bg(c,hx('E0588A'),hx('FFD0DE'));rays(c,540,980,WHITE,t,18,.3,.2);floor(c,hx('93305A'))
        w=250+430*cl((u-.9)/2.2)+40*sin(t*7);flo(c,540,G,t,1.2,L=(-(w/2+30)/1.2,-120),R=((w/2+30)/1.2,-120),bL=40,bR=-40,eyes='happy' if u<1.9 else 'wide',mouth='grin' if u<1.9 else 'o')
        acordeon(c,540,1120,w,t,.9);[el(c,540+e*(w*.45+50),1110,36,None,SK) for e in(-1,1)]
        n=5 if u<1.1 else int(5+45*cl((u-1.1)/2.3))
        label(c,f'{n} MINUTOS',540,300,pop(u,.05)*(1+(.03*sin(t*24) if n>5 else 0)),150,YEL if n<15 else RED,INK if n<15 else WHITE,-.03)
        for i in range(3):q=(t*.8+i/3)%1;note(c,[170,900,800][i],800-q*260,1.7,hx('93305A'))
def s6(c,t,s):
    if t<s[1]:
        bg(c,MINT,hx('EAFBF3'));floor(c,hx('3B8F70'));flo(c,540,G+40,t,1.3,L=(-170,-230),R=(170,-230),bL=-50,bR=50,eyes='happy',mouth='smile',hr=.1*sin(t*5));clock(c,870,560,110,2*pi*9.2/12,2*pi*.2+t*2);label(c,'SOLO UN POCO',500,290,pop(t,.1,.25),120,WHITE,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('3A3468'),hx('9A8AD8'))
        K=ease(u,1.9,.6);a=-.30*K+.03*sin(t*4)*(1-K)
        rr(c,515,640,50,820,14,hx('D9A441'),12);rr(c,330,1420,420,60,20,hx('D9A441'),12)
        with at(c,540,650,1,a):rr(c,-360,-22,720,44,20,YEL,12)
        el(c,540,650,42,None,RED,12)
        for e in(-1,1):
            X=540+e*345*cos(a);Y=650+e*345*sin(a)
            for d in(-1,1):line(c,[(X,Y),(X+d*125,Y+360)],9)
            if e<0:
                clock(c,X,Y+215,130,t*3,t*12,WHITE,YEL)
            else:el(c,X,Y+318,34,None,WHITE,9);line(c,[(X,Y+318),(X,Y+298)],7);line(c,[(X,Y+318),(X+13,Y+318)],7)
            c.new_path();c.arc(X,Y+355,145,0,pi);c.close_path();fs(c,YEL,12)
        k=pop(u,1.9,.3);label(c,'MI TIEMPO',265,1420,k,72,RED,WHITE,-.03);label(c,'TU TIEMPO',835,1260,pop(u,2.9,.3),72,WHITE,INK,.03)
        if u<1.9:
            bg(c,hx('3A3468'),hx('9A8AD8'));floor(c,hx('262150'));ami(c,540,G+60,t,1.3,L=(-90,-120),R=(90,-120),bL=60,bR=-60,eyes='half',mouth='frown',look=(0,.5));cloud(c,540,455,1.4,WHITE,10);[el(c,620+i*26,800-0+i*-0+i*38-40,18-i*4,None,WHITE,8) for i in range(0)];clock(c,540,455,95,t,t*9)
            label(c,'EL QUE ESPERA',540,215,pop(u,.05,.25),112,INK,WHITE,-.03)
        else:label(c,'LO QUE ÉL OYE',540,290,1,112,INK,WHITE,-.03)
def mini(c,x,y,r,t,i=0):
    clock(c,x,y,r,t*2+i,t*9+i,WHITE,[YEL,hx('9CF08A'),hx('FF8FB0')][i%3])
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('F2A93B'),hx('FFE9B5'));floor(c,hx('B5702A'));ami(c,330,G+70,t,1.35,pants=hx('4A3B5C'),L=(-110,-50),R=(100,-240),bR=90,eyes='wide',mouth='o',look=(.9,-.2))
        with at(c,330,G+70,1.35):rr(c,20,-235,88,86,14,hx('C98E12'),9);line(c,[(20,-212),(108,-212)],6)
        for i in range(7):
            q=(t*.62+i/7)%1;x=lerp(420,1150,q);y=1120-sin(q*pi*.9)*480;mini(c,x,y,58,t,i)
            for e in(-1,1):line(c,[(x+e*50,y-20),(x+e*100,y-60+34*sin(t*26))],20);line(c,[(x+e*50,y-20),(x+e*100,y-60+34*sin(t*26))],9,WHITE)
        label(c,'SU TIEMPO VUELA',540,290,pop(t,.3),112,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('2A7FB8'),hx('BFE6F8'));floor(c,hx('1C5A86'));flo(c,540,G+70,t,1.3,L=(-60,-130),R=(60,-130),bL=70,bR=-70,eyes='wide',mouth='wavy',look=(0,.9),sweat=True)
        cx,cy=540,1090;c.new_path();c.arc(cx,cy,150,0,pi);c.close_path();fs(c,SK,13);h=max(.05,1-u/1.9);c.new_path();c.move_to(cx-140,cy);c.curve_to(cx-60,cy-190*h,cx+60,cy-190*h,cx+140,cy);c.close_path();fs(c,ARE,11)
        for i in range(30):q=(t*1.7+i*.137)%1;el(c,cx-110+(i*47)%220,cy+120+q*300,9,None,ARE,5)
        el(c,540,G+70,120+130*cl(u/1.5),30+30*cl(u/1.5),ARE,11);label(c,'SE ESCAPA',540,290,pop(u,.05),140,INK,ARE,-.03)
def s8(c,t,s):
    if t<s[1]:
        u=max(0,t-.9);bg(c,hx('58B4F0'),hx('DDF4FF'));el(c,540,820,420,None,WHITE,18);el(c,540,820,370,None,hx('FFF5DC'),8)
        for i in range(12):q=i*pi/6;line(c,[(540+325*cos(q),820+325*sin(q)),(540+355*cos(q),820+355*sin(q))],14)
        b=-t*3.4;line(c,[(540,820),(540+300*sin(b),820-300*cos(b))],22);a=b/12+2*pi*.75;line(c,[(540,820),(540+190*sin(a),820-190*cos(a))],30);el(c,540,820,26,None,RED)
        c.new_path();c.arc(540,820,470,1.15*pi,1.62*pi);fs(c,None,46);c.new_path();c.arc(540,820,470,1.15*pi,1.62*pi);fs(c,None,24,ORG);poly(c,[(70,640),(190,670),(95,770)],ORG,12)
        floor(c,hx('2A6FA8'),1400);flo(c,lerp(820,360,cl(t/3)),1480,t,.78,legs='walk',spd=-9,L=(-110,-90),R=(110,-90),eyes='open',mouth='whistle',look=(1,0))
        label(c,'1. CUENTA HACIA ATRÁS',540,240,pop(t,1.0),90,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FFB36B'),hx('FFEBCB'));D=[(0.0,'21:00','LLEGO',RED),(1.1,'20:30','SALGO',hx('3C8FD9')),(2.35,'20:00','ME DUCHO',GRN)]
        for i,(a,h,q,f) in enumerate(D):
            k=pop(u,a,.28);x=720-i*170;y=480+i*330
            if k>0:
                with at(c,x,y,k):rr(c,-330,-95,660,190,34,WHITE,13);rr(c,-330,-95,290,190,34,f,13);text(c,h,-185,0,104,WHITE,maxw=250);text(c,q,140,0,80,INK,maxw=320)
            if i and k>0:line(c,[(x+230,y-230),(x+230-0,y-120)],30);line(c,[(x+230,y-230),(x+230,y-120)],14,YEL);poly(c,[(x+190,y-140),(x+270,y-140),(x+230,y-98)],YEL,10)
        n=sum(u>a for a,*_ in D)-1;yy=[620,950,1480][max(n,0)]
        flo(c,870 if n<2 else 860,1500,t,.8,L=(-110,-60 if n<1 else -200),R=(110,-60),eyes='open' if n<2 else 'happy',mouth='o' if n<2 else 'grin',look=(-.7,-.8))
        label(c,'DEL FINAL AL PRINCIPIO',540,240,pop(u,.1),84,INK,WHITE,-.02)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('7AC8F2'),hx('E3F6FF'));[cloud(c,x,(y-t*260)%1100+150,.6,WHITE,8) for x,y in((200,500),(880,800),(300,1100))] if t<1.0 else [cloud(c,x,y,.6,WHITE,8) for x,y in((190,520),(900,640))]
        floor(c,GRN,1420);q=cl(t/1.0);sq=max(0,1-abs(t-1.08)*5);b=abs(sin(max(0,t-1.1)*5))*120*math.exp(-1.6*max(0,t-1.1)) if t>1.1 else 0
        h=300-110*sq;c.new_path();c.move_to(130,1440);c.curve_to(60,1440-h*.5,90,1440-h,200,1440-h*.95);c.curve_to(400,1440-h*1.15,680,1440-h*1.15,880,1440-h*.95);c.curve_to(990,1440-h,1020,1440-h*.5,950,1440);c.curve_to(700,1470,380,1470,130,1440);c.close_path();fs(c,hx('FF8FB0'),14)
        for x,y in((130,1440-h*.9),(950,1440-h*.9)):el(c,x,y,26,None,YEL,9)
        text(c,'10 MINUTOS',540,1335+30*sq,130,WHITE,11)
        y=lerp(300,1180,q*q)-b
        with at(c,540,y+20,1,.0 if t>1 else t*5):flo(c,0,120 if t<1 else 60,t,.85,legs='sit' if t>1 else 'stand',L=(-170,-260),R=(170,-260),eyes='wide' if t<1.05 else 'happy',mouth='o' if t<1.05 else 'grin')
        label(c,'2. UN COJÍN',540,250,pop(t,.95),124,GRN,WHITE,-.03)
    elif t<s[1]+1.15:
        bg(c,hx('5B6478'),hx('B8C2D6'));u=t-s[1];line(c,[(700,1000),(700,1500)],70);line(c,[(700,1000),(700,1500)],46,GREY);rr(c,540,420,320,720,60,hx('2F3340'),14)
        for i,f in enumerate((RED,hx('6B5A1E'),hx('1F5A35'))):el(c,700,545+i*225,92,None,f,11)
        for e in(-1,1):el(c,700+e*34,530,20,24,WHITE,7);el(c,700+e*34-8,534,9,None,INK,0)
        c.new_path();c.arc(700,572,28,.1*pi,.9*pi);fs(c,None,9)
        flo(c,270,1500,t,1.1,L=(-110,-50),R=(110,-50),eyes='half',mouth='line',look=(.9,-.8));label(c,'SEMÁFORO',540,270,pop(u,.0,.22),120,RED,WHITE,-.03)
    elif t<s[1]+1.85:
        u=t-s[1]-1.15;bg(c,hx('4A5A80'),hx('93A5C8'));cloud(c,540,480,1.9);floor(c,hx('35425F'))
        for i in range(26):q=(t*2+i*.37)%1;x=(i*97)%1060;line(c,[(x,560+q*900),(x-14,610+q*900)],9,hx('BDE4FF'))
        flo(c,540,G+60,t,1.15,L=(-110,-50),R=(165,-210),bR=-40,eyes='open',mouth='smile');hxx,hy=540+190,G+60-172-241
        line(c,[(hxx,hy+60),(hxx,hy-330)],20);el(c,hxx,hy,29,None,SK,9);hy-=70;c.new_path();c.arc(hxx-90,hy-220,320,pi,2*pi);c.close_path();fs(c,YEL,13);[line(c,[(hxx-90,hy-540),(hxx-90+e*130,hy-222)],8) for e in(-1,1)]
        label(c,'LLUVIA',540,250,pop(u,.0,.22),136,hx('2F6FB5'),WHITE,.03)
    else:
        u=t-s[1]-1.85;bg(c,hx('E98A52'),hx('FFDDB8'));floor(c,hx('93482A'));flo(c,800,G+60,t,1.05,L=(-90,-50),R=(90,-50),eyes='half',mouth='line',look=(-.8,0),hr=.06*sin(t*9))
        guy(c,260,G+60,t,1.05,shirt=hx('6FB7A8'),pants=hx('6B5A4A'),tie=False,skin=hx('F2C6A0'),hair=hx('B9BEC9'),style='flat',must=True,L=(-130,-160+40*sin(t*12)),R=(150,-200+40*sin(t*10)),eyes='happy',mouth='talk')
        k=.5+.5*ease(u,0,1.6)
        bubble(c,540,530,900*k,370*k,(-220,250*k),'Y en 1987...\nbla, bla, bla,\nbla, bla...',1,100*k);label(c,'EL VECINO',540,255,pop(u,.05,.22),110,INK,YEL,-.02)
def calle(c,t,v=0):
    bg(c,hx('8AD4F5'),hx('E6F8FF'))
    for i in range(6):
        h=380+(i*137)%260;x=i*200-60;rr(c,x,1180-h,180,h+80,8,[hx('F2A07A'),hx('FFD98A'),hx('A8D8B0')][i%3],10);[rr(c,x+28+a*76,1180-h+40+b*110,46,60,6,hx('FFF8DC'),7) for a in(0,1) for b in range(int((h-60)/110))]
    floor(c,hx('C9CDD8'),1230);rr(c,-30,1420,1140,600,0,hx('5B606E'),12)
def s10(c,t,s):
    if t<2.35:
        bg(c,hx('E8413C'),hx('FF9F7A'));rays(c,540,940,WHITE,t,16,.3,.16)
        def p():chat(c,t,w=700);msg(c,20,-225,480,210,'¡Ya estoy\nllegando!',hx('9CF08A') if t<1.2 else hx('B9BEC9'),92)
        phone(c,540,930,680,980,1,.03*sin(t*26)*(t<1.5),WHITE,p);k=pop(t,1.1,.25)
        if k>0:
            with at(c,540,1090,k,.05*sin(t*8)):
                c.new_path();c.arc(0,-110,90,pi,2*pi);fs(c,None,64);c.new_path();c.arc(0,-110,90,pi,2*pi);fs(c,None,36,GREY);rr(c,-160,-110,320,260,36,YEL,14);[el(c,e*56,-10,24,28,WHITE,8) for e in(-1,1)];[el(c,e*56,-6,10,None,INK,0) for e in(-1,1)];[line(c,[(e*24,-44),(e*90,-62)],11) for e in(-1,1)];line(c,[(-40,76),(40,76)],12)
        label(c,'3. TODAVÍA NO',540,260,pop(t,.1),124,GRN,WHITE,-.03)
    elif t<s[1]:
        u=t-2.35;calle(c,t);head(c,170,1190,t,'wide','o',k=.75,style='melena',hair=hx('F2C84B'),skin=hx('F2C6A0'),look=(1,0));rr(c,70,1288,200,420,60,VI,12);head(c,930,1200,t,'wide','o',k=.75,style='flat',hair=INK,skin=hx('D99A6B'),look=(-1,0));rr(c,830,1298,200,420,60,GRN,12)
        mojado(c,540,1540,t,1.25,1,L=(-120,-60),R=(120,-250),bR=40,eyes='happy',mouth='grin');phone(c,540+150,1540-188-330,90,160,1,.1,hx('9CF08A'))
        label(c,'YA EN LA CALLE',540,270,pop(u,.05),116,INK,WHITE,-.03)
    else:
        u=t-s[1];calle(c,t);rays(c,540,1000,YEL,t,16,.4,.35);flo(c,540,1540,t,1.3*(.9+.1*pop(u,0,.25)),L=(-120,-60),R=(120,-250),bR=40,eyes='happy',mouth='grin');phone(c,540+156,1540-195-345,94,166,1,.1,hx('9CF08A'));[spark(c,x,y,60*abs(sin(t*8+i)),YEL) for i,(x,y) in enumerate(((190,760),(900,800),(240,1180)))]
        label(c,'¡VESTIDO!',540,290,pop(u,0,.2),150,GRN,WHITE,-.04)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('F7C86A'),hx('FFF0C8'));floor(c,hx('B5713F'));puerta(c,860,G,330,760,hx('C0392B'))
        flo(c,560,G+40,t,1.05,lean=.05,L=(-110,-50),R=(170,-150),eyes='wide' if t>1.7 else 'open',mouth='o' if t>1.7 else 'smile',look=(-1,.1) if t>1.7 else (1,0),hr=-.08 if t>1.7 else 0)
        k=pop(t,1.9,.25);planta(c,180,G+20,.95,t,'triste',(1,-.5))
        bubble(c,240,720,360,150,(-50,200),'¡Riégame!',pop(t,2.0,.22),76);bubble(c,640,560,420,150,(-120,-0+150),'¡Ordéname!',pop(t,2.5,.22),74,YEL);bubble(c,300,500,300,130,(-90,-0+100),'¡Mírame!',pop(t,2.95,.22),66,hx('9CF08A'))
        label(c,'4. EL MÁS DIFÍCIL' if t<1.75 else 'LA ÚLTIMA COSA',540,260,pop(t,.1) if t<1.75 else pop(t,1.75,.22),106 if t<1.75 else 118,GRN if t<1.75 else RED,WHITE,-.03)
    elif t<s[1]+1.55:
        u=t-s[1];bg(c,hx('8FD8C8'),hx('E6FAF3'));floor(c,hx('3B8F70'));planta(c,300,G+40,1.5,t,'feliz',(.6,-.8));clock(c,870,520,120,2*pi*.75+u*.5,u*6)
        flo(c,830,G+80,t,1.1,L=(-190,-230),R=(90,-60),bL=-20,eyes='happy',mouth='whistle')
        with at(c,590,990,.62*-1,.25 ,.62):
            regadera(c,0,0,1,t,False,.35)
        for i in range(9):q=(t*2+i/9)%1;el(c,390-(i*31)%110,930+q*190,9,14,AZ,5)
        label(c,'ES UN SEGUNDO',540,280,pop(u,.05,.25),116,WHITE,INK,-.03)
    else:
        u=t-s[1]-1.55;bg(c,hx('1E1B45'),hx('6A4BC4'));floor(c,hx('15123A'),1330);poly(c,[(440,130),(640,130),(1040,1330),(40,1330)],(1,.95,.6,.3),0);el(c,540,1340,500,90,(1,.95,.6,.45),0)
        saco(c,190,1240,1.0,'15 MIN',.05*sin(t*8));regadera(c,680,1270,1.35,t,True,.05*sin(t*14),False,(-1,0) if sin(t*5)>0 else (1,0));label(c,'¡EL LADRÓN!',540,290,pop(u,.0,.22)*(1+.03*sin(t*20)),150,RED,WHITE,-.04)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('F7C86A'),hx('FFF0C8'));floor(c,hx('B5713F'));o=ease(t,1.3,.3);puerta(c,790,G,420,860,hx('C0392B'),o);planta(c,230,G+30,1.35,t,'mal',(1,-.4))
        if t>1.3:flo(c,lerp(560,800,cl((t-1.5)/1.6)),G+40,t,1.0,legs='walk',spd=10,L=(-130,-230+20*sin(t*10)),R=(100,-90),bL=30,eyes='happy',mouth='grin')
        else:flo(c,600,G+40,t,1.1,L=(-170,-240+26*sin(t*18)),R=(100,-60),bL=30,eyes='open',mouth='talk',look=(-.9,.3))
        relojd(c,300,560,'20:30',INK,pop(t,1.9,.25),84,GRN,-.04);bubble(c,300,640,420,150,(120,0+150),'Luego te riego',pop(t,.15,.22),66) if t<1.7 else None
        label(c,'A SU HORA',540,270,pop(t,1.9),136,GRN,WHITE,-.03)
    elif t<s[1]+1.35:
        u=t-s[1];resta(c,t);rays(c,540,1000,YEL,t,18,.3,.3);flo(c,540,1560,t,1.35,L=(-150,-310),R=(150,-310),bL=50,bR=-50,eyes='happy',mouth='grin');poly(c,[(150,1480),(150,1330),(380,1330),(380,1220),(700,1220),(700,1370),(930,1370),(930,1480)],YEL,14);text(c,'1',540,1350,170,RED,10);text(c,'2',265,1410,90,INK);text(c,'3',815,1430,80,INK);label(c,'¡EL PRIMERO!',540,280,pop(u,.05),136,INK,YEL,-.03)
    else:
        u=t-s[1]-1.35;resta(c,t,'A8D8F0','E8F7FF','3C6E9A');flo(c,420,1540,t,1.3,L=(-60,-140),R=(75,-235),bL=50,bR=80,eyes='half',mouth='line',look=(.9,-.6));mesa(c,420,1310,720);el(c,620,1270,70,18,WHITE,8);poly(c,[(585,1266),(575,1180),(665,1180),(655,1266)],hx('BFE6F8'),9)
        rr(c,820,1120,190,400,30,RED,12);rr(c,790,1330,250,60,20,hx('B3263A'),12);clock(c,860,620,130,2*pi*.75+u*.1,u*2.2);bubble(c,330,0+500,540,170,(90,190),'¿Y este, dónde está?',pop(u,.3,.25),62)
        label(c,'LE TOCA ESPERAR',540,270,pop(u,.05,.25),112,RED,WHITE,-.03)
def s13(c,t,s):
    if t<s[1]:
        resta(c,t,'FFB36B','FFE7BF');puerta(c,800,1340,360,780,hx('2F8F83'),1);ami(c,800,1440,t,.95,L=(-120,-260),R=(120,-260),bL=40,bR=-40,eyes='wide',mouth='o',look=(-1,.2));flo(c,290,1560,t,1.15,L=(-90,-130),R=(140,-300+24*sin(t*14)),bR=40,eyes='happy',mouth='grin');mesa(c,290,1360,520);label(c,'¿ERES TÚ?',540,270,pop(t,.35,.25),140,WHITE,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('E0588A'),hx('FFD0DE'));rays(c,540,900,WHITE,t,16,.3,.2);j=12*sin(t*40)*(sin(t*6)>0);c.new_path();c.move_to(180,2050);c.curve_to(180,1230,330,1210,470,1210);c.curve_to(620,1210,760,1230,760,2050);c.close_path();fs(c,AJ,13)
        head(c,470,1000,t,'wide','wavy',k=1.7,skin=ASK,hair=AHR,style='curly',beard=True,look=(.9,0),r=.08);limb(c,(740,1560),(880+j,1120),-60,100,AJ);el(c,880+j,1040,80,None,ASK,12);rr(c,812+j,1110,136,54,14,hx('6B3F22'),10);clock(c,880+j,1010,92,2*pi*.75,0,WHITE,YEL)
        text(c,'tic?',900,780+10*sin(t*9),100,INK);label(c,'¿SE HA ROTO?',540,280,pop(u,.1),132,YEL,INK,-.03)
def corazon(c,f=RED):
    c.new_path();c.move_to(0,50);c.curve_to(-90,-10,-50,-70,0,-28);c.curve_to(50,-70,90,-10,0,50);c.close_path();fs(c,f,8)
def s14(c,t,s):
    if t<s[1]:
        resta(c,t,'FF9F7A','FFE9C9');rays(c,540,900,WHITE,t,16,.2,.25);flo(c,280,1560,t,1.25,L=(-110,-60),R=(150,-240+14*sin(t*6)),bR=40,eyes='happy',mouth='grin',look=(1,0));ami(c,800,1560,t,1.25,L=(-150,-240+14*sin(t*6)),R=(110,-60),bL=-40,eyes='happy',mouth='grin');mesa(c,540,1370,1000)
        y=1560-188-300-40+17*sin(t*6)
        for e in(-1,1):rr(c,540+e*66-46,y-70,92,130,16,[hx('FFD86B'),hx('FF9F43')][e>0],11);rr(c,540+e*66-46,y-84,92,36,14,WHITE,8)
        with at(c,540,640,pop(t,.9,.3)*(2.2+.15*sin(t*9))):corazon(c)
        label(c,'CUIDA A QUIEN ESPERA',540,270,pop(t,.35),96,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('2FAE9A'),hx('C4F3E4'));rays(c,540,900,WHITE,t,18,.25,.2)
        flo(c,540,1600,t,1.25,L=(-110,-50),R=(0,-160),bR=-80,eyes='open',mouth='smile',look=(0,0))
        with at(c,540,1230,1):el(c,0,0,52,None,SK,11);el(c,0,0,26,None,hx('E8A070'),7)
        for i,(q,x,y,f) in enumerate((('5',190,620,YEL),('15',880,620,hx('9CF08A')),('30',170,980,hx('FF8FB0')),('NI UNO',880,980,WHITE))):
            k=pop(u,.75+i*.28,.25)
            if k>0:
                with at(c,x,y+10*sin(t*4+i),k,.05*sin(t*3+i)):el(c,0,0,140,None,f,13);text(c,q,0,-8 if i<3 else 0,120 if i<3 else 66,INK,maxw=230);text(c,'min',0,66,46,INK) if i<3 else None
        label(c,'¿Y TÚ?',540,270,pop(u,.05)*(1+.02*sin(t*6)),180,YEL,INK,-.04);label(c,'¿CUÁNTOS MINUTOS?',540,1440,pop(u,.8),90,INK,WHITE,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
