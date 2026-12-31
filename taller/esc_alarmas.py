from kit import *
import kit
from esc import floor,G
KEY=set('alarmas siete suspira negocia despertador cinco minutos pierde corriendo calcetines ascensor revés perchero respuesta mañana noche anterior capítulo perro malo dormir cargar móvil diez primero acostarte función segundo lejos cama difícil tercero quince semana interruptor cuarto cuesta ventana agua muévete seis séptima canta derecho tiempo tú'.split())
SH=hx('9AD1F5');SK=hx('E6AC7C');HR=hx('33253F');CAP=hx('4456D6');BAND=hx('FFD65A');WOOD=hx('9A5A30');WOOD2=hx('6E3D20');LILA=hx('8C5BD6')
COLS=[hx('E8413C'),hx('F58A2B'),hx('3DB865'),hx('2FB5C9'),hx('8C5BD6'),hx('F06AA0'),hx('FFC928')]
_poly=kit.poly;_head=kit.head
def nube(c,x,y,k):
    for a,b,r in((-13,3,11),(0,-5,14),(13,3,11)):el(c,x+a*k,y+b*k,r*k,None,WHITE,0)
def _pij(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        for x,y in((-56,-150),(56,-120),(-60,-70),(60,-40),(-48,-12),(46,-172)):nube(c,x,y,1)
        line(c,[(0,-190),(0,8)],7)
        for y in(-140,-85,-30):el(c,0,y,9,None,WHITE,5)
        for e in(-1,1):_poly(c,[(0,-180),(e*52,-216),(e*62,-168)],WHITE,8)
        return
    _poly(c,p,f,lw,st,close)
def thead(c,x,y,t,k=1,r=0,cap=True,**q):
    q={**dict(skin=SK,hair=HR,beard=True),**q,'style':'none'}
    _head(c,x,y,t,k=k,r=r,**q)
    with at(c,x,y,k,r):
        poly(c,[(-124,-20),(-150,-70),(-128,-82),(-150,-140),(-104,-134),(-100,-196),(-52,-160),(-20,-222),(14,-166),(66,-204),(80,-150),(136,-152),(122,-96),(152,-70),(123,-20),(98,-72),(60,-92),(20,-78),(-20,-98),(-60,-78),(-98,-72)],HR)
        if cap:
            w=16*sin(t*4)
            c.new_path();c.move_to(-124,-92);c.curve_to(-110,-250,30,-290,130,-240);c.curve_to(215,-200,225,-120,214+w,-40);c.curve_to(180,-110,150,-140,124,-92);c.close_path();fs(c,CAP)
            for a,b in((-60,-150),(20,-190),(70,-135),(150,-185),(0,-128)):spark(c,a,b,19,BAND,0)
            rr(c,-140,-116,280,54,27,BAND);el(c,214+w,-30,34,None,BAND,10)
def teo(c,x,y,t,k=1,cap=True,**h):
    kit.poly=_pij
    kit.head=lambda c,x,y,t,k=1,r=0,**q:thead(c,x,y,t,k,r,cap,**q)
    if h.get('tie') is False or 'shirt' in h:h.setdefault('tie',False)
    try:guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('5FA8DA'),skin=SK,hair=HR),**h})
    finally:kit.poly=_poly;kit.head=_head
def alarma(c,x,y,k,t,col=RED,cara='feliz',ring=False,r=0,ky=1,look=(0,0),legs=True,gafas=False,seed=0):
    """despertador con cara; (x,y)=centro. Las agujas son el bigote"""
    if k<=0:return
    j=9*sin(t*55+seed) if ring else 0
    with at(c,x+j,y,k,r+(.05*sin(t*48+seed) if ring else 0),k*ky):
        if legs:
            for e in(-1,1):line(c,[(e*70,110),(e*105,175)],34);line(c,[(e*70,110),(e*105,175)],16,GREY)
        line(c,[(0,-130),(0,-205)],20)
        el(c,(22*sin(t*55) if ring else 0),-212,24,None,GREY,9)
        for e in(-1,1):
            with at(c,e*84,-138,1,e*.6):c.new_path();c.arc(0,0,62,pi,2*pi);c.close_path();fs(c,YEL,11)
        el(c,0,0,150,None,col,13);el(c,0,0,116,None,CREAM,9)
        for i in range(12):
            q=i*pi/6;line(c,[(100*cos(q),100*sin(q)),(108*cos(q),108*sin(q))],6)
        if gafas:
            for e in(-1,1):rr(c,e*46-40,-50,80,56,20,INK,6);line(c,[(e*46-20,-36),(e*46-4,-36)],8,WHITE)
            line(c,[(-20,-34),(20,-34)],12)
        else:
            for e in(-1,1):
                if cara in('dorm','canta'):c.new_path();c.arc(e*46,-26,24,*((.1*pi,.9*pi) if cara=='dorm' else (1.1*pi,1.9*pi)));fs(c,None,10)
                else:
                    el(c,e*46,-24,32,36,WHITE,8);el(c,e*46+look[0]*14,-20+look[1]*14,12,None,INK,0)
                    if cara=='cansado':
                        poly(c,[(e*46-36,-64),(e*46+36,-64),(e*46+34,-20),(e*46-34,-20)],col,7);c.new_path();c.arc(e*46,10,24,.15*pi,.85*pi);fs(c,None,6)
                    if cara=='enfado':line(c,[(e*14,-52),(e*82,-78)],14)
        line(c,[(0,28),(-50,16)],13);line(c,[(0,28),(62,14)],11);el(c,0,28,10,None,RED,5)
        c.new_path()
        if cara in('grito','canta'):el(c,0,68,26,22+8*abs(sin(t*9)),hx('7A1F2B'),8)
        elif cara=='cansado':
            if cl(ky)<.95:el(c,0,66,15,13,hx('7A1F2B'),8)
            else:c.arc(0,88,24,1.15*pi,1.85*pi);fs(c,None,9)
        elif cara in('enfado','triste'):c.arc(0,90,26,1.15*pi,1.85*pi);fs(c,None,9)
        else:c.arc(0,42,34,.15*pi,.85*pi);fs(c,None,9)
def ondas(c,x,y,t,r0=190,col=YEL):
    for i in range(3):
        q=(t*2.2+i/3)%1
        for e in(-1,1):c.new_path();c.arc(x,y,r0+q*90,(-.35 if e>0 else pi-.35),(.35 if e>0 else pi+.35));c.set_source_rgba(*col,1-q);c.set_line_width(16);c.stroke()
def digital(c,x,y,k,s,t,col='FF5A4D'):
    if k<=0:return
    with at(c,x,y,k):rr(c,-190,-85,380,170,34,hx('2A2733'),13);text(c,s,0,0,128,hx(col) if (t*2)%1<.8 else hx('8C2F2A'))
def noche(c,a='2B2A66',b='6A5BB8',luna=(860,420)):
    bg(c,hx(a),hx(b))
    for i in range(16):spark(c,(i*397+60)%1080,(i*i*97+i*53)%640+130,8+(i%3)*4,WHITE,0)
    if luna:el(c,*luna,85,None,hx('FFF1B8'));el(c,luna[0]-20,luna[1]-18,16,None,hx('EBD890'),0);el(c,luna[0]+28,luna[1]+22,11,None,hx('EBD890'),0)
def zz(c,x,y,t):
    for i in range(3):p=(t*.6+i/3)%1;text(c,'Z',x+p*150,y-p*260,60+p*70,WHITE,8)
def mano5(c,x,y,k,r=0):
    with at(c,x,y,k,r):
        rr(c,-62,90,124,420,40,SH)
        for a,h in((-.75,150),(-.3,205),(0,220),(.28,205)):
            with at(c,0,40,1,a):rr(c,-29,-h,58,h,29,SK)
        with at(c,40,70,1,1.05):rr(c,-29,-160,58,160,29,SK)
        rr(c,-88,-20,176,160,60,SK);rr(c,-60,-34,120,90,40,SK,0)
def perchero(c,x,y,k,t,ojo=0,taza_=False):
    with at(c,x,y,k):
        for e in(-1,0,1):line(c,[(0,-60),(e*130,0)],34)
        for e in(-1,0,1):line(c,[(0,-60),(e*130,0)],16,WOOD)
        line(c,[(0,-40),(0,-700)],42);line(c,[(0,-40),(0,-700)],22,WOOD)
        # abrigo
        c.new_path();c.move_to(-60,-560);c.curve_to(-190,-540,-190,-400,-170,-150);c.line_to(170,-150);c.curve_to(190,-400,190,-540,60,-560);c.close_path();fs(c,hx('B8884A'),12)
        poly(c,[(-60,-560),(0,-440),(60,-560),(105,-470),(0,-360),(-105,-470)],hx('8F6430'),10);line(c,[(0,-360),(0,-155)],8)
        for i in range(3):el(c,26,-320+i*60,12,None,INK,0)
        for e in(-1,1):rr(c,e*150-42,-520,84,300,40,hx('B8884A'))
        # sombrero
        el(c,0,-690,150,30,hx('4A3A5E'));c.new_path();c.move_to(-88,-700);c.curve_to(-90,-840,90,-840,88,-700);c.close_path();fs(c,hx('4A3A5E'));rr(c,-90,-732,180,32,6,RED,7)
        for e in(-1,1):line(c,[(0,-625),(e*80,-650)],26);line(c,[(0,-625),(e*80,-650)],11,WOOD)
        if ojo>0:
            el(c,-34,-612,24,28*ojo,WHITE,8);el(c,-40,-610,9,9*ojo,INK,0);c.new_path();c.arc(36,-608,22,1.1*pi,1.9*pi);fs(c,None,9)
            c.new_path();c.arc(0,-592,30,.15*pi,.85*pi);fs(c,None,9)
def perro(c,x,y,k,t,ficha=True,flip=1):
    """el perro del malo: capa, parche"""
    F=hx('8A6248')
    with at(c,x,y,k*flip,0,k):
        c.new_path();c.move_to(-60,-230);c.curve_to(-220,-160,-260,-40,-240+14*sin(t*6),0);c.line_to(180,0);c.curve_to(190,-90,130,-190,70,-230);c.close_path();fs(c,hx('7A1840'))
        c.new_path();c.move_to(-90,0);c.curve_to(-110,-230,110,-230,95,0);c.close_path();fs(c,F)
        for e in(-1,1):rr(c,e*50-38,-44,76,50,24,F)
        with at(c,0,-290,1,.05*sin(t*5)):
            el(c,0,0,135,115,F)
            for e in(-1,1):
                with at(c,e*122,-30,1,e*-.25):el(c,0,40,40,88,hx('5E3F2C'))
            el(c,0,42,72,52,hx('E3C3A0'));el(c,0,14,28,20,INK,0)
            el(c,48,-34,30,34,WHITE,8);el(c,44,-30,12,None,INK,0);line(c,[(14,-66),(88,-84)],14)
            line(c,[(-120,-60),(0,-104)],9);el(c,-50,-34,36,34,INK,0)
            c.new_path();c.arc(0,44,28,.1*pi,.9*pi);fs(c,None,8);poly(c,[(14,66),(34,60),(28,86)],WHITE,5)
        rr(c,-80,-196,160,34,16,RED,9)
        if ficha:el(c,0,-140,44,None,YEL,9);text(c,'P',0,-140,52,INK)
def tele(c,x,y,w,h,fn=None):
    rr(c,x-w/2,y-h/2,w,h,30,hx('2A2733'),14);rr(c,x-w/2+26,y-h/2+26,w-52,h-52,16,hx('8FD3F5'),7)
    c.save();c.new_path();c.rectangle(x-w/2+30,y-h/2+30,w-60,h-60);c.clip()
    if fn:fn()
    c.restore();rr(c,x-90,y+h/2,180,30,8,hx('2A2733'),9)
def cabecera(c,y,h=560,col=WOOD):
    rr(c,40,y-h,1000,h+400,90,col,15);rr(c,95,y-h+55,890,h,60,tuple(v*1.15 for v in col),8)
def bat(c,x,y,k,q,t,col=None):
    with at(c,x,y,k):
        rr(c,-150,-65,300,130,24,WHITE,13);rr(c,150,-28,26,56,8,INK,0);w=264*cl(q,.03)
        rr(c,-132,-47,w,94,12,col or (GRN if q>.4 else RED),0)
def hilera(c,t,n=7,y0=0):pass
def s1(c,t,s):
    d=s[1]+1.35
    if t<1.25:
        bg(c,hx('FF9F45'),hx('FFD98A'));rays(c,540,850,WHITE,t+1,16,.8,.3);cabecera(c,980)
        rr(c,150,760,780,420,120,WHITE)
        j=6*sin(t*50);thead(c,540+j,930,t,1.95,.04*sin(t*45),eyes='closed',mouth='wavy',brow=14)
        rr(c,-40,1210,1160,800,80,LILA);rr(c,-40,1190,1160,110,50,hx('C9AEF5'))
        for i,(x,y,k) in enumerate(((150,560,.8),(930,560,.8),(120,960,.75),(965,960,.75),(250,1330,.8),(540,1360,.85),(840,1330,.8))):
            ondas(c,x,y,t+i*.13,150,WHITE);alarma(c,x,y,k*(1 if t>.0 else 1),t,COLS[i],'grito',True,seed=i)
        label(c,'¿CUÁNTAS ALARMAS?',540,235,1+.03*sin(t*30),98,RED,WHITE,-.03)
    elif t<s[1]:
        u=t-1.25;h=(u*2.6)%1;n=min(2,int(u*2.6));im=h<.35
        bg(c,hx('E8413C') if im else hx('F2704B'),hx('FFB36B'));rays(c,540,1050,YEL,t,18,.4,.35);floor(c,hx('8E1F2A'),1250)
        teo(c,540,1400,t,1.25,legs='none',hand=False,L=(-95,-60) if n else (-84,-165),R=(95,-60) if not n else (84,-165),eyes='closed',mouth='wavy',hr=.05*sin(t*9))
        rr(c,60,1200,960,110,24,WOOD,14)
        for i in range(3):
            x=230+i*310;sm=i<n or (i==n and h>=.0)
            alarma(c,x,1110 if not sm else 1160,1.0,t,COLS[i+2],'dorm' if sm else 'grito',not sm,ky=.45 if sm else 1)
        x=230+n*310;y=1040-(0 if im else 130*sin((h-.35)/.65*pi));sg=1 if n else -1
        limb(c,(540+sg*108,1000),(x,y-50),-sg*90 if n!=1 else -110,44,SH);rr(c,x-90,y-70,200,120,54,SK,13);[line(c,[(x-45+i*45,y-10),(x-45+i*45,y+44)],8) for i in range(3)]
        if im:text(c,'¡PLAF!',[240,860,850][n],560,130,WHITE,12)
        label(c,'ZZZ... ¡CALLA!',540,235,1,110,INK,YEL,.03)
    elif t<d:
        u=t-s[1];bg(c,hx('3558C9'),hx('A9C2FF'));rays(c,540,850,WHITE,t,al=.15);floor(c,hx('22367F'))
        for r,(n,y) in enumerate(((4,1210),(3,830))):
            rr(c,70,y+165,940,46,12,WOOD)
            for i in range(n):
                q=i if r else i+3;x=(200+i*340) if n==3 else (165+i*250);alarma(c,x,y,(.98 if n==3 else .8)*pop(u,q*.1-.12,.2),t,COLS[q],'feliz' if q<6 else 'cansado',q<6,seed=q,legs=True)
        label(c,'TEODORO PONE 7',540,300,pop(u,-.1,.25),120,YEL,INK,-.03)
    else:
        u=t-d;su=t-(s[1]+2.75);bg(c,hx('5B6B94'),hx('B9C4DE'));floor(c,hx('3D4968'),1330);q=ease(t,s[1]+2.6,.6) if su>-.2 else 0
        shadow(c,540,1375,260);alarma(c,540,1040+90*q,1.95,t,COLS[6],'cansado',False,-.06+.05*sin(t*2),1-.22*q,look=(0,.8))
        if su>0:
            for i in range(4):
                p=cl(su*.9-i*.12);cloud(c,640+p*300,1200-p*(330+i*60),.25+p*.5,(.95,.97,1),8) if 0<p<1 else None
            text(c,'Aaay...',800,700-60*ease(su,.1,1),130,WHITE,11)
        label(c,'LA NÚMERO 7',540,300,1 if u<.0 else pop(u,-.1,.25),130,INK,YEL,-.03)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('3E8E7E'),hx('BFE8D8'));rr(c,150,420,780,330,20,WHITE,13);line(c,[(200,690),(400,640),(600,660),(880,470)],16,RED);text(c,'SUEÑO',380,510,90,INK);floor(c,hx('245A50'))
        teo(c,290,1470,t,1.15,legs='none',L=(-110,-60),R=(120,-150+20*sin(t*10)),eyes='half',mouth='talk',look=(.8,0))
        alarma(c,830,1010,1.15,t,RED,'enfado',False,look=(-.9,0));poly(c,[(815,1165),(845,1165),(860,1260),(830,1290),(800,1260)],hx('3C8FD9'),8)
        rr(c,20,1240,1040,90,18,WOOD,14);rr(c,110,1330,70,140,8,WOOD2);rr(c,900,1330,70,140,8,WOOD2)
        with at(c,540,1190+4*sin(t*20),1,-.05):rr(c,-105,-70,210,140,8,WHITE,9);[line(c,[(-75,-40+i*26),(70-i*20,-40+i*26)],7,GREY) for i in range(4)]
        label(c,'NEGOCIACIÓN DIARIA',540,260,pop(t,.05,.25),96,INK,YEL,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F2743B'),hx('FFD98A'));rays(c,540,850,WHITE,t,al=.25);cabecera(c,1080,480);rr(c,60,860,720,380,110,WHITE)
        thead(c,400,980,t,1.75,-.12,eyes='closed',mouth='talk');rr(c,-40,1260,1160,800,80,LILA);rr(c,-40,1240,1160,100,50,hx('C9AEF5'));mano5(c,880,1010+260*(1-ease(u,-.1,.3)),1.25,.08*sin(t*14))
        label(c,'¡5 MINUTOS MÁS!',540,300,pop(u,-.05,.25),114,RED,WHITE,-.04)
    else:
        u=t-s[2];bg(c,hx('4D7CF0'),hx('C6D8FF'));floor(c,hx('2C489E'));rr(c,110,400,860,320,24,INK,14)
        text(c,'TEODORO',320,480,82,YEL);text(c,'RELOJ',770,480,82,YEL);text(c,'214',320,610,170,GRN);text(c,'0',770,610,170,RED)
        shadow(c,540,G,230);alarma(c,540,1120,1.5,t,RED,'triste',False,.05*sin(t*5),look=(0,.8));a=.35*sin(t*7);limb(c,(740,1130),(850,1010),20,18,GREY)
        with at(c,850,1040,1,a):line(c,[(0,60),(0,-230)],18);c.new_path();c.move_to(0,-230);c.curve_to(80,-270,120,-190,200,-225);c.line_to(200,-90);c.curve_to(120,-60,80,-130,0,-95);c.close_path();fs(c,WHITE)
        for e in(-1,1):q=(t*1.1+(e>0)*.4)%1;el(c,540+e*85,1120+170*q,15,20,hx('6EC8F5'),6)
def etiqueta(c,x,y,k):
    with at(c,x,y,k,.06):rr(c,-44,-6,88,70,6,WHITE,8);text(c,'100 %',0,16,24,INK);line(c,[(-26,40),(26,40)],5,GREY)
def s3(c,t,s):
    a=s[1]+1.72
    if t<s[1]:
        bg(c,hx('FF6F61'),hx('FFD0A8'));floor(c,hx('A83A3A'))
        for i in range(8):x=(i*170-t*1700)%1360-140;line(c,[(x,560+(i*137)%760),(x+210,560+(i*137)%760)],13,(1,1,1,.7))
        teo(c,500,G,t,1.2,legs='walk',spd=24,lean=.2,L=(-160,-170+40*sin(t*24)),R=(160,-120-40*sin(t*24)),eyes='wide',mouth='o',sweat=True)
        digital(c,800,430,1,'08:57',t);label(c,'¡TARDE!',330,300,pop(t,.05,.25),150,YEL,INK,-.05)
    elif t<a:
        bg(c,hx('58C4C9'),hx('C9F5F0'))
        for i in range(7):
            for j in range(12):rr(c,i*165-20,j*150-10,150,138,12,hx('86D9DB'),0)
        floor(c,hx('E9F7FA'),1330)
        for e in(-1,1):
            x=540+e*150;rr(c,x-62,150,124,800,50,SK,14);rr(c,x-76,700,152,560,50,WHITE,14)
            c.save();c.new_path();c.rectangle(x-70,706,140,560);c.clip();[c.new_path() or c.rectangle(x-80,740+i*110,160,52) or fs(c,RED,0) for i in range(5)];c.restore();rr(c,x-76,700,152,560,50,None,14)
            rr(c,x-(150 if e<0 else 80),1200,230,130,60,RED,14)
        for i in range(26):q=(t*2.3+i*.37)%1;x=60+(i*137)%980;line(c,[(x,130+q*1250),(x,185+q*1250)],10,hx('3C8FD9'))
        el(c,540,1370,420,46,hx('8FD3F5'),9)
        label(c,'¡CON CALCETINES!',540,330,pop(t,s[1]+.25,.25),108,INK,WHITE,-.03)
    elif t<s[2]:
        u=t-a;bg(c,hx('8A93A6'),hx('CDD4E0'));rr(c,110,430,860,1010,16,hx('F4E2B8'),16);line(c,[(140,900),(940,900)],16,hx('B98A3A'))
        for e in(-1,1):guy(c,540+e*285,1420,t,.98,shirt=[hx('5A6BB8'),hx('57A86B')][e>0],skin=[hx('B87A4E'),hx('F4C9A4')][e>0],hair=[INK,hx('B9BEC8')][e>0],style=['flat','curly'][e>0],eyes='half',mouth='line',look=(-e*.9,.1),L=(-50,-60),R=(50,-60))
        teo(c,540,1440,t,1.1,L=(-150,-160),R=(110,-275+10*sin(t*16)),bR=50,eyes='wide',mouth='talk',look=(.5,.4))
        x,y=540+1.1*110,1440-1.1*425+10*sin(t*16);rr(c,x-60,y-60,120,110,30,hx('E0A35F'),10);el(c,x-46,y-40,26,None,hx('F4E2B8'),0)
        x,y=540-1.1*150,1440-1.1*310;rr(c,x-60,y-80,96,96,14,WHITE,10);[el(c,x-30+i*22,y-100-((t*3+i*.3)%1)*90,9,12,WOOD,5) for i in range(3)]
        rr(c,390,290,300,110,20,INK,12);text(c,'↓ '+str(max(0,4-int(u*2.6))),540,345,90,RED) if 0 else text(c,'PISO '+str(max(0,4-int(u*2.6))),540,345,76,hx('FF5A4D'))
        label(c,'DESAYUNO',540,200,pop(u,.05,.25),110,YEL,INK,-.03)
    else:
        u=t-s[2];z=lerp(1,1.0,u);bg(c,hx('F7C948'),hx('FFF0BF'));rays(c,540,900,WHITE,t,al=.4);floor(c,hx('B88A1E'));shadow(c,540,G,230)
        teo(c,540,G,t,1.45,cap=False,tie=False,shirt=hx('E86FA0'),pants=hx('3A3F6F'),L=(-135,-30),R=(135,-30),eyes='open' if u<1 else 'wide',mouth='grin' if u<1 else 'wavy',look=(0,.2 if u<1 else .9),sweat=u>1)
        y0=G-1.45*150
        for e in(-1,1):
            for i in range(6):line(c,[(540+e*118,y0-250+i*46),(540+e*142,y0-240+i*46)],7,WHITE)
        etiqueta(c,540,y0-268,1.5);line(c,[(860,860),(650,905)],26,RED);poly(c,[(615,912),(668,870),(680,935)],RED,8);label(c,'¡AL REVÉS!',540,290,pop(u,.55,.25),150,RED,WHITE,-.04)
def s4(c,t,s):
    m=t>=s[1];bg(c,hx('7BC4A4') if not m else hx('C9B27B'),hx('DDF5E6') if not m else hx('F2E6C4'));floor(c,hx('4A7F68') if not m else hx('8C7440'));rr(c,430,480,220,300,14,hx('F2E6C4') if not m else hx('E8D39A'),11);el(c,540,630,60,80,ORG,8)
    shadow(c,800,G,170);perchero(c,800,G,1.12,t)
    if not m:
        teo(c,300,G,t,1.15,cap=False,L=(-110,-60),R=(150,-300+34*sin(t*13)),bR=40,eyes='happy',mouth='grin',look=(.8,0));bubble(c,400,440,640,170,(-90,170),'¡Buenos días!',pop(t,.7,.25),92)
        label(c,'LUNES, 9:02',540,230,pop(t,.02,.2),104,INK,WHITE,-.03)
    else:
        u=t-s[1];teo(c,330,G,t,1.15,cap=False,L=(-130,-60),R=(110,-60),eyes='wide',mouth='line',look=(.9,-.2),hr=.09*ease(u,.5,.4));bubble(c,640,350,340,170,(130,120),'. . .'[:1+2*(int(u*3)%3)],pop(u,.0,.2),130)
        text(c,'cri... cri...',300,450,84,INK) if u>.7 and (u*2)%1<.75 else None
def solito(c,x,y,k,t,cara='triste'):
    with at(c,x,y,k):
        for i in range(12):
            q=i*pi/6+t*.4;poly(c,[(88*cos(q-.16),88*sin(q-.16)),(142*cos(q),142*sin(q)),(88*cos(q+.16),88*sin(q+.16))],ORG,8)
        el(c,0,0,96,None,YEL,11)
        for e in(-1,1):el(c,e*34,-14,19,23,WHITE,6);el(c,e*34,-10,8,None,INK,0)
        c.new_path()
        if cara=='triste':el(c,0,38,15,18,hx('7A1F2B'),7)
        else:c.arc(0,16,34,.12*pi,.88*pi);fs(c,None,9)
def s5(c,t,s):
    b=s[1]+2.35
    if t<b:
        bg(c,hx('FFC86B'),hx('FFF0C9'));cabecera(c,900,430);rr(c,-40,1180,1160,700,60,LILA);rr(c,120,880,840,330,110,WHITE)
        teo(c,330,1500,t,1.15,legs='none',lean=.18,L=(60,-170),R=(190,-150),eyes='wide',mouth='o' if t>.8 else 'wavy',look=(.8,.4),sweat=True)
        with at(c,720,1060-30*abs(sin(t*5)),1,-.12):rr(c,-230,-120,460,240,90,hx('E9F2FF'),13)
        label(c,'¿QUÉ LE PASA?' if t<s[1] else 'SE BUSCA MAÑANA',540,260,1 if t<s[1] else pop(t,s[1],.22),122 if t<s[1] else 104,INK,YEL,-.03)
    else:
        u=t-b;noche(c,luna=None);floor(c,hx('1B1A48'));x=430+110*u+8*sin(t*9);y=960+22*abs(sin(t*8))
        for i,e in enumerate((-1,1)):limb(c,(x+e*60,y+170),(x+e*90+50*sin(t*8+i*pi),G-20-40*max(0,sin(t*8+i*pi))),10*e,30,hx('4A3F8C'));rr(c,x+e*90+50*sin(t*8+i*pi)-40,G-54-40*max(0,sin(t*8+i*pi)),90,40,18,INK,8)
        # saco con el sol
        el(c,x-250,y-150,190,205,hx('B98A4A'));solito(c,x-250,y-330,.95,t);c.new_path();c.move_to(x-440,y-160);c.curve_to(x-430,y-260,x-70,y-260,x-62,y-160);c.curve_to(x-60,y+90,x-430,y+90,x-440,y-160);c.close_path();fs(c,hx('B98A4A'));rr(c,x-290,y-110,90,90,10,hx('E0A35F'),8)
        el(c,x+20,y,195,None,hx('FFF1B8'),13);el(c,x+90,y+90,22,None,hx('EBD890'),0);el(c,x-60,y+100,30,None,hx('EBD890'),0)
        rr(c,x-150,y-90,350,86,30,INK,0)
        for e in(-1,1):el(c,x+40+e*62,y-46,30,26,WHITE,0);el(c,x+52+e*62,y-46,11,None,INK,0)
        c.new_path();c.arc(x+50,y+40,52,.1*pi,.8*pi);fs(c,None,12);limb(c,(x-110,y+60),(x-150,y-190),-30,30,hx('FFF1B8'));el(c,x-150,y-195,28,None,hx('FFF1B8'))
        digital(c,540,470,pop(u,.2,.25),'23:00',t);label(c,'¡LA NOCHE ANTES!',540,250,pop(u,.0,.25),108,RED,WHITE,-.03)
def sofa(c,y,col=hx('D9573F')):
    rr(c,90,y-380,900,420,80,col,14);rr(c,130,y-130,820,190,50,tuple(min(1,v*1.13) for v in col),12)
    for e in(-1,1):rr(c,540+e*450-80,y-240,160,340,70,col,14)
def s6(c,t,s):
    if t<s[1]:
        noche(c,'35408F','8C7BD8',None);floor(c,hx('242B66'));el(c,540,900,520,None,(1,.9,.6,.14),0);sofa(c,1300);teo(c,540,1370,t,1.25,legs='none',L=(-140,-80),R=(130,-250+14*sin(t*8)),bR=40,eyes='open',mouth='talk',look=(0,.2))
        x,y=540+1.25*130,1370-1.25*400+14*sin(t*8);rr(c,x-22,y-170,44,130,18,SK,9)
        rr(c,90,1240,900,150,50,hx('E86A50'),13);digital(c,270,560,1,'23:00',t);label(c,'SOLO 1 CAPÍTULO',540,280,pop(t,.75,.25),108,GRN,WHITE,-.03)
    else:
        u=t-s[1];b=1.1;
        if u<b:
            bg(c,hx('14133A'),hx('2F2C6E'));k=.5+.5*sin(t*9);rays(c,540,1900,hx('8FD3F5'),t,14,.05,.10+.05*k);thead(c,540,960,t,2.3,.03*sin(t*3),eyes='wide',mouth='o',look=(0,.3))
            for e in(-1,1):
                c.new_path();c.arc(540+e*110,1000,74,.15*pi,.85*pi);fs(c,None,14,hx('8C5BD6'))
                for i in range(3):line(c,[(540+e*(150+i*14),870+i*40),(540+e*(180),880+i*40)],6,RED)
            digital(c,540,390,pop(u,-.05,.2),'01:00',t)
        else:
            v=u-b;bg(c,hx('1E1C4E'),hx('4A459C'));floor(c,hx('14133A'));
            def esc_():
                rays(c,540,760,hx('F06AA0'),t,16,.5,.5);perro(c,540,1080,1.55,t)
            tele(c,540,780,880,700,esc_);teo(c,300,1640,t,1.0,legs='none',L=(-90,-150),R=(150,-270),bR=30,eyes='wide',mouth='grin',look=(.6,-.7));bubble(c,700,1300,430,150,(-190,-20) if 0 else (-160,110),'¡Peluso!',pop(v,.5,.2),96)
            label(c,'EL PERRO DEL MALO',540,300,pop(v,.0,.25),100,YEL,INK,-.03)
def enchufe(c,x,y,k=1):
    with at(c,x,y,k):rr(c,-75,-95,150,190,26,WHITE,12);el(c,0,0,52,None,CREAM,9);[el(c,e*20,0,9,None,INK,0) for e in(-1,1)]
def s7(c,t,s):
    if t<s[1]:
        noche(c,'3B3F9E','9C8BE0',None);floor(c,hx('2A2C78'),1430);cabecera(c,1000,380);rr(c,60,1000,960,330,50,WHITE,14);rr(c,90,900,420,200,80,CREAM)
        thead(c,310,930,t,1.2,-.25,eyes='closed',mouth='smile');rr(c,360,1010,680,300,80,LILA);rr(c,360,1000,150,310,60,hx('C9AEF5'))
        curve(c,(700,1060),(760,700),(930,640),20,GREY,8);enchufe(c,930,560);bat(c,540,430,1.35,.15+.75*cl(t/1.6),t);zz(c,480,760,t);
        poly(c,[(550,365),(505,440),(540,440),(520,500),(585,420),(548,420)],YEL,8);label(c,'CARGANDO...',540,230,pop(t,.0,.2),110,GRN,WHITE,-.03)
    elif t<s[1]+2.0:
        u=t-s[1];bg(c,hx('FF8A5C'),hx('FFE0B0'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('B04A2A'))
        def f():
            for e in(-1,1):el(c,e*70,-80,46,52,WHITE,9);el(c,e*70,-70,16,None,INK,0)
            c.new_path();c.arc(0,90,44,1.15*pi,1.85*pi);fs(c,None,12);text(c,'4 %',0,200,130,RED)
        phone(c,400,960,470,800,1,.04*sin(t*20),hx('FFF5DC'),f);curve(c,(400,1360),(420,1480),(900,1200),20,GREY,8);enchufe(c,880,1130);clock(c,840,640,130,0,u*3.0);label(c,'¿10 MINUTOS?',540,260,pop(u,.1,.25),124,INK,YEL,-.03)
    else:
        u=t-s[1]-2.0;bg(c,hx('F2B84B'),hx('FFEBB8'));floor(c,hx('B07A1E'));q=ease(u,.7,.5);rr(c,90,1010,60,390,8,WOOD2);rr(c,930,1010,60,390,8,WOOD2)
        teo(c,540,1470+50*q,t,1.2,cap=False,legs='none',tie=False,shirt=hx('E86FA0'),L=(-150,-90),R=(150,-90),eyes='half' if u<.7 else 'closed',mouth='wavy',hy=130*q,hr=.22*q,look=(0,.8))
        rr(c,40,1230,1000,80,14,WOOD,14);el(c,540-60,1238,130,20,hx('A9DDF5'),7) if q>.8 else None
        bat(c,540,560,1.15,.04 if (t*3)%1<.6 else .0,t,RED);label(c,'SON LAS 11:00',540,270,pop(u,.05,.25),112,RED,WHITE,-.03)
        if q>.6:zz(c,740,1010,t)
def telon(c,q):
    """q=0 abierto, 1 cerrado"""
    w=lerp(110,560,q)
    for e in(-1,1):
        c.save();c.translate(540,0);c.scale(e,1)
        rr(c,560-w,330,w+80,1040,10,hx('C22B3B'),14)
        for i in range(1,5):line(c,[(560-w+w*i/5+20,350),(560-w+w*i/5+20,1350)],9,hx('8E1A2A'))
        c.restore()
    rr(c,-40,300,1160,110,10,hx('8E1A2A'),13)
    for i in range(8):c.new_path();c.arc(i*155,410,78,0,pi);c.close_path();fs(c,hx('C22B3B'),11)
def s8(c,t,s):
    if t<s[1]:
        noche(c,'3A2F7A','8A6BD0',(880,560));floor(c,hx('251D55'));shadow(c,540,G,240);ac=t>1.25
        r=t>2.5;x=540;y=1090-14*abs(sin(t*12)) if r else 1090;alarma(c,x,y,1.55,t,hx('2FB5C9'),'feliz' if not r else 'grito',r,0)
        with at(c,x-20,y-150,1.55,-.08):
            c.new_path();c.move_to(-120,-20);c.curve_to(-100,-180,30,-220,130,-170);c.curve_to(200,-130,200,-60,200,-10);c.curve_to(170,-70,140,-90,120,-20);c.close_path();fs(c,CAP);rr(c,-136,-44,272,50,25,BAND);el(c,200,0,30,None,BAND,9);[spark(c,a,b,17,BAND,0) for a,b in((-50,-90),(20,-120),(90,-80),(140,-130))]
        if r:ondas(c,540,y,t,330,YEL);digital(c,540,470,pop(t,2.5,.25),'23:00',t);label(c,'¡A LA CAMA!',540,1405,pop(t,3.0,.25),110,YEL,INK,.02)
        label(c,'1. ALARMA PARA ACOSTARTE',540,250,pop(t,.95,.25),82,GRN,WHITE,-.02) if ac else label(c,'¿QUÉ PUEDES HACER?',540,250,1,96,INK,WHITE,-.02)
    else:
        u=t-s[1];bg(c,hx('2A1540'),hx('5A2A6E'));el(c,540,900,430,None,(1,.95,.6,.35),0);rr(c,-40,1340,1160,700,0,WOOD,14);perro(c,540,1345,1.75,t);telon(c,ease(u,.35,.9))
        label(c,'¡SE ACABÓ!',540,880,pop(u,1.1,.25),160,YEL,INK,-.05)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('4C58B0'),hx('B4BCF5'));floor(c,hx('2D3580'))
        with at(c,-70,G-60,.72):cabecera(c,0,430);rr(c,60,-40,960,300,50,WHITE,14);thead(c,270,-110,t,1.15,-.1,eyes='open' if t>1.2 else 'closed',mouth='wavy',look=(.9,-.4));rr(c,330,-60,700,320,70,LILA)
        q=ease(t,.55,1.0);X=lerp(560,850,q);
        rr(c,700,840,330,550,14,WOOD,14);line(c,[(865,860),(865,1380)],9);[el(c,865+e*28,1110,12,None,YEL,6) for e in(-1,1)]
        alarma(c,X,lerp(1000,690,q)-160*sin(q*pi),.85,t,COLS[6],'feliz',t>1.9)
        if t>1.6:c.set_dash([26,22]);line(c,[(330,960),(480,760),(690,700)],14,WHITE);c.set_dash([])
        label(c,'2. LEJOS DE LA CAMA',540,260,pop(t,.05,.25),92,GRN,WHITE,-.03)
    else:
        u=t-s[1];h=u>1.75;bg(c,hx('FFB45C') if h else hx('6C7BE0'),hx('FFEFC2') if h else hx('C9D0FF'));rays(c,540,850,WHITE,t,al=.3) if h else None;floor(c,hx('B86A22') if h else hx('3A469E'))
        if not h:
            teo(c,lerp(120,520,cl(u/1.6)),G,t,1.12,legs='walk',spd=8,L=(150,-190),R=(175,-160),bL=10,bR=10,eyes='closed',mouth='wavy');rr(c,790,1130,250,270,10,WOOD,13);alarma(c,900,985,.85,t,COLS[6],'grito',True);ondas(c,900,985,t,150,WHITE);label(c,'¡DE PIE!',540,260,pop(u,.3,.25),140,INK,WHITE,-.03)
        else:
            v=u-1.75;teo(c,400,G,t,1.25,L=(-150,-290),R=(130,-290),bL=-40,bR=40,eyes='wide' if v<.5 else 'happy',mouth='grin',hy=-8*abs(sin(t*9)));alarma(c,850,1190,1.0,t,COLS[6],'feliz')
            label(c,'LO DIFÍCIL: HECHO',540,260,pop(v,.05,.25),102,GRN,WHITE,-.03);tick(c,850,780,90,pop(v,.6,.25),70)
def s10(c,t,s):
    b=s[1]+2.0
    if t<b:
        bg(c,hx('F58AB0'),hx('FFE0EA'));rays(c,900,1400,WHITE,t,al=.25)
        H_=['8:00','7:45','7:30','7:15'];P=[(150,830),(410,990),(670,1150),(930,1310)]
        for i,(x,y) in enumerate(P):rr(c,x-140,y,1300,1500,6,[hx('B04A75'),hx('9C3E68'),hx('88335B'),hx('742A4E')][i],13);text(c,H_[i],x-10,y+90,100,YEL if t>i*1.05+.3 else WHITE,8)
        q=max(0,t-.3)/1.05;i=min(3,int(q));f=cl((q-i)/.45) if i>0 else 1;j=max(0,i-1);x=lerp(P[j][0],P[i][0],f);y=lerp(P[j][1],P[i][1],f)-110*sin(f*pi)
        teo(c,x,y,t,.62,legs='stand',L=(-150,-160-60*sin(f*pi)),R=(150,-160-60*sin(f*pi)),eyes='open',mouth='smile',look=(.5,.6))
        label(c,'3. POCO A POCO',600,220,pop(t,.05,.25),112,GRN,WHITE,-.03)
        if t>s[1]:label(c,'-15 MIN POR SEMANA',550,390,pop(t,s[1]+.05,.25),88,INK,YEL,.02)
    else:
        u=t-b;on=u>.45 and (u*2.2)%1<.5;bg(c,hx('3FB8C9'),hx('D3F5F7'));floor(c,hx('22707C'));teo(c,540,G,t,1.45,L=(-160,-60),R=(160,-60),eyes='wide' if on else 'closed',mouth='o' if on else 'wavy',hy=-8 if on else 6)
        y=G-1.45*245;rr(c,430,y-120,220,300,26,WHITE,13);rr(c,480,y-60,120,180,16,hx('DDE3EC'),11);rr(c,480,y-60 if on else y+30,120,90,16,GRN if on else RED,11);X_(c,540,y+30,105,pop(u,1.15,.25),70)
        label(c,'NO ERES UN INTERRUPTOR',540,260,pop(u,.05,.25),88,RED,WHITE,-.03)
def s11(c,t,s):
    a=s[1]+2.35;b=a+1.25;d=b+.85
    if t<a:
        bg(c,hx('5A2A8C'),hx('C08BE8'));rays(c,540,900,WHITE,t,al=.12);floor(c,hx('361860'));rr(c,-40,1400,1160,600,0,hx('B02A3E'),13)
        alarma(c,330,1080,1.45,t,INK,'enfado',False,gafas=True);poly(c,[(290,1262),(330,1290),(290,1318)],RED,8);poly(c,[(370,1262),(330,1290),(370,1318)],RED,8)
        def f():
            for e in(-1,1):el(c,e*52,-60,36,42,WHITE,8);el(c,e*52-12,-56,13,None,INK,0)
            c.new_path();c.arc(0,70,34,1.15*pi,1.85*pi);fs(c,None,10);el(c,120*0+90,-190,40,None,RED,8);text(c,'99',90,-190,44)
        phone(c,850,1080+8*sin(t*18),320,560,1,.05*sin(t*9),hx('BDF4FF'),f)
        for x in(560,1040):line(c,[(x,1390),(x,1090)],30);line(c,[(x,1390),(x,1090)],14,YEL);el(c,x,1080,24,None,YEL,8)
        curve(c,(560,1130),(800,1330),(1040,1130),26,RED,8)
        if t<s[1]:label(c,'4. EL MÁS DIFÍCIL',540,260,pop(t,.02,.25),108,GRN,WHITE,-.03)
        else:label(c,'10 MIN SIN MÓVIL',540,260,pop(t,s[1],.25),114,INK,YEL,.03);bubble(c,380,620,560,160,(-40,190),'Tú no pasas.',pop(t,s[1]+.8,.25),84)
    elif t<b:
        u=t-a;bg(c,hx('E8A05C'),hx('FFE2B8'));floor(c,hx('9A5A30'));q=ease(u,.0,.4);rr(c,200,380,680,780,16,hx('8FD8F8'),16);c.save();c.new_path();c.rectangle(208,388,664,764);c.clip();rays(c,540,720,hx('FFF3B0'),t,16,.6,.8);solito(c,540,720,1.35,t,'feliz');el(c,540,1240,520,190,GRN);c.restore()
        for e in(-1,1):w=300*(1-q)+90*q;x=540+e*340;poly(c,[(x,380),(x-e*w*(1-2*q),340+40*(1-q)),(x-e*w*(1-2*q),1200-40*(1-q)),(x,1160)],hx('57A86B'),14)
        teo(c,540,1640,t,1.05,legs='none',L=(-230,-330),R=(230,-330),bL=-30,bR=30,eyes='happy',mouth='grin');label(c,'¡LUZ!',540,250,pop(u,.05,.2),150,YEL,INK,-.04)
    elif t<d:
        u=t-b;bg(c,hx('2F8FD8'),hx('BFE6FF'));[el(c,(i*211)%1080,1500-((t*500+i*170)%1300),16+i%3*8,None,(1,1,1,.4),0) for i in range(14)];thead(c,430,960,t,2.1,-.16,cap=False,eyes='happy',mouth='o')
        with at(c,730,1130,1.25,-1.0):poly(c,[(-90,-170),(90,-170),(70,150),(-70,150)],(.85,.96,1,.75),13);poly(c,[(-84,-70),(84,-120),(68,142),(-68,142)],hx('5BB8F0'),0)
        limb(c,(1120,1500),(800,1190),-40,70,SH);el(c,800,1180,62,None,SK,13);label(c,'¡AGUA!',540,280,pop(u,.0,.2),150,WHITE,hx('2468B0'),-.04)
    else:
        u=t-d;bg(c,hx('FF5C8A'),hx('FFD36B'));rays(c,540,900,WHITE,t,16,1.2,.35);floor(c,hx('B02A5C'));w=sin(t*13);teo(c,540,G-60*abs(w),t,1.3,cap=False,legs='stand',L=(-160,-210+130*w),R=(160,-210-130*w),bL=-40,bR=40,eyes='happy',mouth='grin',lean=.12*w,hr=-.12*w);[note(c,170+i*250,620+50*sin(t*7+i*2),2.2,WHITE) for i in range(4) if i not in(1,2)];label(c,'¡MUÉVETE!',540,270,pop(u,-.05,.2),150,INK,YEL,-.04)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('45C4F0'),hx('D6F6FF'));el(c,880,400,95,None,YEL);c.new_path();c.rectangle(-20,680,1140,400);fs(c,hx('2F8FD8'));c.new_path();c.rectangle(-20,860,1140,1100);fs(c,hx('F7D98A'),12)
        for i in range(6):
            x=200+(i%3)*340;y=960+(i//3)*350;k=pop(t,i*.06-.05,.25)
            if k>0:
                with at(c,x,y,k):poly(c,[(-120,40),(120,40),(150,150),(-150,150)],[WHITE,RED][i%2],10);[line(c,[(-60+j*60,45),(-75+j*75,145)],14,COLS[(i+3)%6]) for j in range(3)]
                alarma(c,x,y,.72*k,t,COLS[i],'feliz',False,.08*sin(t*3+i),gafas=True,legs=False)
        line(c,[(540,870),(540,540)],30);line(c,[(540,870),(540,540)],14,WOOD);c.new_path();c.arc(540,610,230,pi,2*pi);c.close_path();fs(c,RED,13);[poly(c,[(540,382),(540+a,610),(540+a+75,610)],WHITE,6) for a in(-190,-40,110)]
        label(c,'6 ALARMAS JUBILADAS',540,250,pop(t,.25,.25),92,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('3A1C6E'),hx('A04BC8'));poly(c,[(380,-20),(700,-20),(960,1400),(120,1400)],(1,.95,.6,.35),0);floor(c,hx('24104A'));[note(c,130+i*165,1000-((t*260+i*190)%620),2,YEL) for i in range(6) if i not in(2,3)]
        alarma(c,540,1080-24*abs(sin(t*9)),1.75,t,COLS[6],'canta',False,.09*sin(t*7));line(c,[(790,1390),(790,1190),(650,1150)],24);line(c,[(790,1390),(790,1190),(650,1150)],10,GREY);el(c,640,1145,36,None,INK)
        label(c,'¡LA NÚMERO 7!',540,300,pop(u,.0,.25),130,YEL,INK,-.03)
def s13(c,t,s):
    m=t>=s[1];bg(c,hx('FFD98A'),hx('FFF6DC'));rr(c,90,400,360,400,16,hx('8FD8F8'),14);solito(c,270,600,.9,t,'feliz')
    floor(c,hx('C98F3A'))
    if not m:
        teo(c,600,1500,t,1.35,cap=False,legs='none',tie=False,shirt=hx('E86FA0'),L=(-120,-60),R=(115,-235+12*sin(t*3)),bR=50,eyes='happy',mouth='smile')
        y0=1500-1.35*150;solito(c,600,y0-120,.6,t,'feliz')
        x,y=600+1.35*115,1500-1.35*385+12*sin(t*3);rr(c,x-14,y-70,110,104,16,WHITE,11);c.new_path();c.arc(x+100,y-18,26,-pi/2,pi/2);fs(c,None,12)
        rr(c,30,1290,1020,80,14,WOOD,14);el(c,300,1282,150,26,WHITE);rr(c,220,1190,160,84,30,hx('E0A35F'),10)
        label(c,'SIN PRISA',540,250,pop(t,.1,.25),140,GRN,WHITE,-.03);label(c,'¡DEL DERECHO!',540,1440,pop(t,1.6,.25),96,YEL,INK,.02)
    else:
        u=t-s[1];shadow(c,800,G,170);perchero(c,800,G,1.12,t,pop(u,1.75,.2))
        teo(c,300,G,t,1.15,cap=False,tie=False,shirt=hx('E86FA0'),L=(-110,-60),R=(140,-280+(30*sin(t*12) if u<1.1 else 0)),eyes='happy' if u<1.1 else 'half',mouth='grin' if u<1.1 else 'line',look=(-.8,0));solito(c,300,G-1.15*270,.5,t,'feliz')
        bubble(c,430,380,400,150,(-60,240) ,'¡Buenas!',pop(u,.1,.2),88) if u<1.1 else bubble(c,640,360,320,140,(130,100),'. . .',1,120)
def s14(c,t,s):
    if t<s[1]:
        q=ease(t,.9,.6);noche(c,'2B2A66','7B6BD0',(850,480));cabecera(c,980,340);rr(c,60,960,960,420,50,WHITE,14);rr(c,270,840,540,250,100,CREAM);thead(c,540,930,t,1.45,0,eyes='closed',mouth='smile')
        rr(c,20,1120,1040,900,80,LILA);rr(c,20,1100,1040,100,50,hx('C9AEF5'))
        if t<1.7:
            for i in range(6):x=150+i*156;alarma(c,x,1290+ (0 if t<.7 else 900*(max(0,t-.7-i*.06))**2*3)-(200*max(0,t-.7-i*.06) if t>.7 else 0),.55,t,COLS[i],'triste' if t>.7 else 'grito',t<.7,legs=False)
        else:zz(c,700,760,t);digital(c,300,440,pop(t,2.6,.25),'23:00',t,'7CF0A0')
        if t<1.7:label(c,'MENOS ALARMAS',540,250,pop(t,.05,.25),116,INK,WHITE,-.03)
        else:label(c,'MÁS CAMA A TIEMPO',540,250,pop(t,1.72,.25),100,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FF9F45'),hx('FFE08A'));rays(c,540,900,WHITE,t,16,.6,.35);floor(c,hx('B8651E'))
        n=int(cl((u-.1)/1.5)*7)
        for i in range(6):
            if i<n:x=[160,920,120,960,200,880][i];y=[700,700,980,980,1250,1250][i];alarma(c,x,y,.72*pop(u,.1+(i+1)*1.5/7,.2),t,COLS[i],'grito',True,seed=i)
        alarma(c,540,1010,1.5,t,COLS[6],'feliz',False,.06*sin(t*5),look=(0,0));label(c,'¿Y TÚ?',540,280,pop(u,.0,.25)*(1+.02*sin(t*6)),180,YEL,INK,-.04);label(c,'¿CUÁNTAS PONES?',540,1440,pop(u,.6,.25),96,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
