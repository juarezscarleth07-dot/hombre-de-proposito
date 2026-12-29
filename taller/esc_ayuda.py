from kit import *
from esc import floor,G,city
KEY=set('perderse tres horas preguntar rodrigo solo armario ninguna sofá espalda bien agua cuello fuerte todo puente firme columnas callarte hombre propósito vergüenza elige escucha burla concreto suspirar sábado primero llegar hermano vecino abrió pizza contar llamar hoy'.split())
WD=hx('B5713F');DK=hx('8A4B2A')
LK=dict(skin=hx('D09060'),hair=hx('2A1C18'),style='flat',beard=True)
def rod(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=hx('E2502F'),pants=hx('33507E'),tie=False),**LK,**h})
def bro(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=hx('2FA36B'),pants=hx('4A4050'),tie=False,skin=hx('D09060'),hair=hx('2A1C18'),style='cap',seed=1),**h})
def vec(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=hx('7A5CD0'),pants=hx('5A4632'),tie=False,skin=hx('F4C7A4'),hair=hx('D8D8DE'),style='tuft',must=True,glasses=True,seed=2),**h})
def sofa(c,x,y,k=1,r=0,part='all'):
    with at(c,x,y,k,r):
        S=hx('19A7A0');D=hx('12827D')
        if part in('all','back'):rr(c,-300,-330,600,260,50,S,12);line(c,[(0,-320),(0,-150)],8)
        if part in('all','front'):
            for e in(-1,1):rr(c,e*250-20,-30,40,40,8,DK,9)
            rr(c,-290,-160,580,140,30,D,12);line(c,[(0,-155),(0,-90)],8)
            for e in(-1,1):rr(c,e*300-60,-235,120,220,46,S,12)
def cat(c,x,y,k,t):
    with at(c,x,y,k):
        O=hx('F2A03D');c.new_path();c.move_to(70,-20);c.curve_to(150,-20,150,-120,110+15*sin(t*4),-150);fs(c,None,34);c.new_path();c.move_to(70,-20);c.curve_to(150,-20,150,-120,110+15*sin(t*4),-150);fs(c,None,18,O)
        el(c,0,-55,85,62,O,9)
        for e in(-1,1):poly(c,[(e*62,-150),(e*58,-215),(e*15,-185)],O,9)
        el(c,0,-135,72,60,O,9)
        for e in(-1,1):el(c,e*28,-142,14,18,WHITE,6);el(c,e*28,-140,6,None,INK,0);line(c,[(e*30,-112),(e*88,-118)],5);line(c,[(e*30,-104),(e*86,-98)],5)
        el(c,0,-118,9,7,hx('E8707A'),4)
def ward(c,x,y,k,t,bad=True,op=0):
    """armario 3 puertas, base en y"""
    with at(c,x,y,k,-.05 if bad else 0):
        rr(c,-300,-800,600,780,16,hx('5A3222') if op else WD,14)
        for e in(-1,1):rr(c,e*250-25,-26,50,30,6,DK,9)
        for i in range(3):
            q=(-.07,.06,-.05)[i]*(1 if bad else 0);xx=-195+i*195
            if op and i!=1:
                w=180*(1-.62*op);e=-1 if i==0 else 1
                rr(c,(xx-90 if e<0 else xx+90-w),-770,w,720,8,hx('D99A5B'),11)
            elif not op:
                with at(c,xx,-410+(20*(i-1) if bad else 0),1,q):
                    rr(c,-90,-360,180,720,8,hx('D99A5B'),11);rr(c,-60,-320,120,270,6,None,7,DK);rr(c,-60,0,120,300,6,None,7,DK);el(c,(60,-60,-60)[i],-22,15,None,YEL,7)
        rr(c,-325,-840,650,56,12,DK,12)
def drill(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):line(c,[(80,-40),(160,-40)],14,GREY);rr(c,-90,-80,170,80,20,YEL,9);poly(c,[(-70,-5),(-10,-5),(-25,100),(-85,100)],INK,8);rr(c,-105,85,100,40,8,YEL,8)
def screw(c,x,y,r):
    with at(c,x,y,.8,r):rr(c,-24,-40,48,18,6,GREY,6);poly(c,[(-10,-22),(10,-22),(0,36)],GREY,6)
def cactus(c,x,y,k=1):
    with at(c,x,y,k):
        for w,q in((86,INK),(64,GRN)):line(c,[(0,-20),(0,-300)],w,q);line(c,[(0,-120),(100,-120),(100,-220)],w*.66,q);line(c,[(0,-170),(-95,-170),(-95,-260)],w*.66,q)
def s1(c,t,s):
    m=t>=s[1]
    if not m:
        bg(c,hx('F2683C'),hx('FFD98A'));el(c,800,700,150,None,hx('FFF0B0'),0);floor(c,hx('D98B45'),1120);rr(c,-20,1210,1120,210,0,hx('5B606E'))
        for i in range(8):x=(i*200-t*800)%1500-200;rr(c,x,1310,110,18,6,WHITE,0)
        for i in range(2):cactus(c,(i*760-t*520)%1520-200,1190,.9)
        car(c,520,1370,hx('3C8FD9'),t,1.25,drv=lambda:head(c,45,-205,t,'wide','wavy',look=(sin(t*5),0),k=.52,sweat=True,**LK))
        x=850;rr(c,x-150,500,300,150,24,INK);text(c,f'{int(min(t/2.4,1)*3)}:{int(t*137)%60:02d} H',x,575,82,GRN)
    else:
        u=t-s[1];bg(c,hx('4FC3E8'),hx('E2F8FF'));cloud(c,200,560,.7,WHITE,8);floor(c,hx('6CC45C'),1150);rr(c,-20,1240,1120,180,0,hx('5B606E'))
        line(c,[(960,1220),(960,600)],34);line(c,[(960,1220),(960,600)],16,WD);poly(c,[(730,490),(960,490),(1035,560),(960,630),(730,630)],WHITE,11);text(c,'¡AQUÍ!',860,560,72,RED)
        vec(c,790,1300,t,.8,L=(-150,-230+20*sin(t*12)),R=(110,-60),eyes='happy',mouth='talk')
        car(c,330,1400,hx('3C8FD9'),t,1.15,drv=lambda:head(c,45,-205,t,'angry','line',look=(-.9,0),k=.52,**LK))
        bubble(c,300,740,470,150,(40,230),'¡Ya casi llego!',pop(u,.45),64)
    label(c,'¿PERDERSE 3 HORAS?',540,210,1,90,INK,WHITE,-.02);label(c,'¿O PREGUNTAR?',540,365,1 if m else pop(t,.3),108,YEL,INK,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('2FA36B'),hx('BFF0C8'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('1B6B45'));shadow(c,540,G,220);rod(c,540,G,t,1.25,L=(-100,-30),R=(165,-250),bL=60,bR=45,eyes='open',mouth='grin');drill(c,750,850,1.0,-.9+.05*sin(t*50));label(c,'RODRIGO',540,300,pop(t,.12),150,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('E8413C'),hx('FFB37A'));rays(c,540,850,YEL,t,18,.5,.35);floor(c,hx('8E1F2A'))
        rod(c,430,G,t,1.2,L=(-85,-60),R=(110,-130),bL=60,bR=-70,eyes='closed',mouth='talk',hr=-.08);bubble(c,540,400,900,220,(-60,210),'¡YO PUEDO SOLO!',pop(u,.1),102)
        poly(c,[(790,1160),(1000,1160),(970,G+10),(820,G+10)],GREY,12);q=cl((u-.45)/.8)
        for i in range(3):
            v=cl(q*1.5-i*.2)
            if 0<v<1:
                with at(c,lerp(600,895,v),lerp(1080,1200,v)-420*sin(v*pi),1,v*7+i):rr(c,-60,-80,120,160,6,WHITE,8);text(c,'?!',0,0,80,INK)
        text(c,'BASURA',895,1270,38,INK)
    else:
        u=t-s[2];bg(c,hx('F9C74F'),hx('FFF0C0'));dots(c,hx('FBD77A'),12);floor(c,hx('B07A20'));q=u*2;j=8*sin(t*32) if u<2.3 else 0
        ward(c,690,G+5,1.0,t);[screw(c,120+i*85,G+50+(i%2)*40,i*1.3) for i in range(5)]
        b=u>2.2;rod(c,250,G,t,1.05,L=(60,-150),R=(155,-160) if not b else (120,-250),bL=-30,bR=-20,lean=-.12+(.01*j if not b else 0),eyes='angry' if not b else 'wide',mouth='line' if not b else 'o',look=(.9,0),sweat=True)
        if b:el(c,250+126+25,G-420+2,22,None,YEL,8);label(c,'¡CLAC!',560,1080,pop(u,2.2,.2),120,RED,WHITE,-.12)
        label(c,'3 PUERTAS',540,240,pop(u,.55),104,INK,WHITE,-.03);label(c,'NINGUNA ABRE',540,390,pop(u,1.6),110,RED,WHITE,.02)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('8C6BE0'),hx('D9CBFF'));rr(c,90,430,230,290,14,hx('F2E3C0'),14);el(c,205,560,55,None,hx('E8707A'),8)
        P=[(-30,1700)]
        for i in range(8):P+=[(-30+i*150,1470-i*105),(120+i*150,1470-i*105)]
        P+=[(1170,2000),(-30,2000)];poly(c,P,hx('C9935A'),13)
        q=cl(t/3.1);x=lerp(230,480,q);y=1470-105*((x-30)/150)+20
        rod(c,x,y-20,t,.92,legs='walk',spd=8,lean=.42,L=(30,-270),R=(140,-260),bL=-20,bR=40,eyes='angry',mouth='frown',look=(.6,0),sweat=True)
        sofa(c,x+130,y-585,.85,-.34+.05*sin(t*8));label(c,'YO SOLITO',330,215,pop(t,.5),104,INK,WHITE,-.03)
        for i in range(3):text(c,'¡uf!',x-190-i*35,y-560-i*70+20*sin(t*8+i),60,WHITE,7) if (t*2+i*.4)%1.4<.8 else None
    else:
        u=t-s[1];bg(c,hx('3FB8C9'),hx('D3F5F5'));floor(c,hx('22707C'));sofa(c,690,1210,.95)
        for i in range(4):spark(c,[430,950,690,560][i],[900,860,790,1010][i],40*abs(sin(t*5+i)),YEL)
        label(c,'SOFÁ: 10/10',620,330,pop(u,.15),104,GRN,WHITE,-.03)
        if u>1.35:
            k=ease(u,1.35,.3)
            rod(c,300,G+60,t,1.0,lean=1.25*k,L=(-20,-60),R=(80,60),bL=60,bR=10,eyes='wide',mouth='wavy',hr=-.9*k,look=(.3,0),sweat=True)
            for i in range(3):spark(c,330+i*70,1050-(i%2)*50,34*abs(sin(t*9+i)),RED,7)
            label(c,'ESPALDA: 2/10',520,480,pop(u,1.7),100,RED,WHITE,.02)
def s4(c,t,s):
    m=t>=s[1];bg(c,hx('FFB45E'),hx('FFE5B8'))
    for i in range(6):rr(c,i*200-20,-20,90,1500,0,(1,1,1,.16),0)
    rr(c,640,480,330,400,14,hx('8FD3F5'),18,INK);floor(c,hx('9C5B28'))
    if not m:
        c.save();c.new_path();c.rectangle(500,300,560,590);c.clip();vec(c,805,1130,t,.72,legs='none',L=(-120,-190+20*sin(t*12)),R=(80,-60),eyes='open',mouth='talk',look=(-.8,.2));c.restore();rr(c,600,866,410,46,12,WHITE,12)
        rod(c,330,G,t,1.1,eyes='wide',mouth='line',look=(.9,-.4),L=(-110,-50),R=(110,-50));bubble(c,560,300,720,200,(230,170),'¿Cómo estás?',pop(t,.15),108)
        yy=1330-60*t/1.8
    else:
        u=t-s[1];rod(c,430,G+20,t,1.15,L=(-130,-130),R=(165,-410),bR=40,eyes='happy',mouth='grin',hr=.03*sin(t*5))
        x,y=430+1.15*165,G+20-1.15*560;rr(c,x-14,y-62,28,60,14,LK['skin'],8);yy=lerp(1270,985,ease(u,.1,1.1))
        vec(c,805,1130,t,.72,legs='none',L=(-60,-60),R=(80,-60),eyes='wide',mouth='o',look=(-.8,.2)) if 0 else None
    yy+=8*sin(t*3)
    c.new_path();c.move_to(-20,1960);c.line_to(-20,yy);[c.line_to(i*30,yy+12*sin(i*.7+t*5)) for i in range(38)];c.line_to(1110,1960);c.close_path();fs(c,(.2,.6,.88,.82),12,hx('E3F8FF'))
    if m:
        dx,dy=850+30*sin(t),yy+10*sin(t*4)
        with at(c,dx,dy,1.1,.1*sin(t*3)):el(c,0,0,90,52,YEL,10);el(c,-60,-62,46,None,YEL,10);el(c,-72,-70,8,None,INK,0);poly(c,[(-100,-64),(-145,-52),(-100,-42)],ORG,8)
        with at(c,130,yy+20,1,.3+.1*sin(t*2.4)):rr(c,-14,-130,28,150,6,WD,8);poly(c,[(-80,-130),(80,-130),(45,-240),(-45,-240)],hx('FF8FA3'),10)
        for i in range(5):q=(t*.7+i/5)%1;el(c,300+i*110,1460-q*330,12+i%3*7,None,(1,1,1,.5),5)
        label(c,'¡TODO BIEN!',540,290,pop(t-s[1],.75),140,GRN,WHITE,-.04)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('24305E'),hx('5668B5'));poly(c,[(440,-20),(640,-20),(960,1420),(120,1420)],(1,.95,.7,.25),0);floor(c,hx('161E40'));el(c,540,G+20,360,60,(1,.95,.7,.35),0)
        rod(c,540,G+10,t,1.1,L=(-130,-330),R=(130,-330),bL=-40,bR=40,eyes='wide',mouth='wavy',look=(0,-1),sweat=True);text(c,'?',540+8*sin(t*9),470,430*max(.01,pop(t,.05)),YEL,14)
    else:
        u=t-s[1];bg(c,hx('F58AB0'),hx('FFD9D0'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('A83E68'));w=.035*sin(t*7)
        rod(c,540,G+10,t,.95,L=(-165,-260),R=(165,-260),bL=-40,bR=40,eyes='wide',mouth='wavy',sweat=True,hy=10+3*sin(t*40),look=(0,-.8))
        with at(c,540,800,1,w):
            for i,(q,f,ww) in enumerate((('TRABAJO',hx('3C8FD9'),520),('LA CASA',YEL,440),('LA FAMILIA',GRN,480),('Y EL PERRO',hx('8C5BD6'),380))):
                k=pop(u,.1+i*.38,.25)
                if k>0:
                    with at(c,14*sin(t*7+i),-i*132,k):rr(c,-ww/2,-128,ww,124,14,f,11);text(c,q,0,-66,74,WHITE,8,maxw=ww-50)
def s6(c,t,s):
    bg(c,hx('6EC6F2'),hx('F3FBFF'));el(c,850,360,90,None,YEL);m=t>=s[1];u=t-s[1]
    c.new_path();c.rectangle(-20,1300,1140,700);fs(c,hx('2F8FC9'))
    for i,x in enumerate((130,403,676,950)):
        poly(c,[(x-55,860),(x+55,860),(x+75,1400),(x-75,1400)],hx('D9C3A0') if not m else (YEL if (u-.25-i*.22)>0 and u<9 else hx('D9C3A0')),13);[line(c,[(x-56-j*4,960+j*110),(x+56+j*4,960+j*110)],6) for j in range(4)]
        rr(c,x-100,1385,200,46,14,GREY,11)
    for x in(266,540,813):c.new_path();c.arc(x,950,82,pi,2*pi);fs(c,None,12)
    rr(c,-40,790,1160,90,0,hx('A98C66'),13);line(c,[(-20,720),(1100,720)],12);[line(c,[(i*90,720),(i*90,790)],9) for i in range(13)]
    for i,q in enumerate((RED,hx('8C5BD6'),YEL)):car(c,(i*470+t*230)%1500-200,795,q,t,.42,drv=lambda:head(c,45,-205,t,'happy','smile',k=.52,seed=1))
    for i in range(7):c.new_path();c.arc((i*190+t*60)%1330-120,1490+(i%2)*70,50,1.1*pi,1.9*pi);fs(c,None,10,hx('CBEBFF'))
    o=ease(t,s[1]-.15,.8)*1100
    for i in range(12):
        e=-1 if i%2 else 1;cloud(c,60+(i%4)*320+e*o+12*sin(t*2+i),1010+(i//4)*165,1.25,WHITE,8) if o<1090 else None
    label(c,'MUY FIRME...',540,480,pop(t,.35),110,INK,WHITE,-.03) if not m else label(c,'¡Y CON AYUDA!',540,480,pop(u,.8),116,GRN,WHITE,-.03)
    if m:[tick(c,x,1150,42,pop(u,.35+i*.22,.25),40) for i,x in enumerate((130,403,676,950))]
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('1C8F9C'),hx('BDEBDD'));rays(c,540,850,INK,t,al=.07);floor(c,hx('0F5660'));g=cl(t/2.3);j=6*g*sin(t*45)
        with at(c,540+j,G,1.15):
            guy(c,0,0,t,1,**{**dict(shirt=hx('E2502F'),pants=hx('33507E'),tie=False,L=(-125,-40),R=(125,-40),eyes='wide',mouth='tape',hd=None),**LK,'skin':tuple(lerp(a,b,g*.75) for a,b in zip(LK['skin'],RED))})
        for e in(-1,1):
            for i in range(4):q=(t*2+i/4)%1;el(c,540+j+e*(170+q*230),850-q*90,(14+q*44)*max(.1,g),None,(1,1,1,1-q*.6),6)
        for i,(x,y,r) in enumerate(((200,1130,-.1),(890,1130,.1),(180,560,.08),(900,560,-.08))):
            k=pop(t,.25+i*.35)
            if k>0:
                with at(c,x,y+10*sin(t*4+i),k,r):cloud(c,0,0,.95,WHITE,8);text(c,['estrés','miedo','dudas','líos'][i],0,0,66,INK)
        label(c,'"NO PASA NADA"',540,290,pop(t,.2),106,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('2C3E80'),hx('F2937A'));el(c,540,1010,170,None,hx('FFD98A'),0);c.new_path();c.rectangle(-20,1130,1140,900);fs(c,hx('1F4F8C'))
        el(c,540,1370,360,110,hx('F2D08F'),13);curve(c,(720,1330),(770,1100),(690,880),40,WD,out=10)
        for a in(-2.9,-2.2,-.9,-.2,.5,2.6):limb(c,(690,880),(690+190*cos(a),880+130*sin(a)+30),-34 if cos(a)>0 else 34,30,GRN)
        rod(c,470,1400,t,.72,L=(-70,-20),R=(70,-20),eyes='half',mouth='frown',look=(-.5,.3))
        line(c,[(250,1370),(250,1230)],26);line(c,[(250,1370),(250,1230)],12,WD);rr(c,110,1130,290,120,14,WD,11);text(c,'HABITANTES: 1',255,1190,46,WHITE,5,maxw=250)
        for i in range(8):c.new_path();c.arc((i*180+t*40)%1330-120,1470+(i%2)*50-(i%3)*0,48,1.1*pi,1.9*pi);fs(c,None,9,hx('8FC3F0'))
        label(c,'MÁS SOLO',540,360,pop(u,.35),140,WHITE,INK,-.03)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('FFCB52'),hx('FFF3CC'));rays(c,540,900,WHITE,t,18,.12,.5);floor(c,hx('D98B25'))
        for e in(-1,1):
            w=lerp(560,150,ease(t,.1,1.0));x0=-20 if e<0 else 1100-w
            rr(c,x0,130,w,1300,0,hx('B02A4A'),13);[line(c,[(x0+w*j/4,140),(x0+w*j/4,1420)],8) for j in(1,2,3)]
        rr(c,-30,90,1140,90,0,hx('7E1B34'),12);rod(c,540,G,t,1.15,L=(-95,-20),R=(95,-20),bL=65,bR=-65,eyes='open',mouth='smile',look=(0,-.3));label(c,'CON PROPÓSITO',540,340,pop(t,.7),112,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('4A9BE8'),hx('CDE9FF'));floor(c,hx('2A5FA0'));p=u<1.9;j=5*sin(t*40) if p else 0
        rr(c,560+j,830,440,565,20,hx('D9A05B'),14);rr(c,745+j,830,70,565,0,hx('F2D9A0'),8);text(c,'100 KG',780+j,1110,110,INK)
        if p:rod(c,370,G,t,1.0,lean=.42,L=(110,-190),R=(125,-120),bL=20,bR=10,eyes='angry',mouth='line',look=(.8,0),sweat=True)
        else:rod(c,300,G,t,1.05,L=(-90,-40),R=(80,-210),bR=70,eyes='open',mouth='talk',look=(.2,0));bubble(c,540,530,920,190,(-170,210),'Con esto no puedo solo',pop(u,1.95),82)
        label(c,'1. RECONÓCELO',540,260,pop(u,.1),108,GRN,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('5B3FA8'),hx('B69BF0'));dots(c,hx('6C50BA'),12);floor(c,hx('33206B'));sel=min(3,int(t/.55))%4;sel=[0,2,1,2][sel]
        for i,x in enumerate((200,540,880)):
            on=i==sel;poly(c,[(x-60,430),(x+60,430),(x+160,G+20),(x-160,G+20)],(1,.95,.6,.5 if on else .06),0)
            a=dict(eyes='open' if on else 'half',mouth='smile' if on else 'line',L=(-105,-40),R=(105,-40))
            if i==0:guy(c,x,G,t,.85,shirt=hx('F28AB2'),style='curly',hair=hx('A03A20'),tie=False,seed=4,**a)
            elif i==1:bro(c,x,G,t,.85,**a)
            else:guy(c,x,G,t,.85,shirt=YEL,style='long',hair=INK,skin=hx('A9683F'),tie=False,seed=5,**a)
        x=(200,540,880)[sel];y=690+14*sin(t*10);poly(c,[(x-55,y-60),(x+55,y-60),(x,y+20)],RED,11)
        label(c,'2. ELIGE BIEN',540,270,pop(t,.1),116,GRN,WHITE,-.03)
    else:
        u=t-s[1];m=u>1.15;bg(c,hx('FFD28A'),hx('FFF1D0'))
        c.new_path();c.rectangle(540,-20,600,2000);fs(c,hx('F2867A'),0);floor(c,hx('B5713F'));line(c,[(540,430),(540,1480)],14)
        bro(c,270,G,t,.95,L=(-80,-60),R=(185,-300),bR=40,eyes='open',mouth='smile',look=(.3,0))
        with at(c,335+.95*124,G-.95*470,1.25,.15+.04*sin(t*5)):
            c.new_path();c.move_to(-30,80);c.curve_to(-90,-10,-60,-120,20,-115);c.curve_to(100,-105,90,0,40,30);c.curve_to(20,50,20,90,-30,80);c.close_path();fs(c,hx('F2B48A'),11);c.new_path();c.move_to(-20,20);c.curve_to(-30,-70,50,-80,45,-20);c.curve_to(35,0,10,-10,5,20);fs(c,None,9)
        guy(c,810,G,t,.95,shirt=hx('4A4F6A'),style='curly',hair=hx('E8C23A'),tie=False,seed=3,L=(-130,-250) if m else(-90,-40),R=(70,-60),bL=-30,bR=60,eyes='happy',mouth='talk' if m else 'line',hr=-.12*abs(sin(t*10)) if m else 0)
        if m:[text(c,'¡JA!',(650,960,900)[i],(720,690,1170)[i]+16*sin(t*14+i*2),86,WHITE,9) for i in range(3)]
        tick(c,270,560,75,pop(u,.7),62);X_(c,810,570,75,pop(u,1.7),62);label(c,'ESCUCHA',270,330,pop(u,.3),92,GRN,WHITE,-.03);label(c,'SE BURLA',810,330,pop(u,1.25),92,RED,WHITE,.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('1F9E94'),hx('B5EFE0'));rays(c,540,900,WHITE,t,al=.14);floor(c,hx('0F5F5A'))
        for e in(-1,1):line(c,[(540+e*100,1100),(540+e*230,1430)],46);line(c,[(540+e*100,1100),(540+e*230,1430)],26,WD)
        for r,q in((370,RED),(285,WHITE),(200,RED),(110,WHITE),(50,YEL)):el(c,540,900,r,None,q,11)
        q=cl((t-.65)/.28);x,y=lerp(1250,548,q),lerp(350,895,q)
        if t>.6:
            with at(c,x,y,1+1.2*(1-q),-.65+(.12*sin(t*50)*max(0,1-(t-.93)*3) if q>=1 else 0)):line(c,[(0,0),(230,0)],24);line(c,[(0,0),(230,0)],11,GREY);poly(c,[(190,0),(250,-55),(330,-55),(280,0),(330,55),(250,55)],hx('3C8FD9'),10)
        label(c,'3. PIDE ALGO CONCRETO',540,290,pop(t,.1),84,GRN,WHITE,-.03)
    elif t<s[1]+1.35:
        u=t-s[1];bg(c,hx('7C8798'),hx('C3CBD6'));floor(c,hx('4A5262'));b=.5+.5*sin(u*4.5);rod(c,430,G,t,1.2,L=(-100,0),R=(100,0),eyes='closed',mouth='o',hy=14*b,lean=.06*b)
        for i in range(4):q=(u*.8+i/4)%1;cloud(c,620+q*330,830-q*90,.18+q*.35,WHITE,7)
        text(c,'aaay...',790,640,120,WHITE,11);X_(c,790,640,110,pop(u,.8),56)
    else:
        u=t-s[1]-1.35;bg(c,hx('F58A2B'),hx('FFE0A0'));rays(c,540,900,WHITE,t,al=.2)
        def scr():
            c.new_path();c.rectangle(-320,-520,640,130);fs(c,hx('2FA36B'),0);el(c,-200,-440,38,None,hx('D09060'),6);text(c,'Hermano',-140,-440,58,WHITE,al=0)
            k=pop(u,.05,.3)
            if k>0:
                with at(c,40,-240,k):rr(c,-230,-105,460,210,36,hx('BDF2C8'),8);text(c,'¿Me ayudas',0,-42,74,INK);text(c,'el sábado?',0,42,74,INK)
            if .55<u<.95:[el(c,-190+i*50,20+10*sin(t*14+i),15,None,GREY,0) for i in range(3)]
            k=pop(u,.95,.3)
            if k>0:
                with at(c,-50,60,k):rr(c,-210,-105,420,210,36,WHITE,8);text(c,'¡Claro!',0,-42,80,INK);text(c,'Llevo pizza',0,42,66,RED)
        phone(c,540,920,660,1050,1,-.03,hx('EFE6D8'),scr);label(c,'¡ASÍ SÍ!',540,290,pop(u,.15),124,GRN,WHITE,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('5F7FB8'),hx('B9CCEB'));floor(c,hx('3A4F7A'));line(c,[(800,130),(800,520),(960,520)],64);line(c,[(800,130),(800,520),(960,520)],40,GREY);el(c,800,430,70,46,hx('B8C0D0'),11)
        for i in range(12):q=(t*1.9+i/12)%1;a=-.9+i*.17;line(c,[(800-q*360*cos(a),430+q*200*sin(a)+520*q*q),(800-(q+.05)*360*cos(a),430+(q+.05)*200*sin(a)+520*(q+.05)**2)],14,hx('CBEBFF'))
        vec(c,560,G,t,1.05,L=(-150,-300+30*sin(t*16)),R=(170,-330+30*cos(t*16)),bL=-30,bR=30,eyes='wide',mouth='talk',look=(.5,-.5),sweat=True);el(c,560,G+30,430,60,(.75,.92,1,.7),8,hx('E3F8FF'))
        bubble(c,280,560,400,170,(150,170),'¡Ayuda!',pop(t,.7),100);label(c,'4. AYUDA TÚ TAMBIÉN',540,250,pop(t,.1),86,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F25C7A'),hx('FFD0B8'));rays(c,700,950,WHITE,t,al=.2);floor(c,hx('9E2A4E'))
        for x in(220,960):line(c,[(x,G+20),(x,560)],34);line(c,[(x,G+20),(x,560)],16,WHITE)
        rr(c,190,480,800,150,14,WHITE,13);[rr(c,196+i*49.5,486+(i+j)%2*0+j*69,49,69,0,INK,0) for i in range(16) for j in range(2) if (i+j)%2]
        x=lerp(-150,600,ease(u,0,.7));rod(c,x,G,t,1.05,legs='walk',spd=17,lean=.16,L=(-130,-110),R=(150,-60),eyes='open',mouth='grin',look=(.7,0))
        xx,yy=x+175,G-190;rr(c,xx-85,yy+20,170,100,14,RED,11);rr(c,xx-35,yy-14,70,40,12,None,11);rr(c,xx-85,yy+58,170,16,0,INK,0)
        r=u>.5;poly(c,[(230,1080),(x+120,1110 if not r else 1080),(950,1080)] if not r else [(x+110,1000),(x+230,960+20*sin(t*20))],None,0)
        if r:
            line(c,[(960,1080),(850,1150+20*sin(t*15)),(800,1260)],22,YEL);line(c,[(220,1080),(300,1190+20*sin(t*15)),(290,1290)],22,YEL)
            for i in range(16):q=u-.5;rr(c,(i*197)%1040,430+((i*131)%500)+q*420,24,34,4,[RED,YEL,GRN,hx('3C8FD9')][i%4],5)
        else:line(c,[(220,1080),(960,1080)],22,YEL)
        label(c,'¡EL PRIMERO!',540,300,pop(u,.55),124,YEL,INK,-.03)
def s12(c,t,s):
    if t<s[1]:
        for i,(y,q) in enumerate(((-20,hx('3C8FD9')),(790,hx('F2B632')))):c.new_path();c.rectangle(-20,y,1140,1950-y);fs(c,q,0)
        c.save();c.new_path();c.rectangle(540,790,600,1200);c.clip();bg(c,hx('F28A9B'));c.restore()
        def pf(x,y,k):rr(c,x-24*k,y-70*k,48*k,120*k,12,INK,8)
        rod(c,540,1010,t,1.0,legs='none',L=(-80,-60),R=(120,-255),bR=50,eyes='open',mouth='talk')
        pf(660,600,1)
        c.new_path();c.rectangle(-20,790,560,1200);fs(c,hx('F2B632'),0);c.new_path();c.rectangle(540,790,600,1200);fs(c,hx('F28A9B'),0)
        if t>1.0:bro(c,270,1560,t,.95,L=(-80,-60),R=(120,-255),bR=50,eyes='open',mouth='smile');pf(384,1175,1)
        else:text(c,'...',270,1150,170,INK)
        if t>1.9:vec(c,810,1560,t,.95,L=(-120,-255),R=(80,-60),bL=-50,eyes='happy',mouth='grin');pf(696,1175,1)
        else:text(c,'...',810,1150,170,INK)
        c.new_path();c.rectangle(-20,1480,1140,500);fs(c,hx('2A2347'),0);line(c,[(-20,790),(1100,790)],16);line(c,[(540,790),(540,1480)],16);line(c,[(-20,1480),(1100,1480)],16)
        label(c,'HERMANO',270,1410,pop(t,1.05),72,INK,WHITE,-.03);label(c,'VECINO',810,1410,pop(t,1.95),72,INK,WHITE,.03);label(c,'¡LLAMÓ!',540,215,pop(t,.4),120,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FFC928'),hx('FFF3C0'));o=ease(u,.75,.4);rays(c,540,900,WHITE,t,18,.4,.2+.5*o);floor(c,hx('C98A1A'));ward(c,540,G-10,.95,t,False,max(o,.001) if u>.75 else 0)
        if u>.75:cat(c,540,G-70,1.25,t);bubble(c,540,820,400,140,(0,170),'¡Por fin!',pop(u,1.0),84)
        a=dict(eyes='wide' if u>.75 else 'open',mouth='grin' if u>.75 else 'smile');h=-300 if u>.75 else -60
        rod(c,150,G+60,t,.8,L=(-90,h),R=(110,h),look=(.6,0),**a);bro(c,930,G+60,t,.8,L=(-110,h),R=(90,h),look=(-.6,0),**a)
        label(c,'¡ABRIÓ!',540,300,pop(u,.8),150,GRN,WHITE,-.04)
def pizza(c,x,y,r,cut,t):
    for i in range(8):
        a=i*pi/4;d=cut[i] if i<len(cut) else 0
        if d>1.5:continue
        with at(c,x+d*r*cos(a+pi/8),y+d*r*sin(a+pi/8),1,a):
            c.new_path();c.move_to(0,0);c.arc(0,0,r,0,pi/4);c.close_path();fs(c,hx('D9923F'),10);c.new_path();c.move_to(12,5);c.arc(0,0,r*.86,.03,pi/4-.03);c.close_path();fs(c,hx('FFD45C'),0)
            for p,b in((.62,.2),(.6,.6),(.33,.4)):el(c,r*p*cos(b),r*p*sin(b),r*.085,None,RED,5)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('E2502F'),hx('FFB071'))
        for i in range(14):
            for j in range(20):
                if (i+j)%2:rr(c,i*90-60,j*100-20,90,100,0,(1,1,1,.13),0)
        rr(c,130,520,820,820,24,hx('E8D2A8'),14);d=ease(t,.75,1.2)*.52;pizza(c,540,930,350,[0,d,0,0,d,0,0,d],t)
        for i,(a,q,sk) in enumerate(((1,hx('E2502F'),LK['skin']),(4,hx('2FA36B'),LK['skin']),(7,hx('7A5CD0'),hx('F4C7A4')))):
            aa=a*pi/4+pi/8;rr_=lerp(900,315,ease(t,.2,.5))+d*350;hx_,hy_=540+rr_*cos(aa),930+rr_*sin(aa);limb(c,(540+1200*cos(aa),930+1200*sin(aa)),(hx_,hy_),0,70,q);el(c,hx_,hy_,50,None,sk,11)
        label(c,'¡PIZZA!',540,290,pop(t,.55),140,YEL,INK,-.04)
    else:
        u=t-s[1];bg(c,hx('3A2F6B'),hx('8C6BB8'));rr(c,110,480,260,260,14,hx('1A2050'),14);el(c,280,570,40,None,hx('FFF1B8'),0);[spark(c,150+i*50,640+(i%2)*40,9,WHITE,0) for i in range(4)]
        el(c,880,620,260,None,(1,.85,.5,.25),0);line(c,[(930,660),(930,1360)],22);poly(c,[(810,680),(1050,680),(1000,500),(860,500)],YEL,11);floor(c,hx('241C4A'))
        sofa(c,540,G,1.25,0,'back');cat(c,560,G-395,.62,t)
        rr(c,180,G-200,720,175,34,hx('12827D'),13)
        for f,x,h in((bro,315,-4),(rod,540,2),(vec,765,5)):
            f(c,x,G+45,t,.72,legs='sit',L=(-75,-90),R=(95,-215+10*sin(t*5+h)),bL=50,bR=60,eyes='happy',mouth='talk' if (t*1.1+h)%3<1 else 'grin',hr=.05*sin(t*4+h))
            with at(c,x+80,G+45-265+7*sin(t*5+h),.9,.3):poly(c,[(-45,-50),(45,-50),(0,60)],hx('FFD45C'),9);rr(c,-52,-66,104,28,12,hx('D9923F'),8);el(c,0,-14,13,None,RED,4)
        for e in(-1,1):rr(c,540+e*375-75,G-290,150,275,56,hx('19A7A0'),13)
        label(c,'EL FAMOSO SOFÁ',540,300,pop(u,.3),100,INK,YEL,-.03)
def s14(c,t,s):
    if t<s[1]:
        v=t>=1.95;bg(c,hx('2FA8D8') if v else hx('8A93A6'),hx('D8F4FF') if v else hx('CBD1DB'))
        if v:rays(c,540,900,WHITE,t,16,.2,.3)
        floor(c,GRN if v else hx('565E70'));y=(690 if v else 830+8*sin(t*30))
        if v:
            for f,x in((bro,220),(rod,540),(vec,860)):f(c,x,G,t,.92,L=(-120,-490),R=(120,-490),bL=-40,bR=40,eyes='happy' if t>2.4 else 'open',mouth='grin')
        else:rod(c,540,G+20,t,.95,L=(-150,-290),R=(150,-290),bL=-50,bR=50,eyes='wide',mouth='wavy',sweat=True,look=(0,-.7),hy=12) 
        y=G-.92*640-66 if v else G-.95*445-250+5*sin(t*30)
        if not v:[limb(c,(540+e*82,G-300),(540+e*230,y+85),e*40,34,hx('E2502F')) or el(c,540+e*230,y+80,25,None,LK['skin'],9) for e in(-1,1)]
        with at(c,540,y,1,0 if v else .06*sin(t*6)):rr(c,-480,-60,960,115,50,WD,14);[el(c,e*480,-3,34,58,hx('F2D9A0'),11) for e in(-1,1)];text(c,'LA VIDA',0,-2,86,WHITE,9)
        label(c,'NO ES: YO CON TODO',540,240,pop(t,.35),84,GREY,WHITE,-.02);label(c,'ES: ¿QUIÉN CONMIGO?',540,390,pop(t,2.1),88,GRN,WHITE,.02)
        if t>1.6:line(c,[(90,255),(90+900*ease(t,1.6,.25),225)],18,RED)
    else:
        u=t-s[1];bg(c,hx('F2A03D'),hx('FFE9A8'));rays(c,540,930,WHITE,t,al=.25);sel=int(u*2.6)%4
        def scr():
            text(c,'CONTACTOS',0,-370,74,INK)
            for i,(q,f) in enumerate((('Hermano',GRN),('Amigo',hx('3C8FD9')),('Vecino',hx('8C5BD6')),('Papá',RED))):
                y=-230+i*175;rr(c,-275,y-72,550,148,24,YEL if i==sel else hx('F1F3F7'),8);el(c,-195,y,50,None,f,8);el(c,-195,y-12,17,None,WHITE,0);c.new_path();c.arc(-195,y+34,30,pi,2*pi);c.close_path();fs(c,WHITE,0);text(c,q,-120,y,72,INK,al=0)
        phone(c,540,920,680,960,pop(u,.02),.02*sin(t*4),WHITE,scr)
        label(c,'¿Y TÚ?',540,290,pop(u,.05)*(1+.02*sin(t*6)),180,YEL,INK,-.04);label(c,'¿A QUIÉN LLAMAS HOY?',540,1420,pop(u,.8),82,INK,WHITE,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
