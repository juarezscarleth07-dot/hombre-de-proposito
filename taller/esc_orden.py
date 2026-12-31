from kit import *
import kit
from esc import floor,G
KEY=set('llaves anselmo silla tazas martillo calcetín cartera gafas zapato tarde puerta desorden entiendo conozco problema tarea mirando pensar veinte primero minuto ya plato chaqueta percha segundo casa gancho vacaciones tercero diez alarma suene cuarto cajón fotos abrigos paraguas gato cartas puntual sentó ordenar cabeza sitio tú'.split())
SH=hx('FFD23F');DEN=hx('3F6FB5');HR=hx('6B3A1E');SK=hx('E9AE82');WOOD=hx('9A5A30');DW=hx('6E3C1E')
PAL=[hx('E8413C'),hx('3FA7D6'),hx('F58A2B'),hx('8C5BD6'),hx('3DB865'),hx('F27BA5'),hx('F2E3C0'),hx('2F9E93')]
# Anselmo: mono vaquero con peto, camiseta amarilla, moño y barba. El peto y el moño se dibujan en lugar de la corbata.
_poly=kit.poly
def _bib(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        for e in(-1,1):line(c,[(e*58,-212),(e*50,-120)],30);line(c,[(e*58,-212),(e*50,-120)],15,DEN)
        rr(c,-66,-135,132,110,14,DEN,9);rr(c,-98,-45,196,62,14,DEN,9);rr(c,-34,-112,68,50,8,None,6)
        for e in(-1,1):el(c,e*50,-120,11,None,YEL,5)
        el(c,4,-318-196,50,44,HR,10);c.new_path();c.arc(4,-514,22,.3,4.6);fs(c,None,6);return
    _poly(c,p,f,lw,st,close)
def ans(c,x,y,t,k=1,**h):
    kit.poly=_bib
    try:guy(c,x,y,t,k,**{**dict(shirt=SH,pants=DEN,skin=SK,hair=HR,style='flat',beard=True,tie=True),**h})
    finally:kit.poly=_poly
def eyes(c,x,y,r,look=(0,0),t=0,seed=0):
    b=((t+seed*.7)%2.9)<.12
    for e in(-1,1):
        if b:line(c,[(x+e*r*1.05-r*.7,y),(x+e*r*1.05+r*.7,y)],7)
        else:el(c,x+e*r*1.05,y,r,r*1.15,WHITE,6);el(c,x+e*r*1.05+look[0]*r*.45,y+look[1]*r*.5,r*.42,None,INK,0)
def llaves(c,x,y,k,t,sun=False,mood='smile',r=0):
    with at(c,x,y,k,r):
        for a,f in((.45,hx('C8D0DC')),(-.4,YEL)):
            with at(c,0,40,1,a+.05*sin(t*5)):
                line(c,[(0,20),(0,235)],44);line(c,[(20,200),(52,200)],34);line(c,[(20,150),(44,150)],34);line(c,[(0,20),(0,235)],24,f);line(c,[(16,200),(50,200)],16,f);line(c,[(16,150),(42,150)],16,f)
                el(c,0,30,46,None,f,9)
        el(c,0,-40,105,None,RED,12);el(c,-38,-88,22,12,(1,1,1,.5),0)
        if sun:
            for e in(-1,1):rr(c,e*46-40,-80,80,54,20,INK,6);line(c,[(e*46-20,-66),(e*46-2,-44)],7,(1,1,1,.7))
            line(c,[(-12,-62),(12,-62)],10)
        else:eyes(c,0,-58,29,(0,.2),t)
        c.new_path()
        if mood=='smile':c.arc(0,-18,36,pi*.12,pi*.88)
        else:c.arc(0,26,30,pi*1.2,pi*1.8)
        fs(c,None,9)
def taza(c,x,y,k,f,t=0,face=False,look=(0,0),seed=0):
    with at(c,x,y,k):
        c.new_path();c.arc(62,-62,34,-pi/2,pi/2);fs(c,None,24);c.new_path();c.arc(62,-62,34,-pi/2,pi/2);fs(c,None,9,f)
        rr(c,-68,-125,136,125,24,f);el(c,0,-122,62,15,hx('5A3420'),7)
        if face:eyes(c,0,-66,22,look,t,seed)
def martillo(c,x,y,k,r=0,t=0,face=False,look=(0,0)):
    with at(c,x,y,k,r):
        rr(c,-20,-60,40,300,16,hx('C98B4E'));rr(c,-105,-120,170,84,16,GREY);poly(c,[(60,-116),(135,-70),(60,-44)],GREY)
        if face:eyes(c,-20,-78,22,look,t,3)
def calcetin(c,x,y,k,t,f=hx('F27BA5'),face=True,look=(0,0),r=0,seed=0,mouth=True):
    with at(c,x,y,k,r):
        c.new_path();c.move_to(-62,-260);c.line_to(62,-260);c.line_to(66,-90);c.curve_to(110,-70,180,-60,180,-15);c.curve_to(180,30,60,28,-10,24);c.curve_to(-80,20,-66,-90,-62,-260);c.close_path();fs(c,f,12)
        rr(c,-74,-290,148,60,18,WHITE);el(c,138,-16,34,30,WHITE,0)
        for i in range(2):line(c,[(-54,-60-i*42),(54,-60-i*42)],13,WHITE)
        if face:
            eyes(c,0,-190,26,look,t,seed)
            if mouth:c.new_path();c.arc(0,-150,20,pi*.1,pi*.9);fs(c,None,8)
def zapato(c,x,y,k,f=hx('8A4B2A'),r=0,t=0,face=False,look=(0,0),flip=1):
    with at(c,x,y,k*flip,r,k):
        c.new_path();c.move_to(-110,-110);c.line_to(-10,-110);c.curve_to(10,-60,130,-60,140,-5);c.line_to(-115,-5);c.close_path();fs(c,f,11);rr(c,-122,-12,270,34,12,CREAM)
        for i in range(3):line(c,[(8+i*24,-78+i*10),(28+i*24,-96+i*12)],8,WHITE)
        if face:eyes(c,-55,-62,22,look,t,5)
def silla(c,x,y,k,f=hx('E8593C')):
    with at(c,x,y,k):
        for a in(-120,120):rr(c,a-20,-230,40,230,8,WOOD)
        for a in(-125,125):rr(c,a-20,-620,40,420,12,WOOD)
        rr(c,-140,-610,280,90,24,f);rr(c,-128,-470,256,60,18,f);rr(c,-160,-255,320,64,24,f)
def prenda(c,x,y,k,f,r=0,kind=0):
    with at(c,x,y,k,r):
        if kind==0:
            for e in(-1,1):limb(c,(e*70,-90),(e*165,40),e*-18,50,f)
            c.new_path();c.move_to(-85,-120);c.curve_to(-40,-95,40,-95,85,-120);c.line_to(92,120);c.line_to(-92,120);c.close_path();fs(c,f);[line(c,[(-80,-20+i*50),(80,-20+i*50)],13,(1,1,1,.55)) for i in range(2)]
        elif kind==1:poly(c,[(-80,-130),(80,-130),(100,130),(22,130),(0,-30),(-22,130),(-100,130)],f)
        else:
            for e in(-1,1):limb(c,(e*80,-130),(e*150,110),e*-14,58,f)
            c.new_path();c.move_to(-95,-170);c.line_to(95,-170);c.line_to(120,190);c.line_to(-120,190);c.close_path();fs(c,f);line(c,[(0,-165),(0,185)],9);[el(c,26,-90+i*75,11,None,YEL,5) for i in range(3)];poly(c,[(-50,-172),(0,-90),(50,-172)],CREAM,9)
def monton(c,x,y,k,t,n=5,base=300,sleeves=True):
    """montaña de ropa; y = base"""
    with at(c,x,y,k):
        if sleeves:
            for i,(a,b,d,e) in enumerate(((-230,-120,-330,40),(230,-160,335,20),(-150,-360,-280,-240),(150,-400,290,-300))):limb(c,(a,b),(d,e+8*sin(t*2+i)),20*(-1)**i,56,PAL[(i*3+1)%8])
        for j in range(n):
            w=base*(1-j/(n+.6));m=max(1,round(w/95))
            for i in range(m):
                xx=-w+(2*w)*(i+.5)/m+(18 if j%2 else -12);f=PAL[(i*3+j*2)%8]
                el(c,xx,-60-j*105,w/m+48,82,f,11)
                q=(i+j)%3
                if q==0:c.new_path();c.arc(xx,-10-j*105,w/m+5,1.2*pi,1.8*pi);fs(c,None,9,(1,1,1,.6))
                elif q==1:[el(c,xx+a,-70-j*105+b,9,None,(1,1,1,.7),0) for a,b in((-34,-8),(0,14),(34,-14))]
                else:c.new_path();c.arc(xx-10,-30-j*105,w/m*.8,1.25*pi,1.7*pi);fs(c,None,8)
def gato(c,x,y,k,t,f=hx('F0A24A'),e='open'):
    with at(c,x,y,k):
        curve(c,(90,-40),(210,-60),(190,-190+18*sin(t*4)),34,f,9)
        el(c,0,-90,120,105,f);el(c,0,-60,62,62,CREAM,0);[el(c,a,-8,40,24,f,9) for a in(-52,52)]
        for s in(-1,1):poly(c,[(s*98,-250),(s*96,-355),(s*24,-300)],f,11)
        el(c,0,-235,112,92,f)
        for i in(-1,0,1):line(c,[(i*26,-318),(i*20,-285)],12,hx('B86A22'))
        if e=='open':[(el(c,s*42,-245,25,30,hx('D9F27A'),7),el(c,s*42+5*sin(t*1.5),-243,8,20,INK,0)) for s in(-1,1)]
        else:[line(c,[(s*42-26,-250+s*4),(s*42+26,-250-s*4)],11) for s in(-1,1)]
        poly(c,[(-13,-214),(13,-214),(0,-200)],hx('E8707A'),5);line(c,[(-20,-186),(0,-197),(20,-186)],8)
        for s in(-1,1):[line(c,[(s*70,-212+j*12),(s*145,-222+j*24)],6) for j in range(2)]
def room(c,w,f,y=G-40):
    bg(c,w)
    for i in range(9):c.new_path();c.rectangle(i*130-20,0,58,H);c.set_source_rgba(1,1,1,.10);c.fill()
    floor(c,f,y);rr(c,-30,y-34,W+60,36,0,WHITE,8)
def s1(c,t,s):
    if t<s[1]:
        room(c,hx('F2784B'),hx('8E3B2A'))
        rr(c,560,1010,560,330,60,hx('3FA7D6'));rr(c,520,1160,560,190,50,hx('57B8E3'))
        ans(c,350,G,t,1.12,L=(-165,-250+30*sin(t*11)),R=(170,-150-40*sin(t*11)),bL=-50,bR=40,eyes='wide',mouth='wavy',look=(sin(t*5),.5),sweat=True)
        for i in range(8):
            q=(t*.75+i/8)%1;x=600+(i*83)%260+(-60+20*i)*q;y=1150-820*q*(1-q)*1.6;f=PAL[(i*3)%8]
            with at(c,x,y,.62,q*7+i):
                if i%3==0:rr(c,-90,-90,180,180,50,f)
                elif i%3==1:calcetin(c,0,120,.8,t,f,False)
                else:zapato(c,0,0,.8,f)
        a=ease(t,.9,2);clock(c,930,620,105,t*2.2,t*16,CREAM,RED)
    else:
        u=t-s[1];bg(c,hx('35B8D8'),hx('FBE6A6'));rays(c,850,560,WHITE,t,al=.2);el(c,850,560,85,None,YEL)
        c.new_path();c.rectangle(-20,1010,1140,120);fs(c,hx('2B8FC9'),0);floor(c,hx('F2D08F'),1110)
        for i in range(16):el(c,(i*173)%1080,1190+(i*97)%260,14+(i%3)*7,10+(i%3)*5,hx('C98B4E'),5)
        line(c,[(240,1330),(260,760)],26);line(c,[(240,1330),(260,760)],12,CREAM)
        for i in range(6):a0=pi+.15+i*pi/6;c.new_path();c.move_to(250,580);c.arc(250,800,290,a0-.15,a0+pi/6-.15);c.close_path();c.set_source_rgba(*([RED,WHITE][i%2]));c.fill()
        c.new_path();c.arc(250,800,290,pi,2*pi);c.close_path();fs(c,None,12)
        line(c,[(330,1330),(400,1210)],24);line(c,[(860,1330),(810,1210)],24);line(c,[(320,1210),(840,1210),(985,1000)],46);line(c,[(320,1210),(840,1210),(985,1000)],24,hx('F27BA5'))
        llaves(c,660,1010+8*sin(t*4),1.0,t,True,r=.5);k=pop(u,.35)
        if k>0:
            with at(c,240,1190,k):poly(c,[(-55,-110),(55,-110),(38,20),(-38,20)],ORG,9);line(c,[(10,-60),(52,-185)],12,RED);el(c,-46,-112,34,None,YEL,8);el(c,0,30,60,12,WHITE,7)
        for i in range(2):q=(t*.6+i/2)%1;note(c,850+60*q,850-160*q,1.4*min(1,q*6,(1-q)*4))
        label(c,'(debajo del sofá)',560,1430,pop(u,.5),70,WHITE,INK,-.02)
    label(c,'TU SILLA NO ES',540,215,1,100,INK,WHITE,-.03);label(c,'UN ARMARIO',540,370,1,120,YEL,INK,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('3DB8A5'),hx('C4F2E2'));rays(c,540,850,WHITE,t,al=.22);floor(c,hx('1F7A6C'));shadow(c,540,G,230)
        ans(c,540,G,t,1.3,L=(-110,-20),R=(165,-300+30*sin(t*14)),bR=50,eyes='happy',mouth='grin');label(c,'ANSELMO',540,310,pop(t,.12),150,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];room(c,hx('7C6BD0'),hx('43378A'));monton(c,735,1340,.95,t,5);[rr(c,a,1290,36,105,6,WOOD) for a in(560,880)]
        ans(c,250,G,t,1.05,L=(-90,-20),R=(175,-190),bR=20,eyes='open',mouth='grin',look=(.9,-.1));label(c,'"MI SILLA"',540,330,pop(u,.5),120,WHITE,INK,-.03)
    else:
        u=t-s[2];bg(c,hx('4FA9E8'),hx('DDF3FF'));cloud(c,150+u*30,820,.8,WHITE,8);monton(c,600,1480,1.35,t,6,340);cloud(c,860-u*25,700,.9,WHITE,8);cloud(c,350+u*20,980,.6,WHITE,8)
        line(c,[(610,700),(610,480)],22);line(c,[(610,700),(610,480)],9,CREAM);poly(c,[(612,485),(800+10*sin(t*8),530),(612,585)],RED)
        with at(c,250,1230,pop(u,1.0),-.05):
            rr(c,-190,-250,380,460,16,CREAM,12);text(c,'SE BUSCA',0,-190,72,RED);silla(c,0,130,.42);text(c,'desde hace 1 año',0,170,44,INK)
        ans(c,820,1500,t,.55,L=(-150,-300+30*sin(t*9)),R=(140,-280-30*sin(t*9)),legs='none',eyes='wide',mouth='o',look=(-.3,-.8))
        label(c,'¿HOLA? ¿SILLA?',540,290,pop(u,.15),110,INK,YEL,-.03)
def s3(c,t,s):
    if t<s[1]:
        room(c,hx('F2B33D'),hx('A8641C'));rr(c,60,1130,960,64,16,WOOD);[rr(c,a,1190,60,260,8,WOOD) for a in(120,900)]
        w=.05*sin(t*5)
        for i in range(5):
            k=pop(t,.55+i*.13,.25)
            if k>0:taza(c,380+i*60*w*3,1130-i*122,k*1.0,[RED,TEAL,WHITE,hx('8C5BD6'),hx('F27BA5')][i],t)
        k=pop(t,s[0]+1.75)
        if k>0:martillo(c,790,1010,k*1.15,-1.25+.1*sin(t*20)*max(0,1-(t-1.8)*2))
        label(c,'5 TAZAS',340,215,pop(t,.7),110,WHITE,INK,-.04);label(c,'1 MARTILLO',700,370,pop(t,1.85),110,RED,WHITE,.03)
    else:
        u=t-s[1];bg(c,hx('3A3F7A'),hx('6E74C4'));floor(c,hx('262A5C'));el(c,800,840,330,None,(1,.85,.4,.25),0)
        line(c,[(860,1350),(860,760)],22);poly(c,[(760,800),(960,800),(915,640),(805,640)],YEL)
        rr(c,170,950,560,390,80,hx('C14B4B'));rr(c,130,1180,640,170,50,hx('D96363'))
        calcetin(c,430,1235,1.35,t,look=(.2,.7))
        rr(c,360,1090,230,150,8,WHITE,10);text(c,'NOTICIAS',475,1122,42,INK);[line(c,[(385,1160+i*26),(565,1160+i*26)],7,GREY) for i in range(3)]
        label(c,'SOLTERO',400,470,pop(u,.55),110,WHITE,INK,-.04);label(c,'Y SIN COMPROMISO',540,620,pop(u,1.0),70,RED,WHITE,.02)
def s4(c,t,s):
    if t<s[1]:
        room(c,hx('5CC2E0'),hx('2B6F8E'))
        line(c,[(760,-10),(760,420)],14);poly(c,[(620,560),(900,560),(840,400),(680,400)],YEL);el(c,760,575,60,30,WHITE,8)
        zapato(c,770,385,.9,r=.12+.05*sin(t*3))
        rr(c,60,760,330,590,24,WHITE);rr(c,80,780,290,540,14,hx('BDE8F5'),8);[line(c,[(80,940+i*170),(370,940+i*170)],9) for i in range(2)]
        poly(c,[(110,940),(250,940),(250,860),(110,900)],YEL,9);rr(c,290,820,56,120,16,GRN,8);el(c,150,1060,40,46,RED,8)
        rr(c,215,1030,125,80,12,hx('8A4B2A'),9);rr(c,300,1055,50,30,10,YEL,7);rr(c,120,1200,90,80,12,ORG,8)
        a=sin(t*4)
        ans(c,680,G,t,1.1,L=(-160,-120+30*a),R=(160,-120-30*a),eyes='wide',mouth='talk',look=(a,.4),sweat=True,hr=.06*a)
        with at(c,680,G-1.1*468,1.1,.06*a):
            for e in(-1,1):rr(c,e*48-42,-140,84,66,26,(.8,.95,1,.55),10)
            line(c,[(-8,-112),(8,-112)],10)
        for q,x,y,a0,f in(('CARTERA',225,680,.85,RED),('GAFAS',930,750,1.6,GRN),('ZAPATO',470,340,2.5,ORG)):label(c,q,x,y,pop(t,a0),58 if q=='GAFAS' else 76,f,WHITE,-.05)
    else:
        u=t-s[1];bg(c,hx('F58AA0'),hx('FFD9C9'));floor(c,hx('A34A5E'))
        rr(c,560,560,420,800,20,DW,14);rr(c,600,600,340,740,10,hx('3DB865'),10)
        rr(c,640,1130,260,160,12,None,8);el(c,900,1010,24,None,YEL,8);[(el(c,770+e*66,790,42,34,WHITE,9),el(c,770+e*66-16,800,14,None,INK,0),rr(c,770+e*66-46,748,92,34,10,hx('2F9A53'),8)) for e in(-1,1)];line(c,[(720,920),(820,920)],12)
        j=8*sin(t*40);ans(c,300+j*.5,G,t,1.12,L=(-120,-60),R=(165,-230+20*sin(t*18)),bR=30,eyes='angry',mouth='talk',look=(.9,0),hr=.05*sin(t*14))
        rr(c,300+20,G-36,130,46,22,hx('F27BA5'),9);[el(c,300+110+a,G-60,14,26,hx('F27BA5'),6) for a in(-12,14)]
        clock(c,170,480,100,-1.45+.05*t,1.6+t*.5,WHITE,YEL);label(c,'¡TARDE!',560,300,pop(u,.15),150,RED,WHITE,-.04)
def trastos(c,t,y=1380):
    for i,(x,yy,r) in enumerate(((90,0,0),(990,0,.1))):prenda(c,x,yy+y-90,.8,PAL[i*2+3],r+.4*(-1)**i)
    zapato(c,210,y,.6,PAL[1]);taza(c,900,y,.7,RED);calcetin(c,820,y+10,.45,t,PAL[4],False)
def s5(c,t,s):
    if t<s[1]:
        room(c,hx('8FCB5A'),hx('4C7A2A'));monton(c,130,1390,.55,t,4);monton(c,960,1390,.65,t,5)
        ans(c,540,G+20,t,1.2,L=(-190,-210+10*sin(t*6)),R=(190,-210-10*sin(t*6)),bL=-30,bR=30,eyes='closed',mouth='talk',hr=.04*sin(t*5));trastos(c,t,1460)
        bubble(c,540,480,780,200,(0,190),'YO ME ENTIENDO',pop(t,.9),96)
    else:
        u=t-s[1];bg(c,hx('E85C8A'),hx('FFC4B0'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('8E2F55'))
        a=pop(u,.7);y=30*a
        for e in(-1,1):limb(c,(540+e*250,1200),(540+e*440,1040-y*3),e*-50,74,PAL[(e+3)%8]);el(c,540+e*440,1035-y*3,44,30,CREAM,10)
        monton(c,540,1400,1.15,t,6,300,False);el(c,540-85,1010,72,84,WHITE,12);el(c,540+85,1010,72,84,WHITE,12)
        lx=-22 if u<2.0 else 0
        for e in(-1,1):el(c,540+e*85+lx,1035,24,None,INK,0);line(c,[(540+e*40,905-(20 if e>0 else 0)),(540+e*140,900-(40 if e>0 else 0))],20)
        o=10+22*abs(sin(t*11));el(c,540,1160,60,o,hx('7A1F2B'),11)
        ans(c,150,G+40,t,.5,L=(-100,-40),R=(110,-40),eyes='wide',mouth='o',look=(.9,-.4))
        bubble(c,540,440,860,220,(0,210),'¿Y ESTE SEÑOR\nQUIÉN ES?',pop(u,.75),92,YEL)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('1D1B3A'));el(c,540,1000,60+700*ease(t,.1,.7),None,(1,.9,.5,.16),0);floor(c,hx('12102A'));ans(c,540,G,t,1.15,eyes='half',mouth='line',L=(-110,-20),R=(48,-228),bR=70,look=(0,-.6));text(c,'?',540,430,330*pop(t,.15),YEL,16)
    else:
        u=t-s[1];bg(c,hx('5B3FA8'),hx('8E6BD6'));lx=(560-(1200-520*u*.9))/-600;look=(cl((1150-300*u-540)/420,-1,1),.55)
        for j,y in enumerate((700,1010)):rr(c,50,y,980,44,10,WOOD)
        n=lambda i:pop(u,.1+i*.13,.3)
        for i,f in enumerate((0,1,2,3,4,5,6)):
            k=n(i)
            if k<=0:continue
            if i==0:taza(c,160,700,k*1.1,RED,t,True,look,1)
            if i==1:calcetin(c,400,672,k*.72,t,PAL[4],True,look,0,2,False)
            if i==2:martillo(c,700,640,k*.95,1.57,t,False);eyes(c,720,615,24,look,t,3) if u>.6 else None
            if i==3:
                with at(c,920,700,k):rr(c,-85,-190,170,190,8,hx('C98B4E'));line(c,[(-85,-130),(85,-130)],8);eyes(c,0,-75,26,look,t,4)
            if i==4:zapato(c,200,990,k*.95,hx('3FA7D6'),0,t,True,look)
            if i==5:
                with at(c,530,1010,k):poly(c,[(-70,-70),(70,-70),(50,0),(-50,0)],ORG);[curve(c,(0,-70),(a*.4,-150),(a,-150),22,GRN,8) for a in(-90,0,90)];eyes(c,0,-36,18,look,t,6)
            if i==6:
                with at(c,850,1010,k):prenda(c,0,-100,.85,TEAL);eyes(c,0,-150,26,look,t,7)
        floor(c,hx('35236E'));ans(c,1120-290*u,G+30,t,.56,flip=-1,legs='walk',spd=7,L=(-70,-60),R=(70,-60),eyes='wide',mouth='wavy',look=(.4,-1),sweat=True)
        label(c,'TODO TE MIRA',540,300,pop(u,.9),118,YEL,INK,-.03)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('BFE6F5'),hx('F3FBFF'));ans(c,540,1640,t,1.6,legs='none',L=(-110,-60),R=(60,-245),bR=80,eyes='closed',mouth='line',hr=.03*sin(t*2))
        k=pop(t,.5);cloud(c,540,430,1.35*k,WHITE,9) if k>0 else None
        if k>0:
            with at(c,540,430,k*(1+.05*sin(t*8))):rr(c,-28,40,56,46,10,GREY,8);el(c,0,-15,64,68,hx('FFF1A8') if (t*5)%1<.5 else YEL,10)
        [el(c,540+a,b,r*k,None,WHITE,8) for a,b,r in((215,610,26),(200,690,17))]
    else:
        u=t-s[1];bg(c,hx('E8413C'),hx('F9A05A'));rays(c,540,1000,YEL,t,18,.9,.3)
        P=[(110,560),(325,520),(540,500),(755,520),(970,560),(120,790),(960,790),(105,1010),(975,1010),(120,1230),(960,1230),(300,1390),(780,1390),(320,730),(760,730),(110,1420),(970,1420),(540,1420),(280,1160),(800,1160)]
        STY=['tuft','long','flat','curly','melena'];sk=[hx('A9683F'),hx('F2C6A0'),hx('7A4A2C'),SKIN]
        with at(c,540,1010,1.0,.05*sin(t*30)):ans(c,0,450,t,1.25,legs='none',L=(-112,-300),R=(112,-300),bL=-70,bR=70,eyes='closed',mouth='wavy',sweat=True)
        for i,(x,y) in enumerate(P):
            k=pop(u,i*.045,.2)
            if k>0:head(c,x+6*sin(t*13+i),y+8*sin(t*17+i*2),t,['open','half','angry','wide'][i%4],'talk',(cl((540-x)/300,-1,1),cl((1000-y)/500,-1,1)),k*.62,.1*sin(t*9+i),sk[i%4],[INK,hx('B8542A'),hx('D9B26A'),hx('5A3420')][(i*3)%4],STY[i%5],seed=i,glasses=i%7==3)
        for i,(q,x,y) in enumerate((('BLA',220,390),('BLA BLA',560,350),('¡OYE!',915,400))):text(c,q,x+8*sin(t*20+i),y,94*pop(u,.2+i*.2),WHITE,10)
def percha(c,x,y,k):
    with at(c,x,y,k):c.new_path();c.arc(0,-70,28,pi,2.5*pi);c.line_to(0,-10);fs(c,None,12);poly(c,[(0,-20),(150,60),(-150,60)],None,16)
def s8(c,t,s):
    u=t-s[1]
    if u<2.8:
        bg(c,hx('27A8C4'),hx('C2F3F2'));rays(c,540,930,WHITE,t,al=.2)
        for lw,r in((0,0),):pass
        rr(c,500,480,80,90,14,GREY);rr(c,460,440,160,60,20,RED);el(c,540,920,370,None,YEL,16);el(c,540,920,300,None,WHITE,12)
        a=cl((t-.2)/4)*2*pi*.95
        c.new_path();c.move_to(540,920);c.arc(540,920,285,-pi/2,-pi/2+a);c.close_path();c.set_source_rgba(*hx('BFEFC8'));c.fill()
        for i in range(12):q=i*pi/6;line(c,[(540+255*cos(q),920+255*sin(q)),(540+285*cos(q),920+285*sin(q))],12)
        line(c,[(540,920),(540+230*sin(a),920-230*cos(a))],18,RED);el(c,540,920,26,None,INK,0)
        text(c,'1 MIN',540,1060,100,INK) if u<1.55 else None
        label(c,'¡YA!',540,1010,pop(u,1.55),230,RED,WHITE,-.06)
    elif u<4.1:
        v=u-2.8;bg(c,hx('F7C948'),hx('FFF0B8'));[line(c,[(0,i*150),(W,i*150)],7,(1,1,1,.5)) for i in range(9)];[line(c,[(i*150,0),(i*150,1330)],7,(1,1,1,.5)) for i in range(8)]
        ans(c,330,G,t,1.08,L=(120,-150),R=(190,-150+16*sin(t*24)),bL=20,bR=20,eyes='open',mouth='whistle',look=(.8,.5))
        line(c,[(840,1090),(840,900),(700,900),(700,960)],50);line(c,[(840,1090),(840,900),(700,900),(700,960)],26,GREY);line(c,[(700,985),(700,1130)],24,hx('6EC8F5'))
        with at(c,560,1080,1,-.15+.1*sin(t*24)):el(c,0,0,105,110,WHITE,11);el(c,0,0,64,68,None,7)
        rr(c,440,1160,600,320,24,hx('B9C4D4'),13);[el(c,500+i*85,1155+10*sin(t*5+i),44+(i%3)*12,None,(1,1,1,.92),7) for i in range(7)]
        tick(c,860,620,80,pop(v,.75),66)
    else:
        v=u-4.1;room(c,hx('9C7BE0'),hx('53399A'));rr(c,480,520,540,840,20,WOOD,14);rr(c,515,560,470,760,10,hx('5E3319'),9);line(c,[(515,640),(985,640)],24);line(c,[(515,640),(985,640)],10,GREY)
        q=ease(v,.3,.5);x,y=lerp(420,750,q),lerp(1000,730,q)
        prenda(c,600,900,.75,PAL[4],0,0) ;percha(c,600,730,.6)
        ans(c,270,G,t,1.08,L=(-100,-30),R=(190,-250 if v<1 else -60),bR=20,eyes='open' if v<1 else 'happy',mouth='smile' if v<1 else 'grin',look=(.8,-.3))
        percha(c,x+80*q,y,.9);prenda(c,x+80*q,y+190,.95,RED,.06*sin(t*6)*(1-cl(v-1)),2);tick(c,210,490,80,pop(v,.95),66)
    label(c,'1. HAZLO YA',540,270,pop(t,1.0),124,GRN,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('79CDF2'),hx('E9FAFF'));cloud(c,250+t*20,520,.7,WHITE,8);cloud(c,860,600,.6,WHITE,8);floor(c,hx('6CC45C'),1230)
        for i,(x,f) in enumerate(((190,RED),(540,hx('8C5BD6')),(890,ORG))):
            k=pop(t,.2+i*.2)
            if k<=0:continue
            with at(c,x,1290,k,0):
                rr(c,-135,-330,270,330,8,f);poly(c,[(-175,-320),(0,-510),(175,-320)],DW);rr(c,-82,-240,164,240,80,hx('FFF1B8'),10)
            if i==0:taza(c,x,1290,.95*k,WHITE,t,True)
            elif i==1:calcetin(c,x-30,1275,.7*k,t,PAL[4])
            else:zapato(c,x-10,1275,.68*k,PAL[1],0,t,True)
        ans(c,540,1520,t,.01,legs='none') if 0 else None
        rr(c,330,1370,420,90,14,CREAM);text(c,'CALLE ORDEN',540,1415,62,INK)
    else:
        u=t-s[1];room(c,hx('F29A4B'),hx('8E4A1E'))
        rr(c,200,560,680,130,20,WOOD,13);text(c,'LLAVES',540,622,92,WHITE,8)
        c.new_path();c.move_to(540,690);c.line_to(540,760);c.arc_negative(505,770,35,0,-pi*1.05) if 0 else c.arc(505,765,35,0,pi);fs(c,None,30);c.new_path();c.move_to(540,690);c.line_to(540,760);c.arc(505,765,35,0,pi);fs(c,None,13,YEL)
        d=ease(u,.7,.35);bad=u>2.55
        llaves(c,540-10,lerp(1500,950,d),1.25,t,not bad and u<2.9,'smile' if not bad else 'frown',r=.12*sin(t*5)*(1 if u<1.8 else .35))
        el(c,530,815,30,38,None,12) if d>.95 else None
        k=pop(u,1.7)
        if k>0:
            with at(c,850,1310,k,.03*sin(t*4)):rr(c,-40,-190,80,60,20,None,14);rr(c,-130,-150,260,190,24,TEAL);[line(c,[(a,-145),(a,35)],12) for a in(-70,70)];poly(c,[(-40,-90),(30,-100),(40,-40),(-30,-30)],YEL,7)
        X_(c,850,1250,95,pop(u,2.6),58);label(c,'SIN VACACIONES',540,1435,pop(u,2.7),92,RED,WHITE,.02)
    label(c,'2. UNA CASA PARA',540,235,pop(t,.1),94,GRN,WHITE,-.03);label(c,'CADA COSA',540,378,pop(t,.35),94,WHITE,INK,.02)
def desp(c,x,y,k,t,txt,ring):
    j=9*sin(t*60) if ring else 0
    with at(c,x+j,y,k,j*.006):
        for e in(-1,1):el(c,e*125,-175,70,56,YEL,12);line(c,[(e*90,150),(e*130,205)],28)
        line(c,[(0,-190),(0,-235)],20);el(c,0,-240,24,None,RED,9);el(c,0,0,205,None,RED,15);el(c,0,0,160,None,WHITE,10);text(c,txt,0,0,96,INK,maxw=240)
    if ring:
        for e in(-1,1):
            for i in range(3):a=-.9+i*.45;r=300*k+16*sin(t*30);line(c,[(x+e*r*cos(a),y+r*sin(a)),(x+e*(r+60)*cos(a),y+(r+60)*sin(a))],14,YEL)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('1E2350'),hx('4C5796'))
        for i in range(18):spark(c,(i*271)%1080,430+(i*173)%700,8+(i%3)*4,WHITE,0)
        el(c,190,560,90,None,hx('FFF1B8'));el(c,230,535,76,None,hx('252B5C'),0)
        floor(c,hx('141838'));desp(c,790,1025,1.0,t,'10:00',False)
        ans(c,260,G,t,1.02,L=(-60,-90),R=(75,-90),lean=.1,eyes='angry',mouth='smile',look=(.9,0));poly(c,[(640,1390),(640,1230),(980,1230),(980,1390)],hx('8A4B2A'))
        rr(c,280+45,850+40,0.1,0.1,0,None,0) if 0 else None
    else:
        u=t-s[1];ring=u>.95;end=u>1.6
        room(c,hx('3D8FD1'),hx('20527E'));desp(c,890,540,.6,t,'00:00' if ring else f'0:{max(1,9-int(u*9)):02d}',ring and u<2.2)
        if not end:
            x=300+260*sin(t*5)
            for i in range(5):line(c,[(x-300-i*20,900+i*100),(x-160,900+i*100)],12,(1,1,1,.6))
            ans(c,x,G,t,1.05,legs='walk',spd=22,L=(110,-170),R=(150,-140),eyes='wide' if ring else 'open',mouth='o' if ring else 'grin',look=(.6,0),sweat=True)
            rr(c,x+30,1090,240,160,24,hx('C98B4E'),12);[prenda(c,x+70+i*65,1060,.42,PAL[i*2],.4*i) for i in range(3)];rr(c,x+30,1120,240,130,24,hx('C98B4E'),12);[line(c,[(x+60+i*45,1130),(x+60+i*45,1240)],8) for i in range(5)]
        else:
            v=u-1.6;q=cl(v/.45)**2
            with at(c,560,1370,1,-1.45*q):line(c,[(0,-20),(0,-560)],30);line(c,[(0,-20),(0,-560)],14,hx('C98B4E'));poly(c,[(-70,20),(70,20),(40,-90),(-40,-90)],YEL)
            ans(c,390+520*max(0,v-.35),G,t,1.05,legs='walk' if v>.35 else 'stand',L=(-130,-60),R=(150,-290) if v<1.2 else (120,-60),bR=30,eyes='closed',mouth='smile');bubble(c,390+260*max(0,v-.35),660 if 0 else 600,360,150,(20,170),'¡Hala!',pop(v,.1)*(1 if v<1.3 else .001),84) if v<.55 else None
    label(c,'3. DIEZ MINUTOS',540,270,pop(t,.55),112,GRN,WHITE,-.03)
def foto(c,x,y,k,r,i,t):
    with at(c,x,y,k,r):
        rr(c,-95,-110,190,225,6,WHITE,9);rr(c,-78,-94,156,150,4,PAL[(i*3+1)%8],6)
        if i%2==0:head(c,0,-8,t,'happy','grin',(0,0),.42,0,SK,HR,'none',beard=i%4==0);el(c,0,-86,20,18,HR,6)
        else:gato(c,0,52,.38,t)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('F27B9B'),hx('FFD9DE'));rays(c,540,820,YEL,t,16,.3,.35);rr(c,150,900,780,520,24,WOOD,14);rr(c,200,1190,680,170,14,hx('B5713F'),11);el(c,540,1275,28,None,YEL,9)
        q=ease(t,.75,.5);o=70*q
        for i,(x,a) in enumerate(((340,-.3),(470,.2),(610,-.1),(740,.35))):
            y=960-190*q-14*sin(t*5+i)
            if i==0:taza(c,x,y+60,.7,TEAL)
            elif i==1:calcetin(c,x,y+90,.6,t,PAL[3],r=a)
            elif i==2:martillo(c,x,y-20,.6,a)
            else:
                with at(c,x,y,1,a):rr(c,-28,-80,56,130,10,GRN,9);rr(c,-14,-98,28,22,4,GREY,7);text(c,'+',0,-20,60,WHITE)
        rr(c,190-o*.4,930+o*.3,700+o*.8,200+o*.4,14,hx('C98B4E'),13);el(c,540,1040+o*.5,32,None,YEL,10);label(c,'4. UN SOLO CAJÓN',540,280,pop(t,.35),104,GRN,WHITE,-.03)
    else:
        u=t-s[1];room(c,hx('57B8A8'),hx('2A6E62'));monton(c,130,1390,.8,t,5);monton(c,960,1390,.85,t,6)
        q=cl((u-1.7)/.3)
        if u<1.75:
            ans(c,540,G,t,1.15,L=(-190,-260),R=(190,-260),bL=-40,bR=40,eyes='angry',mouth='grin');label(c,'¡TODA LA CASA!',540,300,pop(u,.35),120,RED,WHITE,-.03)
        else:
            v=u-1.75;ans(c,520,1540,t,1.2,legs='none',L=(-40,-60),R=(110,-60),bL=40,bR=-40,eyes='happy',mouth='wavy',hr=.05*sin(t*3));[(limb(c,(520+e*50,1340),(520+e*230,1425),0,46,DEN),rr(c,520+e*250-30,1375,60,95,24,hx('3A2A2A'),9)) for e in(-1,1)];foto(c,565,1290,.95,.08,0,t)
            for e in(-1,1):p=(t*1.1+(e>0)*.5)%1;el(c,520+e*62,985+p*110,12,17,hx('6EC8F5'),6)
            for i,(x,y,r) in enumerate(((130,1200,-.3),(950,1190,.25),(200,760,-.2),(880,750,.18))):
                k=pop(v,.25+i*.3);foto(c,x,y-(0 if i<2 else 0),k*(1.0 if i<2 else 1.15),r,i+1,t) if k>0 else None
            bubble(c,540,460,760,170,(0,200),'¡Ay, qué joven!',pop(v,.7),88);label(c,'3 HORAS DESPUÉS',540,260,pop(v,.15),88,INK,YEL,-.02)
def s12(c,t,s):
    room(c,hx('F5B94A'),hx('9A5E1B'))
    if t<s[1]:
        q=cl(t/1.7);silla(c,740,1390,1.0);monton(c,740,1330-0*q,.85,t,max(2,6-int(q*4)),300)
        ans(c,300,G,t,1.08,L=(190,-190+40*sin(t*16)),R=(180,-150-40*sin(t*16)),bL=20,bR=20,eyes='angry',mouth='grin',look=(.8,0),sweat=True)
        for i in range(8):
            p=t*1.1-i*.17
            if 0<p<1:prenda(c,740-(640-i*150)*p,1000-1500*p*(1-p)-150*p,.7,PAL[i%8],p*6,i%2)
        label(c,'A POR LA SILLA',540,270,pop(t,.25),112,RED,WHITE,-.03)
    else:
        u=t-s[1];silla(c,640,1390,1.25);ans(c,190,G,t,.95,L=(-90,-30),R=(110,-40),eyes='wide',mouth='o' if u>2.85 else 'smile',look=(.9,0))
        for i,(x,a0,f) in enumerate(((330,.75,hx('3F6FB5')),(560,1.0,hx('B23A48')))):
            k=pop(u,a0);prenda(c,x+100,660,k*.72,f,.05*sin(t*4+i),2) if k>0 else None
        k=pop(u,1.9)
        if k>0:
            with at(c,890,680,k,.15):
                line(c,[(0,-60),(0,170)],22);c.new_path();c.arc(-28,170,28,0,pi);fs(c,None,20);c.new_path();c.arc(0,-20,150,pi,2*pi);c.curve_to(110,-50,80,-50,50,-20);c.curve_to(25,-50,-25,-50,-50,-20);c.curve_to(-80,-50,-110,-50,-150,-20);c.close_path();fs(c,hx('8C5BD6'),12)
        k=pop(u,2.85)
        if k>0:gato(c,640,1085,k*1.15,t,e='open' if u<3.7 else 'mad')
        k=pop(u,3.9)
        if k>0:
            with at(c,925,1390,k):
                rr(c,-22,-250,44,250,8,WOOD);rr(c,-110,-420,220,180,60,RED,12);rr(c,-70,-350,140,24,10,INK,0);text(c,'SR. GATO',0,-292,44,WHITE,maxw=180)
                for i in range(3):
                    p=cl((u-4.0-i*.25)/.35)
                    if p>0:
                        with at(c,-20+i*24,-380-30*i+(1-p)*-300,1,-.25+i*.22):rr(c,-60,-40,120,80,6,WHITE,8);line(c,[(-56,-36),(0,8),(56,-36)],7)
        label(c,'2 ABRIGOS',420,300,pop(u,.8)*(u<1.85 or .0001),100,WHITE,INK,-.04) if u<1.85 else label(c,'1 PARAGUAS',560,300,pop(u,1.9),100,WHITE,INK,.03) if u<2.85 else label(c,'¡Y EL GATO!',540,300,pop(u,2.85),130,RED,WHITE,-.04)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('7FD3F0'),hx('FFF0C2'));el(c,880,560,90,None,YEL);floor(c,hx('6CC45C'))
        rr(c,60,560,420,800,20,DW,14);rr(c,100,600,340,740,10,hx('3DB865'),10);c.new_path();c.arc(204,800,38,pi*1.1,pi*1.9);fs(c,None,12);el(c,336,790,42,36,WHITE,9);el(c,350,795,14,None,INK,0);c.new_path();c.arc(270,900,52,.15*pi,.85*pi);fs(c,None,12);el(c,405,1010,24,None,YEL,8)
        x=520+110*t;ans(c,x,G,t,1.05,legs='walk',spd=9,L=(-110-40*sin(t*9),-90),R=(150,-290),bR=30,eyes='happy',mouth='grin');llaves(c,x+158,G-1.05*440-10*abs(sin(t*9)),.42,t)
        label(c,'8:00 EN PUNTO',540,300,pop(t,.35),118,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FF9F45'),hx('FFE9A8'));rays(c,540,950,WHITE,t,16,.4,.35);floor(c,hx('B8651E'));shadow(c,540,G,300)
        silla(c,500,1390,1.15);q=1-ease(u,.15,.35);ans(c,500,1290-160*q,t,1.1,legs='none',L=(-150,-290+20*sin(t*9)),R=(150,-290-20*sin(t*9)),bL=-40,bR=40,eyes='happy',mouth='grin',hy=0)
        for e in(-1,1):yy=1150-160*q;limb(c,(500+e*42,yy),(520+e*62,1340),-40,46,DEN);rr(c,500+e*62-20,1325,100,50,22,hx('3A2A2A'),9)
        gato(c,880,1400,.85,t,e='mad')
        for i in range(18):p=(t*.45+i*.137)%1;rr(c,(i*197)%1060,430+p*1000,24,34,5,PAL[i%8],5)
        label(c,'¡EXISTÍA!',540,290,pop(u,.5),150,YEL,INK,-.04)
def s14(c,t,s):
    if t<s[1]:
        m=t>=2.35;bg(c,hx('3FB8A0') if m else hx('6B5B95'),hx('D4F7E4') if m else hx('B8A9D9'));rays(c,540,900,WHITE,t,al=.18)
        # cabeza abierta: dentro hay una habitación
        el(c,540-385,1010,70,85,SK,13);el(c,540+385,1010,70,85,SK,13);rr(c,460,1330,160,300,30,SK,13)
        c.new_path();c.arc(540,930,390,pi,2*pi);c.curve_to(930,1250,760,1420,540,1420);c.curve_to(320,1420,150,1250,150,930);c.close_path();fs(c,SK,16);rr(c,240,640,600,420,30,hx('FFF5DC') if m else hx('4A3F6B'),13)
        c.save();c.new_path();c.rectangle(246,646,588,408);c.clip()
        if not m:
            for i in range(28):
                x=275+(i%7)*90;y=690+(i//7)*105;q=.25*sin(t*5+i)
                if i%4==0:prenda(c,x,y,.5,PAL[i%8],i+q)
                elif i%4==1:zapato(c,x,y,.5,PAL[(i+2)%8],i*.7+q)
                elif i%4==2:calcetin(c,x,y+60,.45,t,PAL[(i+4)%8],False,r=i+q)
                else:taza(c,x,y+40,.6,PAL[(i+1)%8])
        else:
            rr(c,246,985,588,90,0,hx('E0A35F'),9);line(c,[(270,850),(480,850)],18,WOOD);[rr(c,285+i*32,770-(i%2)*14,28,72+(i%2)*14,4,PAL[i],6) for i in range(5)];poly(c,[(680,990),(780,990),(765,930),(695,930)],ORG,9);[curve(c,(730,930),(730+a*.4,860),(730+a,840),16,GRN,6) for a in(-50,0,50)]
            k=pop(t,2.7);k and (el(c,560,800,70*k,74*k,YEL,11),rr(c,535,870,50,40,8,GREY,8));[line(c,[(560+100*cos(a*pi/4),800+100*sin(a*pi/4)),(560+128*cos(a*pi/4),800+128*sin(a*pi/4))],10,ORG) for a in range(4,9)] if k>0 else None
        c.restore()
        for e in(-1,1):
            x=540+e*120
            if m:c.new_path();c.arc(x,1165,44,pi*1.1,pi*1.9);fs(c,None,15)
            else:el(c,x,1150,50,54,WHITE,11);el(c,x+20*sin(t*6),1155,17,None,INK,0)
        c.new_path();c.move_to(152,1010);c.curve_to(170,1300,330,1425,540,1425);c.curve_to(750,1425,910,1300,928,1010);c.curve_to(860,1230,700,1230,540,1235);c.curve_to(380,1230,220,1230,152,1010);c.close_path();fs(c,HR,14);el(c,540,500,95,75,HR,14);el(c,540,1200,40,32,hx('D98F66'),10)
        c.new_path();c.arc(540,1290 if m else 1350,55,pi*.12 if m else pi*1.15,pi*.88 if m else pi*1.85);fs(c,None,15,WHITE)
        label(c,'NO ES PARA PRESUMIR',540,270,pop(t,.5),84,GREY,WHITE,-.02) if not m else label(c,'SITIO EN TU CABEZA',540,270,pop(t,2.45),96,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('E8413C'),hx('FFB05C'));rays(c,540,950,YEL,t,16,.3,.35);floor(c,hx('8E1F2A'));silla(c,540,1400,1.25);monton(c,540,1170,.8,t,4,280)
        text(c,'?',540,870+10*sin(t*5),380*pop(u,.5),WHITE,20)
        label(c,'¿Y TÚ?',540,270,pop(u,.05)*(1+.02*sin(t*6)),180,YEL,INK,-.04);label(c,'¿QUÉ HAY EN TU SILLA?',540,455,pop(u,1.0),80,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
