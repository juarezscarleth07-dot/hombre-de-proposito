from kit import *
from esc import floor,G,city
KEY=set('sí tú tomás no claro auxilio perrito caballo nombre miedo descanso familia planes gratis frases aviso impulso puedo enferma límite molestar adapta mundo ocho dueño tiempo'.split())
SH=hx('F2663B');PUR=hx('6C4AB6')
def tom(c,x,y,t,k=1,**h):
    h={**dict(shirt=SH,tie=False,skin=hx('E0A071'),hair=hx('241A2B'),style='flat',glasses=True),**h};guy(c,x,y,t,k,**h)
def s1(c,t,s):
    m=t>=s[1];bg(c,hx('F25C7A') if m else hx('7BC950'),hx('B8305A') if m else hx('D3F0A0'));rays(c,540,900,WHITE,t,al=.14);floor(c,hx('8C1F47') if m else hx('4E9A35'))
    title(c,'EL PRECIO DE','DECIR SÍ A TODO');shadow(c,540,G,210)
    if not m:
        n=int(t/.4)
        tom(c,540,G,t,1.1,L=(-165,-240+30*sin(t*14)),R=(165,-240-30*sin(t*14)),bL=-50,bR=50,eyes='wide',mouth='grin',hr=.08*sin(t*14))
        for i,(x,y,q) in enumerate(((190,640,'¿Me ayudas?'),(890,640,'¿Me prestas?'),(180,1010,'¿Me cubres?'))):
            bubble(c,x+(20 if i!=1 else -20),y,330,130,(90 if x<540 else -90,105),q,pop(t,.1+i*.3,.25),52)
            label(c,'¡SÍ!',x+(120 if x<540 else -120),y+150,pop(t,.35+i*.3,.2),64,GRN,WHITE,.1)
    else:
        u=t-s[1];tom(c,340,G,t,1.1,L=(-150,-60),R=(150,-60),eyes='wide',mouth='o',look=(.9,0),sweat=True)
        k=ease(u,0,.4);x=lerp(1500,800,k)
        limb(c,(x+500,1160),(x+20,1130),20,60,INK);el(c,x+20,1130,44,None,WHITE)
        el(c,x,1080,220,34,hx('D5DAE3'));receipt(c,x-165,570,330,500,[('Sí...','$'),('Claro','$$'),('Obvio','$$$')],38,'CUENTA',('Paga:','TÚ'))
        label(c,'¡TÚ PAGAS!',365,545,pop(t,s[2]),110,RED,WHITE,-.05)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('2B2350'),hx('4A3A8A'));poly(c,[(440,0),(640,0),(900,G+20),(180,G+20)],(1,1,.8,.25),0);floor(c,hx('1D1838'));el(c,540,G+10,360,60,(1,1,.8,.35),0)
        tom(c,540,G,t,1.2,L=(-130,-60),R=(165,-300+30*sin(t*12)),bR=50,eyes='open',mouth='smile');label(c,'TOMÁS',540,330,pop(t,.35),150,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('36B5C9'),hx('A5E6E8'));dots(c,hx('55C5D3'))
        p=(u*3)%1<.4;rr(c,110,560,860,640,60,hx('39415A'),14)
        rr(c,170,640+(30 if p else 0),350,440,40,hx('2B8A4C'));rr(c,170,620+(30 if p else 0),350,400,40,GRN);text(c,'SÍ',345,820+(30 if p else 0),190)
        rr(c,560,640,350,440,40,hx('7A3030'));rr(c,560,620,350,400,40,hx('A86060'));text(c,'NO',735,820,190,hx('D9B5B5'))
        for i in range(9):a=i*pi/8+pi/2;line(c,[(910,620),(910+430*cos(a),620+430*sin(a))],5,WHITE) if cos(a)<=0.01 and sin(a)>=-.01 else None
        for r in(110,200,290,370):c.new_path();c.arc(910,620,r,pi/2,pi);fs(c,None,5,WHITE)
        q=640+90*sin(u*3);line(c,[(690,300),(690,q-20)],4,WHITE);el(c,690,q,34,30,INK);[el(c,690+e*12,q-4,7,None,WHITE,0) for e in(-1,1)]
        limb(c,(345,1500),(345,900+(30 if p else -50)),0,80,SH);el(c,345,900+(30 if p else -50),58,None,hx('E0A071'))
        label(c,'SIN ESTRENAR',735,1260,pop(u,.4),70,INK,WHITE,.05)
    else:
        u=t-s[2];bl=u>1.35;bg(c,hx('E8413C') if bl else hx('FFC928'),hx('8E1F3A') if bl else hx('FFE79A'));rays(c,540,950,WHITE,t,18,.4,.16)
        j=8*sin(t*50) if bl else 0
        head(c,540+j,1010,t,'wide','grin',(0,0),2.35,.03*sin(t*6),skin=hx('E0A071'),hair=hx('241A2B'),style='flat',glasses=True,sweat=True)
        bubble(c,300,500,430,180,(120,190),'¡Claro!',pop(u,.25),120)
        if bl:
            with at(c,700,270,pop(u,1.35)*(1+.06*sin(t*30)),.06):poly(c,[((250 if i%2 else 330)*cos(i*pi/10),(120 if i%2 else 175)*sin(i*pi/10)) for i in range(20)],WHITE);text(c,'¡AUXILIO!',0,0,96,RED)
def horse(c,x,y,k,t):
    B=hx('A5673F')
    with at(c,x,y,k):
        for i,lx in enumerate((-150,-95,95,150)):limb(c,(lx,-190),(lx+14*sin(t*8+i*2),-20),0,42,B);rr(c,lx-30+14*sin(t*8+i*2),-34,60,40,12,INK,0)
        curve(c,(-215,-300),(-330,-250),(-290+20*sin(t*6),-90),50,hx('3A2320'));el(c,0,-270,235,125,B)
        poly(c,[(110,-350),(190,-620),(320,-560),(225,-230)],B)
        c.new_path();c.move_to(110,-370);c.curve_to(90,-540,140,-660,220,-690);c.line_to(215,-560);c.close_path();fs(c,hx('3A2320'))
        with at(c,255,-600,1,.35):
            poly(c,[(-60,-70),(-45,-140),(-15,-75)],B);rr(c,-80,-80,290,140,66,B);rr(c,110,-66,120,132,60,hx('D9A47E'));el(c,190,-20,9,None,INK,0)
            el(c,5,-30,28,None,WHITE,8);el(c,12,-28,11,None,INK,0);c.new_path();c.arc(150,10,34,.1*pi,.8*pi);fs(c,None,8)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('8ED1F0'),hx('E3F6FD'));cloud(c,200,500,.8,WHITE,8);floor(c,hx('7C8494'),1290);w=t*9
        label(c,'LUNES',540,240,pop(t,.1),120,RED,WHITE,-.04)
        x=470+30*t
        tom(c,x,G,t,1.0,legs='walk',spd=10,L=(-150,-420),R=(150,-420),bL=-20,bR=20,eyes='closed',mouth='wavy',sweat=True)
        with at(c,x,745+8*abs(sin(w)),1,.05*sin(w)):
            rr(c,-300,-190,600,130,40,hx('8C6BD1'));rr(c,-330,-110,120,150,40,hx('7A5BD0'));rr(c,210,-110,120,150,40,hx('7A5BD0'));rr(c,-220,-70,440,90,20,hx('A58BE0'))
            rr(c,-190,-330,200,140,10,hx('C9935A'));line(c,[(-90,-330),(-90,-190)],8);line(c,[(130,-190),(130,-300)],16);poly(c,[(70,-300),(190,-300),(160,-390),(100,-390)],YEL);rr(c,-160,-420,130,90,10,hx('E0B07A'))
    else:
        u=t-s[1];r=ease(t,s[2]+.75,.35);bg(c,hx('9EE0A8'),hx('E2F8D8'));el(c,900,420,90,None,YEL)
        for x in range(0,1200,120):poly(c,[(x-30,1250),(x-30,1080),(x+5,1040),(x+40,1080),(x+40,1250)],WHITE,8)
        floor(c,hx('5DB36A'),1240);label(c,'MARTES',540,240,pop(u,.05),120,ORG,WHITE,.03)
        tx=lerp(420,215,r);tom(c,tx,G,t,.9,L=(-130,-60),R=(150,-160),eyes='open' if r<.1 else 'wide',mouth='smile' if r<.1 else 'o',look=(.9,-.1-.5*r))
        hxx=lerp(1700,700,r);ex=lerp(1150,hxx+150,r);curve(c,(tx+135,G-280),((tx+ex)/2,G-120),(ex,lerp(G-120,G-430,r)),14,RED,5)
        if r<.5:bubble(c,650,800,560,140,(-160,130),'¿Y el perrito?',pop(u,.8),72)
        if r>0:horse(c,hxx,G+20,1.0,t);label(c,'"PERRITO"',700,560,pop(t,s[2]+1.15),96,WHITE,INK,-.05)
def s4(c,t,s):
    bg(c,hx('F7B267'),hx('F4845F'));dots(c,hx('F9C080'),10);floor(c,hx('A34A3A'),1480)
    with at(c,540,840,1,.012*sin(t*3)):
        rr(c,-480,-470,960,980,30,hx('6B3FA0'),14);rr(c,-450,-440,445,920,14,CREAM);rr(c,5,-440,445,920,14,CREAM)
        for i in range(7):rr(c,-24,-390+i*130,48,24,12,GREY,7)
        N=[('LUN','Mudanza'),('MAR','"Perrito"'),('MIÉ','Jefe'),('JUE','Primo'),('VIE','Vecina'),('SÁB','Suegra'),('DOM','Todos')];C_=[RED,ORG,TEAL,PUR,GRN,hx('E86AA0'),hx('4DA6E0')]
        for i,(d,n) in enumerate(N):
            x,y=(-228,-340+i*225) if i<4 else (228,-340+(i-4)*225);k=pop(t,.15+i*.15,.25)
            if k>0:
                with at(c,x,y,k,.03*(-1)**i):rr(c,-195,-85,390,170,16,C_[i]);text(c,d,0,-38,50,WHITE);text(c,n,0,32,74,WHITE,maxw=340)
        k=pop(t,s[1]);
        if k>0:
            with at(c,228,335,k):rr(c,-195,-85,390,170,16,WHITE,8);text(c,'Tomás: —',0,0,74,GREY)
    if t>s[1]:
        u=t-s[1];x=540+260*sin(u*3.2);y=820+230*cos(u*2.3)
        line(c,[(x+110,y+110),(x+230,y+240)],64);line(c,[(x+110,y+110),(x+230,y+240)],42,hx('7A4E31'));el(c,x,y,150,None,(.8,.95,1,.35),18)
        stamp(c,'NO APARECE',540,300,pop(u,1.35),104,-.06)
def ghost(c,x,y,k,t,q,col):
    if k<=0:return
    with at(c,x,y+14*sin(t*4+x),k):
        c.new_path();c.move_to(-170,190);c.line_to(-170,-40);c.curve_to(-170,-260,170,-260,170,-40);c.line_to(170,190)
        for i in range(4):c.curve_to(150-i*85,130,110-i*85,130,85-i*85,190)
        c.close_path();fs(c,col)
        for e in(-1,1):poly(c,[(e*100,-110),(e*25,-70),(e*40,-30),(e*95,-45)],WHITE,7);el(c,e*60,-60,11,None,INK,0)
        poly(c,[(-80,5),(-50,30),(-20,8),(10,32),(40,8),(80,5),(50,55),(-50,55)],INK,0);text(c,q,0,105,56,WHITE,7,maxw=310)
def s5(c,t,s):
    bg(c,hx('17152E'),hx('38306B'));k=1+.25*ease(t,s[1],1.5);el(c,540,1150,430*k,300*k,(1,.95,.7,.13),0);floor(c,hx('100E22'))
    for i,(x,y,q,a,col) in enumerate(((235,690,'CAER MAL',s[1]+.45,hx('8C5BD6')),(840,660,'DECEPCIONAR',s[1]+1.2,hx('D6457A')),(540,440,'QUE SE ENOJEN',s[1]+1.95,hx('3E8BD6')))):ghost(c,x,y,pop(t,a)*(1.08+.05*sin(t*3+i)),t,q,col)
    tr=5*sin(t*48);shadow(c,540,G+10,150);tom(c,540+tr,G+10,t,.82,L=(-60,-230),R=(60,-230),bL=80,bR=-80,eyes='wide',mouth='wavy',look=(sin(t*4),-.6),sweat=True)
    if t<s[1]:label(c,'¿POR QUÉ?',540,420,pop(t,.1),150,YEL,INK,-.04)
def s6(c,t,s):
    if t<s[2]:
        bg(c,hx('3FA7D6'),hx('B4E3F5'));rays(c,540,800,WHITE,t,al=.15);floor(c,hx('2B6F95'));a=.24*ease(t,s[1]+.2,1.0)+.02*sin(t*4)
        poly(c,[(470,G),(610,G),(560,620),(520,620)],hx('B5713F'));el(c,540,610,40,None,YEL)
        with at(c,540,610,1,-a):rr(c,-400,-20,800,40,20,hx('B5713F'));el(c,0,0,26,None,YEL)
        for e,q,f in((-1,'SÍ a otros',GRN),(1,'NO a ti',RED)):
            x=540+e*370*cos(a);y=610-e*370*sin(a)
            line(c,[(x,y),(x-130,y+240)],7);line(c,[(x,y),(x+130,y+240)],7);c.new_path();c.arc(x,y+240,165,0,pi);c.close_path();fs(c,YEL)
            k=pop(t,s[1]+(.15 if e<0 else 1.2));label(c,q,x,y+195,k,66,f,WHITE,0,24)
        label(c,'MIRA ESTO',540,280,pop(t,.1),130,INK,WHITE,-.03)
        if t>s[1]:head(c,540,1130,t,'half','frown',(0,-.5),.9,skin=hx('E0A071'),hair=hx('241A2B'),style='flat',glasses=True)
    else:
        u=t-s[2];bg(c,hx('F0A6CA'),hx('FBE0EC'));floor(c,hx('B85C8E'),1440)
        for i,(q,a,col) in enumerate((('DESCANSO',.0,hx('5B6ED6')),('FAMILIA',1.25,hx('F2A33B')),('PLANES',2.45,hx('2FAE8F')))):
            y=400+i*360;k=pop(u,a,.3)
            if k<=0:continue
            with at(c,540,y,k):
                rr(c,-460,-155,920,310,40,col);text(c,q,5,0,88,WHITE,8,maxw=365)
                with at(c,-310,0):
                    if i==0:rr(c,-100,-10,200,70,14,WHITE);rr(c,-110,-70,26,140,8,hx('8A4B2A'));el(c,-55,-20,36,22,CREAM);rr(c,-20,-20,120,60,14,RED);text(c,'Zz',50,-75,70,YEL,6)
                    elif i==1:poly(c,[(-95,-10),(0,-105),(95,-10)],RED);rr(c,-75,-15,150,105,6,CREAM);rr(c,-20,25,40,65,4,hx('8A4B2A'),7);[el(c,e*48,25,15,None,YEL,6) for e in(-1,1)]
                    else:poly(c,[(-100,30),(100,-80),(20,85),(-5,20)],WHITE);line(c,[(100,-80),(-5,20)],8)
            stamp(c,'NO',895,y,pop(u,a+.4,.2),110,-.15)
def s7(c,t,s):
    bg(c,hx('5BC0BE'),hx('BDEBE0'));floor(c,hx('2E7F7D'),1420);u=t-s[1]
    rr(c,90,560,900,880,20,hx('E9C893'),14)
    for i in range(7):
        x=60+i*137;c.new_path();c.move_to(x,430);c.line_to(x+137,430);c.line_to(x+137,590);c.arc(x+68,590,68,0,pi);c.close_path();fs(c,RED if i%2 else WHITE)
    rr(c,150,270,780,150,30,INK);text(c,'TIEMPO DE TOMÁS',540,345,88,YEL)
    v=u>1.7;tom(c,540,1290,t,.82,L=(-140,-60),R=(140,-60),eyes='half' if v else 'open',mouth='frown' if v else 'line',look=(0,.6))
    rr(c,130,1110,820,330,20,hx('B5713F'),14)
    n=9-int(cl((u-1.5)/2.6)*9)
    for i in range(9):
        if i<n:clock(c,210+i*82,1080-(i%2)*34,54,t*3+i,t*9+i)
    for i in range(4):
        q=(u*.9+i*.27)
        if u>1.4:
            p=abs(sin(q*pi));x=[60,1020,60,1020][i];xx=lerp(x,540+(i-1.5)*180,p);yy=[900,860,1010,980][i]+100*p;limb(c,(x+(-120 if i%2==0 else 120),yy-60),(xx,yy),0,50,[PUR,GRN,hx('E86AA0'),hx('4DA6E0')][i]);el(c,xx,yy,42,None,[SKIN,hx('A9683F'),hx('F2C6A0'),hx('C98A5B')][i])
    pr=['$100','$50','$10','¡GRATIS!'][min(3,int(cl((u)/2.6)*3.6))] if u>0 else '$100'
    label(c,pr,540,1300,1+.12*max(0,sin(u*7)) if 0<u<2.8 else 1,130,YEL if pr!='¡GRATIS!' else RED,INK if pr!='¡GRATIS!' else WHITE,-.04)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('F2542D'),hx('7A1528'));rays(c,540,950,YEL,t,16,.6,.25);floor(c,hx('4A0E1C'))
        for i in range(9):h=230+90*sin(t*13+i*2);x=100+i*110;poly(c,[(x-80,G),(x-50,G-h*.5),(x,G-h),(x+50,G-h*.5),(x+80,G)],ORG);poly(c,[(x-40,G),(x,G-h*.5),(x+40,G)],YEL,0)
        tom(c,540,G,t,1.15,L=(-190,-330),R=(190,-330),bL=60,bR=-60,eyes='angry',mouth='talk',hr=.06*sin(t*20))
        bubble(c,540,430,640,190,(0,170),'¡¡QUE NOOO!!',pop(t,.15)*(1+.03*sin(t*30)),110);X_(c,540,880,250,pop(t,1.15),84)
    else:
        u=t-s[1];bg(c,hx('4B3FA0'),hx('9A6BE0'));rays(c,540,800,YEL,t,16,.2,.2);floor(c,hx('33296F'));tom(c,540,G,t,.9,L=(-130,-380),R=(130,-380),bL=-30,bR=30,eyes='wide',mouth='grin',look=(0,-1))
        for i in range(3):
            k=pop(u,.15+i*.3);x=230+i*310
            if k>0:
                with at(c,x,570+18*sin(t*4+i),k*1.05,.1*sin(t*3+i)):
                    el(c,0,-90,95,None,YEL,12);el(c,0,-90,58,None,hx('6F55C0'),10);rr(c,-20,0,40,230,8,YEL);rr(c,10,130,66,34,6,YEL);rr(c,10,185,56,34,6,YEL);text(c,str(i+1),0,-90,90,WHITE)
        label(c,'3 FRASES',540,280,pop(u,.1),140,WHITE,INK,-.03)
def s9(c,t,s):
    bg(c,hx('2FB87C'),hx('A8ECC6'));dots(c,hx('48C68F'));floor(c,hx('1E7A52'),1450)
    def f():
        rr(c,-330,-560,660,150,0,TEAL,8);text(c,'Vecino',-185,-475,66,al=0);el(c,-250,-475,44,None,hx('F2C6A0'),7)
        k=pop(t,.15)
        if k>0:
            with at(c,-60,-270,k):rr(c,-215,-85,430,170,40,hx('E4E8EF'),8);text(c,'¿Me ayudas',0,-35,60,INK);text(c,'HOY?',0,32,68,RED)
        q='Déjame revisarlo|y te aviso.';n=int(cl((t-1.0)/1.4)*len(q));L=q[:n].split('|')
        if t>.95:
            rr(c,-235,-80,530,220,40,hx('BDF0B5'),8);[text(c,l,-205,-10+i*78,62,INK,al=0) for i,l in enumerate(L)]
        if t>s[1]:
            u=t-s[1];k=pop(u,.1)
            if k>0:
                with at(c,0,340,k):el(c,0,0,130,None,YEL,12);[rr(c,e*42-20,-60,40,120,10,INK,0) for e in(-1,1)]
    phone(c,540,850,700,1200,1,.015*sin(t*3),CREAM,f)
    label(c,'FRASE 1',300,235,pop(t,.05),110,RED,WHITE,-.05)
    if t>s[1]:label(c,'PAUSA',540,1395,pop(t,s[1]+.35),100,INK,YEL,.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('3D5A98'),hx('8FB1E8'));rays(c,540,850,WHITE,t,al=.12);floor(c,hx('26396A'));shadow(c,460,G,200)
        for i in range(5):
            q=(t*1.1+i*.2)%1;x=1150-q*520;y=700+(i%3)*190
            if q<.75:bubble(c,x+60,y,240,100,(-60,80),'¿Porfa?',1,48)
            else:spark(c,x+30,y,60*(1-q)*4,YEL)
        tom(c,360,G,t,1.1,L=(-130,-60),R=(150,-190),bR=30,eyes='open',mouth='smile',look=(.8,0))
        with at(c,620,980,pop(t,.7),.04*sin(t*5)):
            c.new_path();c.move_to(-190,-230);c.curve_to(-90,-190,90,-190,190,-230);c.curve_to(210,60,120,220,0,290);c.curve_to(-120,220,-210,60,-190,-230);c.close_path();fs(c,RED,14);text(c,'ESTA VEZ',0,-100,72);text(c,'NO',0,0,130,YEL);text(c,'PUEDO',0,105,80)
        label(c,'FRASE 2',540,260,pop(t,.05),120,RED,WHITE,-.05)
    else:
        u=t-s[1];bg(c,hx('F9C74F'),hx('F9E7A8'));g=u>1.6
        if not g:
            floor(c,hx('C78B1E'));rr(c,400,1050,280,340,20,GREY,12);[line(c,[(450+i*60,1100),(455+i*56,1350)],10) for i in range(4)];rr(c,370,1010,340,60,16,GREY)
            q=ease(u,.7,.5);c.save();c.new_path();c.rectangle(0,0,W,1012);c.clip()
            with at(c,540,560+520*q,1-.4*q,.03*sin(t*4)):receipt(c,-330,-330,660,700,[('El carro no arranca',''),('El perro se comió...',''),('Me duele la uña',''),('Hay eclipse','')],60,'EXCUSAS')
            c.restore()
        else:
            floor(c,hx('C78B1E'));v=u-1.6;lift=abs(sin(v*5));shadow(c,540,G,230)
            guy(c,540,G,t,1.15,L=(-190,-250-150*lift),R=(190,-250-150*lift),bL=60*(1-lift),bR=-60*(1-lift),shirt=hx('E86AA0'),tie=False,skin=hx('F2C6A0'),hair=hx('D8D8E0'),style='long',eyes='angry',mouth='grin',glasses=True)
            y=G-1.15*(150+250+150*lift);line(c,[(150,y),(930,y)],34);line(c,[(150,y),(930,y)],16,GREY)
            for x in(150,930):rr(c,x-45,y-130,90,260,20,hx('343A4C'));text(c,'50',x,y,60)
            bubble(c,540,440,740,190,(0,160),'¿Enferma YO?',pop(v,.25),110)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('8E6BD8'),hx('D9C8F7'));rays(c,540,850,WHITE,t,al=.12);floor(c,hx('5A3FA0'));tom(c,540,G,t,.95,L=(-200,-230),R=(200,-230),bL=-40,bR=40,eyes='open',mouth='smile',look=(-.9,0) if t<2.1 else(.9,0))
        for x,q1,q2,a,ok in((245,'Mudanza','ENTERA',.75,0),(835,'Prestar','MIS CAJAS',2.1,1)):
            k=pop(t,a)
            if k>0:
                with at(c,x,740,k,-.04 if x<540 else .04):rr(c,-205,-190,410,380,30,WHITE,12);text(c,q1,0,-105,74,INK);text(c,q2,0,-20,78,GRN if ok else RED,maxw=370)
                (tick if ok else X_)(c,x,850,55,pop(t,a+.45),46)
        label(c,'FRASE 3',540,300,pop(t,.05),120,RED,WHITE,-.05)
    else:
        u=t-s[1];bg(c,hx('FFB4A2'),hx('FFE5D9'));floor(c,hx('E5989B'),1150);k=ease(u,.5,.9);x1=lerp(60,1040,k)
        guy(c,860,1190,t,.8,flip=-1,L=(-120,-60),R=(120,-200),bR=40,shirt=hx('4DA6E0'),tie=False,style='cap',skin=hx('A9683F'),hair=INK,eyes='open',mouth='smile',look=(.6,0))
        line(c,[(40,1300),(x1,1300)],50);line(c,[(40,1300),(x1,1300)],28,YEL)
        tom(c,min(x1,360) if k<.35 else 360,1480,t,1.05,L=(-130,-60),R=(150,-130),legs='walk' if u<.9 else 'stand',eyes='open',mouth='grin',look=(.5,-.4))
        label(c,'TU LÍMITE',540,330,pop(u,.95),150,YEL,INK,-.03)
def s12(c,t,s):
    m=t>=s[1];bg(c,hx('5CC9A7') if m else hx('E76F51'),hx('CFF5E4') if m else hx('F4A261'));rays(c,540,850,WHITE,t,al=.15);floor(c,hx('2C8C70') if m else hx('9C3A24'));u=t-s[1]
    fr=dict(shirt=hx('4DA6E0'),tie=False,style='cap',hair=INK)
    if not m:
        a=cl((t-.6)/1.3);sk=tuple(lerp(p,q,a) for p,q in zip(hx('C98A5B'),hx('E8413C')))
        guy(c,700+5*a*sin(t*45),G,t,1.15,flip=-1,L=(-140,-60),R=(140,-60),skin=sk,eyes='angry' if a>.2 else 'open',mouth='talk',look=(.7,0),bL=60,bR=-60,**fr)
        for e in(-1,1):
            for i in range(4):
                q=(t*1.8+i/4)%1
                if a>.4:cloud(c,700+e*(160+q*160),860-q*90,.22*(1+q),WHITE,8)
        tom(c,230,G,t,.85,L=(-60,-200),R=(60,-200),bL=60,bR=-60,eyes='wide',mouth='wavy',look=(.9,-.3));label(c,'¡¿CÓMO QUE NO?!',540,330,pop(t,.7)*(1+.03*sin(t*30)),104,INK,WHITE,-.04)
    else:
        guy(c,740,G,t,1.05,flip=-1,L=(-130,-60),R=(165,-330),bR=30,skin=hx('C98A5B'),eyes='happy',mouth='grin',**fr);tom(c,340,G,t,1.05,L=(-130,-60),R=(165,-330),bR=30,eyes='happy',mouth='grin')
        p=pop(u,1.7);spark(c,540,880,110*p,YEL,10)
        bubble(c,700,480,600,160,(40,170),'Tranqui, otro día',pop(u,.35),72)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('F9A826'),hx('FFE0A0'));rays(c,480,900,WHITE,t,20,.5,.3);floor(c,hx('B86B0C'));tom(c,350,G,t,1.15,L=(-130,-60),R=(120,-230),bR=60,eyes='closed',mouth='talk')
        poly(c,[(470,960),(470,900),(690,800),(690,1060)],RED);k=pop(t,1.25,.3)
        if k>0:
            with at(c,790,560,k*(1+.03*sin(t*40)),-.06):poly(c,[((235 if i%2 else 310)*cos(i*pi/9),(190 if i%2 else 260)*sin(i*pi/9)) for i in range(18)],WHITE,14);text(c,'NO',0,0,230,RED)
    elif t<s[2]:
        bg(c,hx('0E1030'),hx('272A66'))
        for i in range(45):spark(c,(i*271)%1080,(i*389)%1900,7+(i%4)*4,hx('FFF1B8'),0)
        c.save();el(c,540,880,350,None,hx('3FA7E0'),14);c.new_path();c.arc(540,880,344,0,2*pi);c.clip()
        o=(t*130)%900
        for x,y,a,b in((-100,-120,170,110),(160,120,140,170),(480,-150,190,90),(760,90,150,130),(800,-120,170,110)):el(c,540+x-o+200,880+y,a,b,GRN,0)
        c.restore();el(c,540,880,350,None,None,14)
        for e in(-1,1):el(c,540+e*100,820,34,44,WHITE,9);el(c,540+e*100+8,828,14,None,INK,0)
        c.new_path();c.arc(540,900,110,.15*pi,.85*pi);fs(c,None,14);bubble(c,720,400,520,170,(-110,150),'¡Sigo aquí!',pop(t,s[1]+.35),96)
    else:
        u=t-s[2];bg(c,hx('1C2559'),hx('48589F'));el(c,830,430,110,None,hx('FFF1B8'));el(c,790,400,95,None,hx('212B62'),0)
        for i in range(24):spark(c,(i*271)%1080,(i*173)%750,8+(i%3)*4,WHITE,0)
        floor(c,hx('141A40'),1400);rr(c,90,820,60,580,20,hx('8A4B2A'));rr(c,930,1000,60,400,20,hx('8A4B2A'));rr(c,130,1130,820,190,30,WHITE);rr(c,150,1020,300,150,60,CREAM)
        with at(c,310,1010,1,-1.35):head(c,0,0,t,'closed','smile',k=1.0,skin=hx('E0A071'),hair=hx('241A2B'),style='flat')
        b=14*sin(t*3.2);c.new_path();c.move_to(400,1300);c.line_to(400,1080);c.curve_to(560,940-b,820,960-b,950,1120);c.line_to(950,1300);c.close_path();fs(c,PUR)
        for i in range(4):q=(u*.5+i/4)%1;text(c,'Z',430+q*300,900-q*420,60+90*q,WHITE,8)
        label(c,'8 HORAS',400,280,pop(u,.8),130,GRN,WHITE,-.04)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('F25C54'),hx('F7B267'));rays(c,540,800,hx('FFF3B0'),t,20,.2,.35);floor(c,hx('9E2A2B'),1450);clock(c,540,1180,330,t*1.5,t*5,WHITE,YEL)
        tom(c,540,900,t,.92,L=(-150,-160),R=(150,-160),bL=80,bR=-80,eyes='happy',mouth='grin')
        poly(c,[(445,330),(470,250),(505,300),(540,225),(575,300),(610,250),(635,330)],YEL,10)
        label(c,'DUEÑO DE TU TIEMPO',540,1330 if 0 else 1400,pop(t,1.7),84,INK,WHITE,-.02)
    else:
        u=t-s[1];bg(c,hx('2E4A9E'),hx('6C8CF0'));rays(c,540,850,WHITE,t,al=.14);floor(c,hx('1C2E6B'))
        tom(c,540,G+10,t,1.15,L=(-190,-190),R=(190,-190),bL=-30,bR=30,front='',eyes='open',mouth='smile')
        with at(c,540,1130,pop(u,.15),.02*sin(t*4)):
            rr(c,-370,-165,740,330,24,WHITE,14);text(c,'Le debo un NO a:',0,-85,84,INK);line(c,[(-290,85),(290,85)],9)
            if (u*2)%1<.6:line(c,[(-270,5),(-270,68)],11,RED)
        for e in(-1,1):el(c,540+e*365,1130,42,None,hx('E0A071'))
        label(c,'¿Y TÚ?',540,310,pop(u,.05),190,YEL,INK,-.04)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
