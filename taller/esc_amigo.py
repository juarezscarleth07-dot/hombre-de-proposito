from kit import *
from esc import floor,G
KEY=set('quedamos mentira cariñosa fermín trescientos nadie domingo paco amigo cuatro falta pulgares retraso pelearon nada problema planta golpe luego riego nevera propósito llama hoy acordé martes ocho dos bien verdad fijo basura llamó asustado oírte horas barrer pierde llamaré quién'.split())
SH=hx('E5A21B');SK=hx('A9683F');HR=hx('E4E0D8');PS=hx('2F9E6E');PH=hx('D0602C')
LK=dict(skin=SK,hair=HR,style='none',beard=True,glasses=True)
LP=dict(skin=hx('F7C6A0'),hair=PH,style='tuft',must=True)
def fer(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('4A3B5C'),tie=False),**LK,**h})
def pac(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=PS,pants=hx('5B4636'),tie=False,seed=2),**LP,**h})
def heart(c,x,y,k,f=RED,lw=12,r=0):
    with at(c,x,y,k,r):c.new_path();c.move_to(0,150);c.curve_to(-250,-10,-150,-210,0,-80);c.curve_to(150,-210,250,-10,0,150);c.close_path();fs(c,f,lw)
def thumb(c,x,y,k,r=0,f=YEL):
    with at(c,x,y,k,r):
        c.new_path();c.move_to(-40,-10);c.curve_to(-10,-50,0,-80,0,-125);c.curve_to(50,-135,55,-60,40,-25);c.line_to(-40,60);c.close_path();fs(c,f,10)
        for i in range(4):rr(c,-20,-35+i*32,105-i*8,36,18,f,8)
        rr(c,-60,-30,56,130,14,f,9);rr(c,-105,-40,54,150,10,hx('3C8FD9'),9)
def web(c,x,y,r,e=1):
    A=[i*pi/8*e+(0 if e>0 else pi) for i in range(5)]
    for a in A:line(c,[(x,y),(x+r*cos(a),y+r*sin(a))],5,(1,1,1,.9))
    for q in(.35,.62,.9):line(c,[(x+r*q*cos(a),y+r*q*sin(a)) for a in A],4,(1,1,1,.9))
def mobile(c,x,y,r=0,k=1):
    with at(c,x,y,k,r):rr(c,-26,-48,52,96,12,hx('2A2733'),8);rr(c,-16,-36,32,66,4,hx('BDF4FF'),0)
def plant(c,x,y,t,d,k=1,face=True):
    """d: 0 sana, 1 seca"""
    G1=hx('3DB865');B1=hx('A5793F');m=tuple(lerp(a,b,d) for a,b in zip(G1,B1))
    with at(c,x,y,k):
        sw=8*sin(t*3)*(1-d);tx,ty=(170*d+sw,-470+190*d*d)
        curve(c,(0,-160),(-30+20*d,-420+60*d),(tx,ty),22,m,7)
        for i,(q,e) in enumerate(((.25,-1),(.42,1),(.6,-1),(.76,1))):
            px,py=2*(1-q)*q*(-30)+q*q*tx,-160+2*(1-q)*q*(-260)+q*q*(ty+160)
            with at(c,px,py,1,e*(.1+d*1.1)):c.new_path();c.move_to(0,0);c.curve_to(e*40,-75,e*130,-70,e*165,-15);c.curve_to(e*110,35,e*45,30,0,0);c.close_path();fs(c,m,9)
        with at(c,tx,ty,1,d*1.0+.06*sin(t*3)):
            for i in range(8 if d<.75 else 4):a=i*pi/4;el(c,72*cos(a),72*sin(a),40,None,tuple(lerp(a2,b2,d) for a2,b2 in zip(hx('F47CB0'),hx('9C7B5A'))),8)
            el(c,0,0,62,None,tuple(lerp(a2,b2,d) for a2,b2 in zip(YEL,hx('C9A56A'))),9)
            for e in(-1,1):el(c,e*22,-8,8,12,INK,0)
            c.new_path();c.arc(0,10 if d<.5 else 36,22,*((pi*.15,pi*.85) if d<.5 else (pi*1.2,pi*1.8)));fs(c,None,7)
        poly(c,[(-130,-170),(130,-170),(95,20),(-95,20)],hx('D9653B'),12);rr(c,-150,-200,300,60,14,hx('E87B4F'),11);text(c,'AMISTAD',0,-70,48,WHITE,6)
def s1(c,t,s):
    if t<s[1]:
        bg(c,hx('5BC0EB'),hx('D6F3FF'));cloud(c,200+t*15,560,.7,WHITE,8);cloud(c,900+t*15,480,.6,WHITE,8);floor(c,hx('F2D9A8'),1290);rr(c,-20,1420,1120,600,0,hx('5B606E'))
        a=120*t;fer(c,360-a,1390,t,.95,flip=-1,legs='walk',spd=9,L=(-120,-60),R=(150,-330+25*sin(t*14)),bR=40,eyes='happy',mouth='grin')
        pac(c,720+a,1390,t,.95,legs='walk',spd=9,L=(-120,-60),R=(150,-330+25*sin(t*13)),bR=40,eyes='happy',mouth='grin')
        bubble(c,300,660,500,140,(-10,120),'¡A ver si quedamos!',pop(t,.1),62);bubble(c,800,560,400,130,(40,190),'¡Eso, eso!',pop(t,.7),66)
    else:
        u=t-s[1];bg(c,hx('E8487E'),hx('FFC1D3'));rays(c,540,900,WHITE,t,18,.3,.2);floor(c,hx('9E1F4E'))
        rr(c,300,1200,480,200,14,CREAM);text(c,'Nº 1',540,1300,120,INK)
        with at(c,540,1010,1,.05*sin(t*5)):
            heart(c,0,-60,1.55*pop(u,.02),RED,10)
            for e in(-1,1):
                el(c,e*70,-110,38,46,WHITE,8) if e<0 else line(c,[(40,-100),(75,-118),(110,-100)],12)
            el(c,-60,-100,13,None,INK,0);c.new_path();c.arc(0,-40,60,pi*.1,pi*.9);fs(c,None,11);el(c,-120,-50,24,14,(1,.7,.7,.6),0);el(c,120,-50,24,14,(1,.7,.7,.6),0)
        for e in(-1,1):
            for i in range(3):spark(c,540+e*(330+i*45),720+i*200,46*abs(sin(t*5+i)),YEL)
        label(c,'MENTIRA CARIÑOSA',540,600,pop(u,.45),88,YEL,INK,.03)
    title(c,'"A VER SI','QUEDAMOS..."',104,116)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('27A599'),hx('BFF0DF'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('15695F'));shadow(c,540,G,220);fer(c,540,G,t,1.25,L=(-110,-60),R=(165,-300+25*sin(t*14)),bR=50,eyes='open',mouth='grin',look=(.3,0));label(c,'FERMÍN',540,330,pop(t,.1),160,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('6C5CE0'),hx('C7BFFF'));dots(c,hx('7B6CE6'))
        def f():
            N=['Fontanero','Juan (¿cuál?)','NO CONTESTAR','Dentista','El otro Juan','Taller coche','Primo de Luis','Gimnasio 2019','Señor del sofá','Juan 3','Pizza','¿¿Quién es??']
            for i in range(26):
                y=-430+i*128-u*620
                if -560<y<520:
                    el(c,-205,y,44,None,[RED,ORG,GRN,TEAL,hx('F47CB0')][i%5],6);text(c,N[i%12],-140,y,56,INK,al=0,maxw=370);line(c,[(-260,y+64),(260,y+64)],3,GREY)
        phone(c,540,940,640,1040,1,.02*sin(t*5),CREAM,f);label(c,'300 CONTACTOS',540,270,pop(u,.1),116,RED,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('8E9BB8'),hx('CBD3E3'));floor(c,hx('5C6784'));rr(c,640,480,300,330,16,hx('B9D3EE'),14);line(c,[(790,480),(790,810)],12);[line(c,[(660+i*52,500+((t*500+i*90)%260)),(655+i*52,540+((t*500+i*90)%260))],6,hx('6A8FBF')) for i in range(5)]
        rr(c,140,900,800,400,70,hx('B5483F'));rr(c,110,1080,130,310,50,hx('C9584E'));rr(c,840,1080,130,310,50,hx('C9584E'));rr(c,230,1180,620,160,40,hx('D66A5F'))
        fer(c,520,1390,t,1.05,legs='sit',L=(-90,-60),R=(120,-120),bR=30,eyes='half',mouth='line',look=(.7,.5),hr=.06);mobile(c,520+1.05*120,1390-157-150,.15,1.1);web(c,250,905,150)
        x=1150-u*420;
        for i in range(9):el(c,x+18*cos(i*2+t*6),1440+18*sin(i*3+t*6),46-i*3,None,None,5,hx('8A6A3A'))
        label(c,'DOMINGO, 17:00',540,270,pop(u,.1),112,INK,WHITE,-.03)
def polaroid(c,x,y,k,r,t,cap='PACO Y YO'):
    with at(c,x,y,k,r):
        rr(c,-300,-340,600,700,12,WHITE,12);rr(c,-255,-300,510,510,6,hx('8FD8F5'),8);c.save();c.new_path();c.rectangle(-255,-300,510,510);c.clip()
        el(c,170,-230,50,None,YEL,7);c.new_path();c.rectangle(-300,130,600,200);fs(c,hx('6CC45C'),8)
        fer(c,-110,400,t,.88,L=(-120,-60),R=(90,-60),eyes='happy',mouth='grin',hr=.08);pac(c,115,400,t,.88,L=(-90,-60),R=(120,-60),eyes='happy',mouth='grin',hr=-.08);c.restore();rr(c,-255,-300,510,510,6,None,8);text(c,cap,0,285,76,INK)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('F2A03D'),hx('FFE3AE'));dots(c,hx('F5AF58'));polaroid(c,540,920,1.15*pop(t,.02),-.05+.02*sin(t*4),t);label(c,'MEJOR AMIGO',540,290,pop(t,.35),120,GRN,WHITE,.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('4D7CF0'),hx('B5CCFF'));n=min(4,1+int(u/.36))
        for i in range(12):q=(u*.9+i*.083)%1;[(rr(c,-60,-70,120,140,8,WHITE,7),rr(c,-60,-70,120,34,8,RED,7)) for _ in(0,) if not c.save() and not c.translate(120+(i*257)%860,300+q*1300) and not c.rotate(q*6+i)];c.restore()
        rr(c,250,620,580,640,30,WHITE,14);rr(c,250,620,580,150,30,RED,14);[rr(c,350+i*330,575,44,100,18,GREY,9) for i in(0,1)];text(c,'AÑO',540,697,100,WHITE);text(c,str(n),540,1010,430*(1+.12*max(0,1-((u%.36)/.12))),INK)
        label(c,'CUATRO AÑOS',540,300,pop(u,.05),116,YEL,INK,-.03)
    else:
        u=t-s[2];bg(c,hx('35B58A'),hx('C5F2DC'));floor(c,hx('1D7354'))
        fer(c,235,G,t,.92,L=(-90,-50),R=(90,-225),bR=60,eyes='happy',mouth='talk');mobile(c,235+.92*95,G-.92*400,-.15);pac(c,845,G,t,.92,flip=-1,L=(-90,-50),R=(90,-225),bR=60,eyes='happy',mouth='talk');mobile(c,845-.92*95,G-.92*400,.15)
        bubble(c,330,590,500,150,(-70,160),'¡Sin falta!',pop(u,.1),82);bubble(c,750,430,500,150,(90,310),'¡Sin falta!',pop(u,.45),82,YEL);web(c,0,130,240);web(c,1080,130,240,-1);label(c,'(FALTÓ)',540,1180,pop(u,.8),92,RED,WHITE,-.06)
def snail(c,x,y,k,t):
    with at(c,x,y,k):
        c.new_path();c.move_to(-230,0);c.curve_to(-120,-70,60,-40,120,-60);c.curve_to(120,-180,250,-180,240,-60);c.curve_to(240,0,200,0,150,0);c.close_path();fs(c,hx('F2C879'),12)
        for e in(0,1):line(c,[(170+e*45,-140),(180+e*60,-215+6*sin(t*6+e))],10);el(c,180+e*60,-222+6*sin(t*6+e),24,None,WHITE,7);el(c,187+e*60,-220+6*sin(t*6+e),9,None,INK,0)
        c.new_path();c.arc(195,-75,24,.1*pi,.9*pi);fs(c,None,8);el(c,-40,-120,125,115,hx('C9653F'),12);c.new_path()
        for i in range(40):a=i*.35;c.line_to(-40+(100-i*2.4)*cos(a),-120+(92-i*2.2)*sin(a))
        fs(c,None,9)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('FF7F6B'),hx('FFD9B8'));floor(c,hx('B3402F'))
        for x,q in((40,hx('7FD3E8')),(680,hx('B9A5F2'))):rr(c,x,760,360,640,24,q,14)
        c.save();c.new_path();c.rectangle(46,766,348,628);c.clip();fer(c,215,1480,t,.95,L=(-60,-120),R=(60,-120-14*abs(sin(t*12))),bL=50,bR=-50,eyes='half',mouth='line',look=(0,.8));c.restore()
        c.save();c.new_path();c.rectangle(686,766,348,628);c.clip();pac(c,865,1480,t,.95,L=(-60,-120),R=(60,-120-14*abs(sin(t*11))),bL=50,bR=-50,eyes='half',mouth='line',look=(0,.8));c.restore()
        mobile(c,215,1250,0,1.15);mobile(c,865,1250,0,1.15)
        for i in range(6):
            q=(t*.75+i/6)%1;e=1 if i%2 else -1;x=540-e*330*cos(q*pi) if 0 else lerp(220,860,q if e>0 else 1-q);thumb(c,x,740-(350 if e>0 else 170)*sin(q*pi),.8,.2*sin(t*8+i),YEL if e>0 else hx('9AF0C0'))
        label(c,'PULGAR VA, PULGAR VIENE',540,240,pop(t,.1),76,INK,WHITE,-.02)
    else:
        u=t-s[1];bg(c,hx('8C5BD6'),hx('E3CBFF'));floor(c,hx('4F2A8A'));x=180+u*105;
        for i in range(12):el(c,x-280-i*60,G+12,22,7,(1,1,1,.4),0)
        snail(c,x+90,G,1.45,t)
        with at(c,x+30,G-335,1,.04*sin(t*4)):
            rr(c,-170,-150,340,160,20,hx('F7A6C4'),12);c.new_path();c.move_to(-170,-120);[c.curve_to(-170+i*68,-70,-102+i*68,-70,-102+i*68,-120) for i in range(5)];c.line_to(170,-150);c.line_to(-170,-150);c.close_path();fs(c,WHITE,9);text(c,'FELIZ',0,-45,70,RED,6)
            for i in range(3):line(c,[(-90+i*90,-155),(-90+i*90,-235)],24);line(c,[(-90+i*90,-155),(-90+i*90,-235)],12,[YEL,TEAL,ORG][i]);el(c,-90+i*90,-262,13,22+4*sin(t*15+i),ORG,6)
        bubble(c,730,640,460,150,(-60,130),'¡Voy, voy!',pop(u,.25),84);label(c,'2 DÍAS TARDE',540,290,pop(u,1.6),126,RED,WHITE,-.04)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('3C8FD9'),hx('BFE2FF'));rays(c,540,300,WHITE,t,12,.1,.2);floor(c,hx('24548A'),1440);poly(c,[(60,1230),(1020,1230),(1120,1480),(-40,1480)],hx('EFE6D2'),14)
        for i in range(3):line(c,[(80,900+i*95),(1000,900+i*95)],24);line(c,[(80,900+i*95),(1000,900+i*95)],12,[RED,WHITE,RED][i])
        for x in(80,1000):rr(c,x-28,840,56,420,14,hx('2A2733'))
        u=10*sin(t*5)
        for f,x,e in((fer,310,1),(pac,770,-1)):
            f(c,x,1400,t,1.05,flip=e,L=(-190,-215+u),R=(190,-215+u),bL=-30,bR=30,eyes='open',mouth='line',look=(.6,0),hr=.06*sin(t*4))
            for q in(-1,1):el(c,x+q*200,1400-157-226+u,50,46,RED,10)
        label(c,'0 GOLPES',540,290,pop(t,.2),130,YEL,INK,-.03);label(c,'0 INSULTOS',540,480,pop(t,1.2),96,WHITE,INK,.03)
    else:
        u=t-s[1];bg(c,hx('2D2A5E'),hx('7B74C9'));floor(c,hx('1B1940'));poly(c,[(400,130),(680,130),(800,1300),(280,1300)],(1,.95,.6,.25),0)
        rr(c,430,1080,220,320,14,hx('C9A56A'));rr(c,400,1050,280,50,12,hx('E0C080'));c.new_path();c.move_to(450,1045);c.line_to(630,1045);c.line_to(605,945);c.line_to(475,945);c.close_path();fs(c,RED);el(c,540,995,34,None,WHITE,8);curve(c,(430,925),(540,840),(650,925),46,RED,9);web(c,632,935,150)
        fer(c,190,G,t,.95,L=(75,-125),R=(-75,-105),bL=50,bR=50,eyes='half',mouth='line',look=(.9,.1));pac(c,890,G,t,.95,flip=-1,L=(75,-125),R=(-75,-105),bL=50,bR=50,eyes='half',mouth='line',look=(.9,.1))
        bubble(c,270,600,380,140,(-60,140),'Llama tú',pop(u,.2),78);bubble(c,800,480,400,140,(70,260),'No, no, tú',pop(u,.75),74);label(c,'NADIE HIZO NADA',540,270,pop(u,1.25),100,RED,WHITE,-.03)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('FFD25E'),hx('FFF2C4'));rays(c,540,800,WHITE,t,al=.35);floor(c,hx('C98A2B'));plant(c,540,G-20,t,0,1.45*pop(t,.02,.3))
        for i in range(4):q=(t*.5+i/4)%1;heart(c,250+i*190,900-q*420,.25*min(1,(1-q)*3),RED,8)
        label(c,'COMO UNA PLANTA',540,270,pop(t,.7),104,GRN,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F2614B'),hx('FFC29E'));floor(c,hx('A03222'));plant(c,480,G-20,t,0,1.2);a=-.9+.5*ease(u,.1,.25)
        with at(c,1010,1080,1,a):line(c,[(0,0),(-30,-400)],44);line(c,[(0,0),(-30,-400)],24,hx('B5713F'));rr(c,-190,-510,300,170,24,GREY)
        X_(c,860,820,120,pop(u,.45),60);label(c,'¿DE GOLPE? NO',540,300,pop(u,.05),112,INK,WHITE,.03)
    else:
        u=t-s[2];n=int(u/.42)%2;d=ease(u,.1,2.1)*.98;bg(c,hx('2A3468') if n else hx('8FD3F5'),hx('6A78B8') if n else hx('E3F6FF'));floor(c,hx('33406E') if n else hx('B98A4A'))
        q=(u/.42)%1;el(c,100+880*q,700-250*sin(q*pi),70,None,hx('FFF1B8') if n else YEL,10)
        fer(c,270,G,t,1.05,L=(-90,-50),R=(130,-170),bR=30,eyes='half',mouth='talk',look=(-.8,-.2))
        with at(c,440,1130,1,.05*sin(t*6)):curve(c,(-60,-10),(-130,60),(-50,90),16,hx('3C8FD9'),7);rr(c,-60,-20,150,130,20,hx('5AA9E8'),11);line(c,[(90,70),(170,-20)],34);line(c,[(90,70),(170,-20)],16,hx('5AA9E8'));web(c,-55,-15,80)
        plant(c,790,G-10,t,d,1.0);bubble(c,330,640,400,140,(-40,130),['Luego...','Mañana...','El lunes...'][min(2,int(u/.8))],pop(u,.02,.2),80);label(c,'"LUEGO LA RIEGO"',540,260,pop(u,.1),100,RED,WHITE,-.03)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('5A6480'),hx('A3ADC4'));floor(c,hx('383F55'));cloud(c,300,420,1,hx('6E7890'));cloud(c,850,460,1,hx('6E7890'))
        for i in range(16):q=(t*1.8+i*.37)%1;line(c,[(i*70,500+q*850),(i*70-12,550+q*850)],7,hx('BDD8F2'))
        b=12*abs(sin(t*6));fer(c,540+20*t,G,t,.95,legs='walk',spd=6,L=(-140,-330),R=(140,-330),bL=-30,bR=30,eyes='wide',mouth='wavy',look=(0,-.6),sweat=True)
        with at(c,540+20*t,G-790+b,1,.05*sin(t*6)):poly(c,[(-250,130),(-300,-20),(-190,-160),(20,-190),(220,-140),(300,10),(230,130)],hx('8A7F8F'),14);text(c,'PROBLEMA',0,-20,100,WHITE,9)
    else:
        u=t-s[1];bg(c,hx('1E2350'),hx('474F8E'));floor(c,hx('12163A'));poly(c,[(690,640),(690,1390),(60,1440),(60,1100)],(1,.95,.7,.16),0)
        rr(c,620,480,380,910,34,hx('E9F1F5'),14);line(c,[(620,800),(1000,800)],11);line(c,[(665,650),(665,750)],24);line(c,[(665,860),(665,1010)],24)
        for e in(-1,1):el(c,825+e*62,600,34,44,WHITE,9);el(c,825+e*62-10,606,13,None,INK,0)
        c.new_path();c.arc(825,665,44,.15*pi,.85*pi);fs(c,None,11);[rr(c,745+i*95,880+(i%2)*110,70,60,10,[RED,YEL,TEAL][i],8) for i in range(3)]
        rr(c,190,1200,250,50,16,hx('8A4B2A'));[line(c,[(225+i*180,1250),(210+i*210,1395)],20) for i in(0,1)]
        fer(c,310,1370,t,1.0,legs='sit',L=(-60,-70),R=(150,-190+25*sin(t*7)),bR=30,eyes='open',mouth='talk',look=(.8,-.3),brow=-10)
        bubble(c,290,560,480,190,(-10,190),'¿Tú qué harías?',pop(u,.35),72);bubble(c,820,400,300,120,(0,110),'Brrrr...',pop(u,1.35),66,hx('BDF4FF'));label(c,'TERAPIA CONGELADA',540,240,pop(u,1.0),92,INK,YEL,-.02)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('3A2C6E'),hx('7A5FC0'));floor(c,hx('241A4A'));w=1+.6*ease(t,.1,.9);poly(c,[(540-190*w,600),(540+190*w,600),(540+260*w,1390),(540-260*w,1390)],YEL,0);rays(c,540,980,hx('FFF3B0'),t,16,.3,.35);poly(c,[(540-190*w+24,624),(540+190*w-24,624),(540+260*w-24,1390),(540-260*w+24,1390)],hx('FFF6CF'),0)
        fer(c,540,G,t,1.15,L=(-92,-20),R=(92,-20),bL=70,bR=-70,eyes='open',mouth='smile',look=(0,-.3));label(c,'CON PROPÓSITO',540,300,pop(t,.75),120,YEL,INK,-.03)
    else:
        u=t-s[1];w=u>2.6;bg(c,hx('2FB36B') if not w else hx('F58AB0'),hx('BFF2CF') if not w else hx('FFE0EC'));rays(c,540,900,WHITE,t,al=.18)
        if not w:
            def f():
                pac(c,0,330,t,.85,eyes='open',mouth='smile');rr(c,-300,60,600,520,0,hx('2A2F4F'),8);text(c,'PACO',0,135,100,WHITE);text(c,'amigo de siempre',0,215,46,hx('BFD0FF'));k=1+.08*sin(t*12);el(c,0,360,92*k,None,GRN,9);line(c,[(-34,350),(0,385),(44,325)],0);curve(c,(-42,345),(0,415),(42,345),26,WHITE)
            phone(c,540,930,600,1080,1,0,hx('8FD8F5'),f);a=ease(u,.25,.35);x,y=lerp(1100,640,a),lerp(1650,1340+14*sin(t*12),a);limb(c,(1150,1800),(x+70,y+80),0,120,SH);line(c,[(x+60,y+70),(x,y)],76);line(c,[(x+60,y+70),(x,y)],58,SK)
        else:
            v=u-2.6;floor(c,hx('B04A75'));fer(c,330,G,t,1.15,L=(-90,-50),R=(90,-225),bR=60,eyes='happy',mouth='talk');mobile(c,330+1.15*97,G-1.15*400,-.15,1.15);bubble(c,640,560,740,230,(-240,190),'Me acordé de ti',pop(v,.35),104)
            for i in range(4):q=(t*.6+i/4)%1;heart(c,620+i*110,1250-q*450,.32*min(1,(1-q)*3,q*6+.01),RED,8)
        label(c,'1. LLAMA HOY',540,240,pop(u,.05),118,GRN if w else INK,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('F9A03F'),hx('FFE3B0'));cloud(c,180,640,.6,WHITE,8);cloud(c,930,900,.6,WHITE,8);floor(c,hx('B8651E'));B=2.35;y=800+22*sin(t*3)
        g=ease(t,1.6,.7);fer(c,235,G,t,1.05,L=(-90,-50),R=(130+100*g,-200-140*g),bR=30,eyes='angry' if t>1.5 else 'open',mouth='line' if t<1.5 else 'smile',look=(.7,-.7));hx_,hy_=235+1.05*(130+100*g),G-157-1.05*(200+140*g);line(c,[(hx_,hy_),(hx_+90,hy_-100)],12);el(c,hx_-4,hy_+4,20,None,RED,7)
        if t<B:
            curve(c,(740,y+230),(700,y+380),(770,y+520),7);el(c,740,y,265,240,hx('F47CB0'),14);poly(c,[(715,y+262),(765,y+262),(740,y+230)],hx('F47CB0'),9);el(c,640,y-120,40,24,(1,1,1,.6),0);text(c,'A VER SI',740,y-45,100,WHITE,9);text(c,'quedamos...',740,y+55,74,WHITE,8)
        else:
            v=t-B;[line(c,[(740+(110+v*900)*cos(i*pi/6),y+(110+v*900)*sin(i*pi/6)),(740+(220+v*1100)*cos(i*pi/6),y+(220+v*1100)*sin(i*pi/6))],22,hx('F47CB0')) for i in range(12)];text(c,'¡PUM!',740,y,190,WHITE,14)
    else:
        u=t-s[1];bg(c,hx('1FA8A0'),hx('BFF3E6'));rays(c,540,900,WHITE,t,al=.2);k=pop(u,.05,.3)
        with at(c,540,930,k,-.05+.015*sin(t*4)):
            rr(c,-420,-290,840,580,30,CREAM,15)
            for e in(-1,1):el(c,e*420,0,52,None,hx('6CCBC0'),12)
            c.set_dash([22,18]);line(c,[(-340,90),(340,90)],7,GREY);c.set_dash([]);text(c,'MARTES',0,-150,190,RED);text(c,'20:00',0,15,140,INK);text(c,'Paco + Fermín',0,175,92,hx('2B3A67'))
        stamp(c,'VA EN SERIO',620,1290,pop(u,.85),92)
    label(c,'2. CONCRETA',540,270,pop(t,.05),118,GRN,WHITE,-.03)
def s10(c,t,s):
    bg(c,hx('7D8FE8'),hx('D5DCFF'));floor(c,hx('46549E'));m=t>=s[2];d=ease(t,s[2]+.45,.5) if m else 0
    fer(c,240,G,t,1.0,L=(-90,-50),R=(110,-130+10*sin(t*4)) if not m else (190,-190),bR=20,eyes='open',mouth='talk' if (t<s[1]+.5 or (m and t<s[2]+.5)) else 'smile',look=(.8,0))
    pac(c,800,G,t,1.0,L=(-100,-60),R=(95,-60),eyes='half',mouth='wavy' if d>.6 else 'frown',look=(-.5,.4),brow=-18,sweat=d>.5)
    if t>=s[1]:
        with at(c,800+30*d,925+340*d,pop(t,s[1]-.1,.3),.9*d):line(c,[(0,90),(0,330)],22);line(c,[(0,90),(0,330)],10,hx('C9935A'));el(c,0,0,165,None,YEL,13);[(c.new_path(),c.arc(e*58,-22,30,pi*1.05,pi*1.95),fs(c,None,12)) for e in(-1,1)];c.new_path();c.arc(0,20,80,0,pi);c.close_path();fs(c,WHITE,11)
        if d<.5:pac(c,800,G,t,1.0,legs='none',L=(-100,-60),R=(20,-20),eyes='half') if 0 else el(c,800,1230,27,None,LP['skin'],9)
    if not m:
        bubble(c,300,560,470,150,(-50,150),'¿Cómo estás?',pop(t,.35),78)
        if t>=s[1]:bubble(c,800,510,420,140,(10,140),'¡Todo bien!',pop(t,s[1]+.6),78,YEL)
    else:
        bubble(c,290,560,500,150,(-50,150),'¿Y de verdad?',pop(t,s[2]+.05),78);bubble(c,800,600,440,150,(0,130),'Mal, la verdad',pop(t,s[2]+.95),66,hx('BDE4FF'))
    label(c,'3. PREGUNTA 2 VECES',540,250,pop(t,.05),92,GRN,WHITE,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('F2B84B'),hx('FFE9B5'));dots(c,hx('F5C564'));rr(c,190,560,700,800,24,WHITE,14);rr(c,190,560,700,150,24,RED,14);text(c,'CADA MES',540,637,100,WHITE)
        for i in range(5):
            for j in range(4):rr(c,235+i*124,750+j*145,108,126,12,hx('EDEFF5'),6)
        rr(c,235+2*124,750+145,108,126,12,YEL,8);q=ease(t,.45,.18);x=540-3;y=lerp(400,920,q);text(c,'PACO',537,985,40,INK);el(c,x+30,y-60,46,None,RED,10);line(c,[(x+14,y-22),(x,y+14)],12) 
    else:
        u=t-s[1];bg(c,hx('26305F'),hx('6875B5'));el(c,880,500,80,None,hx('FFF1B8'));[spark(c,(i*271)%1080,400+(i*173)%450,8+(i%3)*4,WHITE,0) for i in range(12)];floor(c,hx('3D4467'))
        x=lerp(120,400,cl(u/1.7));w=u<1.7;fer(c,x,G,t,1.0,legs='walk' if w else 'stand',L=(-100,-60),R=(125,-60),eyes='open' if w else 'wide',mouth='smile' if w else 'o',look=(.8,.1))
        with at(c,x+125,G-205,1,.1*sin(t*7)):c.new_path();c.move_to(-20,0);c.curve_to(-140,60,-120,220,0,220);c.curve_to(120,220,140,60,20,0);c.close_path();fs(c,hx('2F3340'),11);poly(c,[(-34,-26),(34,-26),(14,8),(-14,8)],hx('2F3340'),9)
        k=pop(u,1.75,.3)
        if k>0:
            with at(c,820,1130-150*k,1):
                for e in(-1,1):el(c,e*80,-110,40,None,hx('8A93A5'),10);el(c,e*80,-110,18,None,INK,0)
                el(c,0,0,140,125,hx('A9B2C4'),12);[el(c,e*56,-14,50,42,hx('3A3F4F'),0) for e in(-1,1)];[(el(c,e*50,-14,22,26,WHITE,6),el(c,e*50-8,-12,9,None,INK,0)) for e in(-1,1)];el(c,0,38,22,16,INK,0);c.new_path();c.arc(0,52,30,.15*pi,.85*pi);fs(c,None,9)
        rr(c,680,1090,280,300,24,hx('3DA06A'),13);rr(c,655,1060,330,56,18,hx('4DBB7E'),12);[line(c,[(750+i*70,1150),(750+i*70,1340)],10,hx('2C7A50')) for i in range(3)]
        if k<=0:rr(c,770,1035,100,34,12,hx('4DBB7E'),9)
        bubble(c,790,640,440,160,(20,120),'¿Y a Paco?',pop(u,2.05),92)
    label(c,'4. DÉJALO FIJO',540,270,pop(t,.05),112,GRN,WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('FFC928'),hx('FFF0B8'));rays(c,540,850,WHITE,t,al=.4);floor(c,hx('C98A2B'));fer(c,540,G,t,1.25,L=(-100,-50),R=(90,-225),bR=60,eyes='open',mouth='smile',look=(.5,-.3));mobile(c,540+1.25*97,G-1.25*400,-.15,1.25);label(c,'TUUU... TUUU...',540,330,pop(t,.05),112,INK,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('E8413C'),hx('FF9E7A'));rays(c,540,850,hx('FFD9A0'),t,16,.8,.35);floor(c,hx('8E1F2A'));j=8*sin(t*45);h=60*abs(sin(u*9))*max(0,1-u*.8);shadow(c,540,G,200)
        pac(c,540+j,G-h,t,1.2,L=(-200,-330),R=(95,-225),bR=60,bL=-30,eyes='wide',mouth='o' if u<1.2 else 'talk',shirt=hx('8FB8F0'),pants=hx('8FB8F0'),sweat=True)
        for i in range(2):el(c,540+j,G-h-265+i*62,9,None,WHITE,5)
        mobile(c,540+j+1.2*97,G-h-1.2*400,-.15,1.2);bubble(c,540,400,860,210,(60,190),'¿QUÉ HA PASADO?',pop(u,1.1),118)
    else:
        u=t-s[2];bg(c,hx('3FB8C9'));poly(c,[(620,-20),(1100,-20),(1100,1940),(460,1940)],hx('F58AB0'),16);fer(c,270,G,t,1.0,L=(-90,-50),R=(90,-225),bR=60,eyes='happy',mouth='talk');mobile(c,270+97,G-400,-.15);pac(c,810,G,t,1.0,flip=-1,L=(-90,-50),R=(90,-225),bR=60,eyes='open',mouth='smile',brow=-14,look=(.5,0),shirt=hx('8FB8F0'),pants=hx('8FB8F0'));mobile(c,810-97,G-400,.15)
        if u>1.1:q=((u-1.1)*.8)%1;el(c,866,935+q*110,13,19,hx('6EC8F5'),6)
        bubble(c,330,330,540,190,(-60,390),'Nada, hombre',pop(u,.05),84);bubble(c,570,560,740,170,(-260,220),'Solo quería oírte',pop(u,.85),84,YEL)
def table(c,t,n):
    rr(c,300,1120,480,46,14,hx('8A4B2A'));rr(c,515,1160,50,240,10,hx('8A4B2A'));rr(c,430,1380,220,30,12,hx('6B3820'))
    for i in range(n):
        x=370+(i%3)*150;y=1085-(i//3)*58;rr(c,x-42,y-22,84,56,16,[WHITE,YEL,hx('BDF4FF')][i%3],8);c.new_path();c.arc(x+44,y+4,16,-pi/2,pi/2);fs(c,None,8)
def s13(c,t,s):
    m=t>=s[1];bg(c,hx('F0803C') if not m else hx('3B2A5C'),hx('FFD9A0') if not m else hx('8A5E9C'));floor(c,hx('8E4A24') if not m else hx('2A1C44'))
    for x in(200,880):line(c,[(x,130),(x,430)],9);poly(c,[(x-90,520),(x+90,520),(x+40,420),(x-40,420)],TEAL,11);el(c,x,535,34,18,hx('FFF3B0'),7)
    if not m:clock(c,540,560,130,t*4*pi/6*1.2,t*4*pi*2.4)
    for f,x,e in((fer,215,1),(pac,865,-1)):
        rr(c,x-e*130-24,960,48,430,14,hx('6B3820'));rr(c,x-120,1215,240,46,14,hx('6B3820'))
        a=(int(t/1.1)%2==0)==(e>0);f(c,x,1385,t,1.0,flip=e,legs='sit',L=(-50,-70),R=(140,-190+30*sin(t*9)) if a else (110,-110),bR=30,eyes='open' if a else 'happy',mouth='talk' if a else 'grin',look=(.8,0),hr=0 if a else -.08+.04*sin(t*14))
    table(c,t,min(9,1+int(t*3.2)))
    if m:
        u=t-s[1];x=540+110*sin(u*1.7);guy(c,x,1470,t,.8,L=(60,-170),R=(120,-110),bL=50,bR=20,shirt=WHITE,pants=INK,tie=True,style='curly',hair=INK,skin=hx('D99A6C'),eyes='half',mouth='line',look=(-.3,-.5))
        q=.25*sin(t*8);
        with at(c,x+75,1270,1,q-.25):line(c,[(0,-120),(0,150)],22);line(c,[(0,-120),(0,150)],10,hx('C9935A'));poly(c,[(-28,140),(28,140),(62,225),(-62,225)],YEL,10)
        label(c,'CERRADO HACE RATO',540,270,pop(u,.3),92,RED,WHITE,-.03)
    else:label(c,'4 HORAS',540,270,pop(t,.9),130,GRN,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('5563A8'),hx('B9C2F0'));dots(c,hx('6572B4'));polaroid(c,540,920,1.2,-.03,t if t<2 else 2)
        P=[(330,720,-.15),(720,1130,.1),(560,860,.05),(350,1080,.12),(760,760,-.08),(540,640,.03),(560,1230,-.06)]
        for i,(x,y,r) in enumerate(P):
            k=ease(t,1.55+i*.42,.18)
            if t>1.55+i*.42:
                with at(c,x,y,1.6-.6*k,r):rr(c,-165,-120,330,240,6,[YEL,hx('9AF0C0'),hx('FFB3CF')][i%3],9);text(c,'ya te',0,-35,72,INK);text(c,'llamaré',0,40,72,INK)
        label(c,'EN UN DÍA' if t<2 else 'EN MUCHOS "YA TE LLAMARÉ"',540,260,pop(t,.7),112 if t<2 else 72,INK if t<2 else RED,WHITE,-.03)
        if .95<t<2:line(c,[(300,280),(300+480*ease(t,1.0,.25),245)],20,RED)
    else:
        u=t-s[1];bg(c,hx('E8487E'),hx('FFC98F'));rays(c,540,950,WHITE,t,16,.3,.22);j=10*sin(t*50) if (u%1)<.6 else 0
        with at(c,540+j,1010,1.25*pop(u,.02),j*.004):
            c.new_path();c.move_to(-230,210);c.curve_to(-240,60,-130,-60,-90,-80);c.line_to(90,-80);c.curve_to(130,-60,240,60,230,210);c.close_path();fs(c,TEAL,14)
            el(c,0,70,105,None,WHITE,11);[el(c,72*cos(i*pi/5-pi/2),70+72*sin(i*pi/5-pi/2),15,None,INK,0) for i in range(10)];heart(c,0,70,.22,RED,7)
            c.save();c.translate(0,-30*abs(sin(t*25)) if (u%1)<.6 else 0);curve(c,(-190,-100),(0,-200),(190,-100),74,TEAL,12);[rr(c,e*195-60,-130,120,90,30,TEAL,12) for e in(-1,1)];c.restore()
        for e in(-1,1):
            for i in range(3):
                if (u%1)<.6:c.new_path();c.arc(540+e*230,760,90+i*50,*((-.45*pi,.05*pi) if e>0 else (.95*pi,1.45*pi)));fs(c,None,14,WHITE)
        label(c,'¿Y TÚ?',540,310,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04);label(c,'¿A QUIÉN LLAMAS HOY?',540,1420,pop(u,.7),84,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
