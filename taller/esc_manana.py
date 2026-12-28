from kit import *
from esc import floor,G
KEY=set('mañana mentira bruno lunes año trabajar calcetines color cortito noche flojera cerebro enorme corriendo ganas tarde tarea crece persigue truco pequeña risa página zapatos cinco minutos parar teléfono cuarto almohada épica hoy empezar'.split())
SH=hx('4FB64A');HR=hx('B5532A');SK=hx('F4C09A')
def bru(c,x,y,t,k=1,**h):
    h={**dict(shirt=SH,tie=False,skin=SK,hair=HR,beard=True,pants=hx('4A4F6A')),**h};guy(c,x,y,t,k,**h)
def cal(c,x,y,k,a,b,r=0,w=300,sz=150):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-w/2,-w*.52,w,w*1.05,20,WHITE,12);rr(c,-w/2,-w*.52,w,w*.3,20,RED,12);text(c,a,0,-w*.37,w*.2);text(c,b,0,w*.12,sz,INK,maxw=w*.86)
        for e in(-1,1):rr(c,e*w*.28-9,-w*.6,18,w*.14,8,GREY,6)
def monster(c,x,y,k,t,q='TAREA',col=hx('7B4BC2'),face='mad'):
    if k<=0:return
    with at(c,x,y,k*(1+.02*sin(t*6)),0,k*(1-.02*sin(t*6))):
        for e in(-1,1):poly(c,[(e*130,-520),(e*210,-680),(e*230,-470)],YEL);limb(c,(e*250,-280),(e*(350+20*sin(t*7)),-430-30*sin(t*7+e)),40*e,60,col);el(c,e*(350+20*sin(t*7)),-430-30*sin(t*7+e),46,None,col)
        c.new_path();c.move_to(-280,0);c.curve_to(-340,-420,-240,-600,0,-600);c.curve_to(240,-600,340,-420,280,0)
        for i in range(4):c.curve_to(245-i*140,45,175-i*140,45,140-i*140,0)
        c.close_path();fs(c,col,12)
        for i,(a,b,r) in enumerate(((-190,-120,26),(200,-180,20),(170,-70,30),(-215,-260,16))):el(c,a,b,r,None,tuple(v*.8 for v in col),0)
        for e in(-1,1):
            el(c,e*95,-400,62,None,WHITE,10);el(c,e*95+12*sin(t*2),-390,22,None,INK,0)
            if face=='mad':line(c,[(e*30,-450),(e*165,-490)],20)
        if face=='mad':
            c.new_path();c.arc(0,-290,130,.05*pi,.95*pi);c.close_path();fs(c,hx('4A1530'),10)
            for i in range(5):poly(c,[(-105+i*46,-268),(-62+i*46,-268),(-84+i*46,-225)],WHITE,6)
        else:c.new_path();c.arc(0,-330,70,.1*pi,.9*pi);fs(c,None,12)
        text(c,q,0,-75,130,WHITE,10,maxw=430)
def ganas(c,x,y,k,t,run=False):
    with at(c,x,y+(-abs(sin(t*9))*18 if run else 4*sin(t*3)),k):
        for e in(-1,1):limb(c,(e*40,-60),(e*52+(30*sin(t*9*1+e) if run else 0),0),0,26,ORG)
        poly(c,[((175 if i%2 else 130)*cos(i*pi/14),-190+(175 if i%2 else 130)*sin(i*pi/14)) for i in range(28)],YEL,11)
        for e in(-1,1):el(c,e*48,-215,27,32,WHITE,8);el(c,e*48+8,-212,10,None,INK,0)
        c.new_path();c.arc(0,-170,46,0,pi);c.close_path();fs(c,hx('7A1F2B'),8);rr(c,-105,-120,210,62,14,WHITE,8);text(c,'GANAS',0,-89,52,RED)
        limb(c,(-120,-170),(-190,-100),-20,24,YEL);rr(c,-270,-100,130,95,14,hx('8A4B2A'));rr(c,-228,-122,46,24,8,None,8)
def s1(c,t,s):
    m=t>=s[1];bg(c,hx('3E5BD8') if not m else hx('E8413C'),hx('9DB4FF') if not m else hx('F79A5B'));rays(c,540,900,WHITE,t,al=.13);floor(c,hx('27399B') if not m else hx('9E2430'));
    shadow(c,540,G,210)
    if not m:
        for i in range(8):q=(t*.7+i/8)%1;cal(c,540+(620*q+60)*cos(i*.78+3.5),900+(560*q)*sin(i*.78+3.5),.35+.35*q,'MAÑANA','?',q*2,300,190)
        bru(c,540,G,t,1.2,L=(-130,-60),R=(160,-260),bR=50,eyes='happy',mouth='grin');bubble(c,800,620,420,130,(-110,120),'Mañana empiezo',pop(t,.1),56)
    else:
        u=t-s[1];bru(c,300,G,t,1.0,eyes='wide',mouth='wavy',look=(.8,-.4),sweat=True);rr(c,560,1180,400,210,14,hx('8A4B2A'));k=pop(u,.2)
        with at(c,760,1180,k,.02*sin(t*5)):
            for e in(-1,1):curve(c,(e*110,-330),(e*230,-300),(e*90,-190),26,YEL,8)
            c.new_path();c.move_to(-140,-380);c.line_to(140,-380);c.curve_to(130,-180,60,-130,0,-120);c.curve_to(-60,-130,-130,-180,-140,-380);c.close_path();fs(c,YEL,12);rr(c,-24,-125,48,80,6,YEL);rr(c,-90,-50,180,50,10,YEL);text(c,'#1',0,-275,120,INK)
        text(c,'MENTIRA',760,1250,74,YEL);text(c,'DEL MUNDO',760,1325,58,WHITE)
        for i in range(12):a=(u*1.2+i*.11)%1;rr(c,90+i*82,600+a*760,24,24,4,[YEL,TEAL,WHITE][i%3],5)
def s1b(c,t,s):s1(c,t,s);label(c,'¿POR QUÉ LO DEJAS',540,195,1,92,INK,WHITE,-.02);label(c,'PARA MAÑANA?',540,372,1,112,YEL,INK,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('F9A03F'),hx('FFE1A8'));rays(c,540,800,WHITE,t,al=.25);floor(c,hx('B5651D'))
        poly(c,[(470,850),(610,850),(800+30*sin(t*8),G-40),(540,G-90),(280+30*sin(t*8+1),G-40)],RED);bru(c,540,G,t,1.2,L=(-150,-60),R=(150,-60),bL=60,bR=-60,eyes='open',mouth='grin');label(c,'BRUNO',540,330,pop(t,.15),160,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('5AC8B0'),hx('D4F5E9'));dots(c,hx('78D6C1'),12);floor(c,hx('2F8F7A'));cal(c,600,740,pop(u,.02),'LUNES','4',.02*sin(t*4),560,330)
        k=ease(u,.45,.6);c.new_path();c.save();c.translate(600,810);c.scale(1.25,1);c.arc(0,0,190,-2,-2+2*pi*k*1.05);c.restore();fs(c,None,20,RED)
        bru(c,270,G+20,t,.95,L=(-120,-60),R=(150,-330),bR=40,eyes='happy',mouth='grin')
    else:
        u=t-s[2];bg(c,hx('3B2E5A'),hx('7A5FA8'));floor(c,hx('261D3D'));y=2027+int(cl(u/1.3)*12);rr(c,190,330,700,330,40,INK,14);j=12*((u*9)%1) if u<1.3 else 0
        text(c,str(y),540,495+j,270,YEL);label(c,'LUNES DE...',540,280,1,80,RED,WHITE,-.03)
        q=cl(u/1.3);col=tuple(lerp(a,b,q) for a,b in zip(HR,hx('F0F0F4')));bl=200*q
        bru(c,540,G,t,1.0,hair=col,eyes='half',mouth='frown',L=(-120,-40),R=(120,-40));by=G-150-318+60
        c.new_path();c.move_to(440,by);c.curve_to(450,by+150+bl,520,by+160+bl*1.5,540,by+190+bl*1.6);c.curve_to(560,by+160+bl*1.5,630,by+150+bl,640,by);c.curve_to(600,by+55,480,by+55,440,by);c.close_path();fs(c,col);c.new_path();c.arc(540,by+42,30,pi*1.2,pi*1.8);fs(c,None,10)
        if q>.6:
            for r in(60,120,180):c.new_path();c.arc(0,560,r,-pi/2,0);fs(c,None,5,WHITE)
            for i in range(4):a=-pi/2+i*pi/6;line(c,[(0,560),(190*cos(a),560+190*sin(a))],5,WHITE)
def s3(c,t,s):
    bg(c,hx('F7E1B5'),hx('F2B880'));u=t-s[1]
    for i in range(6):c.new_path();c.rectangle(i*200-20,0,100,H);c.set_source_rgba(1,1,1,.18);c.fill()
    floor(c,hx('A86A42'),1330)
    ph=0 if u<0 else 1 if u<2.0 else 2 if u<3.0 else 3
    if ph<=1:
        bru(c,540,1330,t,1.05,L=(-150,-130) if ph==0 else(-170+40*sin(t*9),-110),R=(150,-130) if ph==0 else(170+40*sin(t*9),-110),eyes='open' if ph==0 else 'happy',mouth='line' if ph==0 else 'smile',look=(0,.6))
        rr(c,60,1080,960,60,14,hx('8A4B2A'));rr(c,110,1140,50,330,8,hx('7A3F22'));rr(c,920,1140,50,330,8,hx('7A3F22'))
        if ph==0:rr(c,390,900,300,180,14,hx('4A5060'));el(c,540,990,26,None,WHITE,0);label(c,'POR FIN',540,330,pop(t,.15),140,GRN,WHITE,-.04);[rr(c,x,1040,110,40,6,CREAM,7) for x in(150,800)]
        else:
            for i in range(9):
                k=pop(u,.2+i*.11,.2)
                if k>0:
                    with at(c,150+i*97,1080,1,0,k):rr(c,-16,-170,32,150,4,[RED,ORG,YEL,GRN,TEAL,hx('4DA6E0'),NAVY,hx('8C5BD6'),hx('E86AA0')][i],7);poly(c,[(-16,-170),(0,-215),(16,-170)],CREAM,7);rr(c,-16,-22,32,22,4,hx('F2A0B5'),7)
            label(c,'PERO ANTES...',540,330,pop(u,.05),116,ORG,WHITE,-.03)
    elif ph==2:
        v=u-2.0;rr(c,190,520,700,900,20,hx('B5713F'),14);bn=[('CLIPS',hx('4DA6E0')),('CABLES',hx('F2C230')),('MÁS CABLES',hx('E86AA0'))]
        for i,(q,col) in enumerate(bn):
            o=40*ease(v,.05+i*.15,.25);rr(c,230-o/2,570+i*280+o/2,620+o,240,14,col);rr(c,300,600+i*280+o/2,480,110,12,WHITE,8);text(c,q,540,655+i*280+o/2,78,INK,maxw=440);el(c,540,755+i*280+o/2,20,None,YEL,8)
        label(c,'CAJONES',540,330,pop(v,.05),130,ORG,WHITE,.03)
    else:
        v=u-3.0;curve(c,(-20,600),(540,760),(1100,600),12,INK)
        CO=[RED,ORG,YEL,GRN,hx('4DA6E0'),hx('8C5BD6')]
        for i in range(6):
            k=pop(v,.05+i*.12,.25);x=115+i*170;y=615+62*(1-((x-540)/560)**2)
            if k>0:
                with at(c,x,y,k*1.05,.09*sin(t*4+i)):
                    c.new_path();c.move_to(-38,0);c.line_to(38,0);c.line_to(38,140);c.curve_to(120,150,120,225,50,225);c.line_to(-10,225);c.curve_to(-40,220,-38,180,-38,0);c.close_path();fs(c,CO[i]);rr(c,-42,-8,84,34,8,WHITE,8);rr(c,-10,-38,20,48,6,hx('C9935A'),6)
        bru(c,540,1390,t,.85,L=(-160,-280),R=(160,-280),bL=-30,bR=30,eyes='happy',mouth='grin');label(c,'¡Y CALCETINES!',540,330,pop(v,.05),116,ORG,WHITE,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('FF6B9A'),hx('FFC0D0'));dots(c,hx('FF85AC'))
        def f():
            o=(t*900 if t>.7 else 0)%900
            for i in range(-1,3):
                y=-560+i*900+o-0;rr(c,-330,y,660,880,0,[hx('8C5BD6'),hx('2FAE8F'),hx('F2A33B')][(i+int((t*900)//900))%3],0);head(c,0,y+400,t,'happy','grin',k=1.1,style='cap',hair=INK,seed=i,skin=hx('C98A5B'));text(c,'jajaja',0,y+660,100,WHITE,9)
        phone(c,540,860,640,1130,1,.02*sin(t*3),WHITE,f)
        y=1120-(160*((t*1.0)%1) if t>.7 else 0);limb(c,(930,1560),(800,y),30,80,SH);el(c,800,y,60,None,SK);label(c,'SOLO UNO...',420,250,pop(t,.1),110,INK,WHITE,-.04)
    else:
        u=t-s[1];q=cl((u-.25)/1.3);bg(c,tuple(lerp(a,b,q) for a,b in zip(hx('F2C57C'),hx('1B2148'))),tuple(lerp(a,b,q) for a,b in zip(hx('F9E3B4'),hx('3B4480'))))
        c.save();rr(c,180,290,720,470,20,tuple(lerp(a,b,q) for a,b in zip(hx('7CCBF2'),hx('0E1233'))),0);c.new_path();c.rectangle(180,290,720,470);c.clip()
        a=pi*(.75+q*.9);el(c,540-380*sin(a-pi*.5)*1.0,760+330*cos(a-pi*.5)*-1,70,None,YEL);k=cl((q-.6)/.4)
        if k>0:el(c,700,440,62*k,None,hx('FFF1B8'));[spark(c,230+i*90,340+(i*77)%250,14*k,WHITE,0) for i in range(7)]
        c.restore();rr(c,180,290,720,470,20,None,18,WHITE);line(c,[(540,290),(540,760)],14,WHITE);rr(c,180,290,720,470,20,None,8)
        floor(c,hx('141836') if q>.5 else hx('B57A3E'),1400);rr(c,230,1060,620,330,60,hx('A83B52'));bru(c,540,G+30,t,1.0,legs='sit',L=(-60,-120),R=(60,-120),bL=40,bR=-40,eyes='half' if u<1.7 else 'wide',mouth='line' if u<1.7 else 'o',look=(0,.8) if u<1.7 else(.3,-.8))
        rr(c,492,1040,96,160,16,INK);rr(c,504,1054,72,130,8,hx('BDEBFA'),0)
        if u>1.7:label(c,'¡¿YA ES DE NOCHE?!',540,880-0,0,60);label(c,'¡¿DE NOCHE?!',540,215,pop(u,1.7),120,RED,WHITE,-.03)
def brain(c,x,y,k,t,run=False):
    with at(c,x,y-(abs(sin(t*14))*25 if run else 0),k):
        for e in(-1,1):p=t*14+(0 if e>0 else pi);limb(c,(e*45,-40),(e*45+(80*cos(p) if run else 0),60-(max(0,sin(p))*50 if run else 0)),0,26,hx('E88BA5'));el(c,e*45+(80*cos(p) if run else 0)+10,62-(max(0,sin(p))*50 if run else 0),32,18,INK,0)
        B=[(-100,-110,70),(-50,-175,72),(40,-185,75),(110,-125,70),(80,-60,62),(-70,-55,62),(0,-110,90)]
        for a in B:el(c,*a,None,INK,20)
        for a in B:el(c,*a,None,hx('F7A6BB'),0)
        for p in(((-90,-170),(-60,-130),(-95,-100)),((20,-240),(0,-200),(30,-180)),((110,-160),(80,-140),(115,-105))):c.new_path();c.move_to(*p[0]);c.curve_to(*p[1],*p[1],*p[2]);fs(c,None,9,hx('D9708F'))
        for e in(-1,1):el(c,e*45,-105,34,42,WHITE,8);el(c,e*45+12,-100,11,None,INK,0);limb(c,(e*130,-90),(e*180,-190+30*sin(t*16+e)),0,22,hx('F7A6BB'))
        el(c,0,-38,26,20,hx('7A1F2B'),8)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('45B7A0'),hx('C4F0DE'));rays(c,540,900,WHITE,t,al=.18);floor(c,hx('1F7A68'));rr(c,110,1130,860,260,70,hx('E0643C'));rr(c,80,1020,120,370,50,hx('C94F2A'));rr(c,880,1020,120,370,50,hx('C94F2A'))
        with at(c,310,1110,1,-1.4):head(c,0,0,t,'closed','line',skin=SK,hair=HR,beard=True)
        rr(c,420,1040,430,120,55,SH);rr(c,800,1060,130,90,40,NAVY);label(c,'¿FLOJERA?',540,330,pop(t,.05),160,YEL,INK,-.03);stamp(c,'NO SIEMPRE',560,640,pop(t,.85),124,-.1)
    else:
        u=t-s[1];bg(c,hx('F26B4E'),hx('F9C784'));floor(c,hx('9E3B2B'));k=1.3*ease(u,.1,.9);sh=8*sin(t*40)*(u<1.5);monster(c,690+sh,G,k,t)
        r=max(0,u-1.55);brain(c,220+ -700*r**1.4 if r else 220+4*sin(t*50),G-70,.95,t,r>0)
        if r>0:
            for i in range(4):cloud(c,260-700*r**1.4+i*90,G-30,.2+.05*i,WHITE,8)
            label(c,'¡ADIÓS!',300,520,pop(r,.02),120,WHITE,INK,-.08)
def s6(c,t,s):
    bg(c,hx('90B8E8'),hx('E6F0FB'));cloud(c,250+t*12,330,.9,WHITE,8);floor(c,hx('8D95A8'),1290);m=t>=s[1];u=t-s[1]
    if not m:
        rr(c,120,640,40,760,8,GREY);rr(c,920,640,40,760,8,GREY);rr(c,70,580,940,90,20,hx('2F6FB0'));text(c,'PARADA: LAS GANAS',540,626,80,maxw=880);rr(c,200,1230,680,50,14,hx('B5713F'));clock(c,820,850,90,t*.8,t*8)
        bru(c,430,G+10,t,1.0,legs='sit',L=(-110,-40),R=(48,-228),bR=70,eyes='half',mouth='line',look=(.8,0),beard=True)
        for i in range(3):text(c,'.',620+i*50,980,140,INK) if t>.6+i*.4 else None
    else:
        x=lerp(1350,690,cl(u/3.4));label(c,'2 HORAS TARDE',540,300,pop(u,1.3),110,RED,WHITE,-.03)
        c.new_path();c.rectangle(-20,1370,1200,24);c.set_source_rgba(1,1,1,.35);c.fill()
        with at(c,x,1390,1.2):
            c.new_path();c.move_to(-230,0);c.curve_to(-250,-110,-190,-190,-150,-150);c.curve_to(-130,-60,-60,-50,190+12*sin(t*5),0);c.close_path();fs(c,hx('BFD66B'))
            for e in(0,1):line(c,[(-190+e*40,-140),(-215+e*60,-230+8*sin(t*4+e))],12);el(c,-215+e*60,-235+8*sin(t*4+e),20,None,WHITE,7);el(c,-219+e*60,-235+8*sin(t*4+e),7,None,INK,0)
            c.new_path();c.arc(-190,-85,24,.1*pi,.8*pi);fs(c,None,7);el(c,20,-120,130,None,ORG);c.new_path()
            for i in range(60):a=i*.24;r=105-i*1.75;c.line_to(20+r*cos(a),-120+r*sin(a))
            fs(c,None,9)
        with at(c,x+35,1100,.95,.04*sin(t*4)):ganas(c,0,0,1,t);
        bubble(c,x-110,690,430,130,(70,130),'¡Ya casi llego!',pop(u,.9),58)
def s7(c,t,s):
    bg(c,hx('F2913D'),hx('F9DC9A'));q=ease(t,s[1]-.2,1.3);R=lerp(130,390,q);o=t*700
    for i in range(3):x=(i*560-o*.25)%1680-300;poly(c,[(x-300,1300),(x,800),(x+300,1300)],hx('D9762B'))
    floor(c,hx('8A4B2A'),1300)
    for i in range(7):x=(i*220-o)%1540-200;line(c,[(x,1450),(x+110,1450)],16,hx('B56C42'))
    cx=lerp(230,290,q);cy=1370-R+6*sin(t*20)
    el(c,cx,cy,R,None,hx('7B4BC2'),14)
    for i in range(6):a=t*6+i*1.05;el(c,cx+R*.62*cos(a),cy+R*.62*sin(a),R*.11,None,hx('5E35A0'),0)
    with at(c,cx,cy,R/300,.12*sin(t*9)):
        for e in(-1,1):el(c,e*80,-50,48,None,WHITE,14);el(c,e*80+16,-46,18,None,INK,0);line(c,[(e*25,-100),(e*140,-135)],20)
        text(c,'TAREA',0,110,140,WHITE,12)
    bru(c,820,1390,t,.8,legs='walk',spd=17,lean=.22,L=(-120+60*sin(t*17),-120),R=(120+60*sin(t*17),-150),eyes='wide' if t>1 else 'open',mouth='talk' if t>1 else 'whistle',look=(-.7,0),sweat=True)
    label(c,'SIGUE AHÍ' if t<s[1] else '¡CRECE!',540,300,pop(t,.7) if t<s[1] else pop(t,s[1])*(1+.04*sin(t*20)),110 if t<s[1] else 170,INK if t<s[1] else RED,WHITE,-.03)
def s8(c,t,s):
    bg(c,hx('2A9D8F'),hx('A8E6CF'));rays(c,700,1000,WHITE,t,al=.14);floor(c,hx('1B6B61'));u=t-s[1];q=ease(u,.35,.8) if u>0 else 0
    if t<s[1]:label(c,'EL TRUCO',540,300,pop(t,.05),160,YEL,INK,-.04)
    else:label(c,'HAZLA PEQUEÑA',540,300,pop(u,.05),122,YEL,INK,-.03)
    monster(c,770,G,lerp(1.15,.24,q)+(.03*sin(t*30) if q>.95 else 0),t,face='mad' if q<.5 else 'ok')
    if 0<u<1.25:
        for i in range(5):
            p=(u*3+i/5)%1;x=440+p*330;c.new_path();c.arc(330,1010,x-330,-.32,.32);fs(c,None,16,YEL)
    lg=q>.95;bru(c,250,G,t,1.0,L=(-120,-50) if not lg else(-60,-90),R=(120,-210) if not lg else(170,-120),bL=40,eyes='open' if not lg else 'happy',mouth='line' if not lg else 'talk',look=(.8,0))
    if not lg:rr(c,340,975,130,70,20,RED);el(c,480,1010,30,46,YEL);rr(c,365,1035,34,80,10,hx('343A4C'))
    else:
        for i in range(3):text(c,'JA',400+i*110,820-i*70+10*sin(t*12+i),90,WHITE,9)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('5B7BE0'),hx('BFD0FF'));rays(c,540,850,WHITE,t,al=.16);floor(c,hx('34489E'),1450)
        with at(c,540,900,1,.015*sin(t*3)):
            rr(c,-450,-380,900,760,24,hx('A83B52'),14)
            for e in(-1,1):c.new_path();c.move_to(0,-330);c.curve_to(e*120,-390,e*320,-370,e*420,-330);c.line_to(e*420,330);c.curve_to(e*320,290,e*120,280,0,340);c.close_path();fs(c,CREAM)
            for i in range(8):
                line(c,[(80,-250+i*68),(360-(i%3)*50,-250+i*68)],14,hx('C9B991'))
            k=pop(t,.95)
            if k>0:
                with at(c,-215,0,k):text(c,'1',0,-50,360,RED);text(c,'PÁGINA',0,170,90,INK)
            else:[line(c,[(-370,-250+i*68),(-90-(i%3)*50,-250+i*68)],14,hx('C9B991')) for i in range(8)]
        for e in(-1,1):el(c,540+e*455,1000,56,70,SK)
        label(c,'¿LEER MÁS?',540,300,pop(t,.05),130,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F2C230'),hx('FFEFA8'));rays(c,540,1000,WHITE,t,al=.35);floor(c,hx('C78B1E'),1260)
        for e in(-1,1):
            k=ease(u,1.2 if e<0 else 1.5,.25);x=540+e*220
            limb(c,(x-60,500-0),(x-60,lerp(820,1120,k)),0,120,NAVY);rr(c,x-120,lerp(800,1090,k),120,70,20,WHITE)
            c.new_path();c.move_to(x-150,1150);c.line_to(x-10,1130);c.curve_to(x+20,1220,x+170,1220,x+190,1290);c.line_to(x+190,1330);c.line_to(x-150,1330);c.close_path();fs(c,RED,12);rr(c,x-165,1315,370,46,20,WHITE,11);[line(c,[(x-5+i*32,1180+i*18),(x+35+i*32,1160+i*20)],12,WHITE) for i in range(3)]
        rr(c,-30,440,1140,90,0,hx('F2C230') if 0 else WHITE,0) if 0 else None
        label(c,'¿EJERCICIO?',540,260,pop(u,.05),130,INK,WHITE,-.03);label(c,'SOLO LOS ZAPATOS',540,420,pop(u,1.4),96,GRN,WHITE,.02)
def s10(c,t,s):
    if t<s[2]:
        ring=t>s[1]+.1;bg(c,hx('E8505B') if not ring else hx('F9C74F'),hx('F9A8A0') if not ring else hx('FFF0B8'));rays(c,540,900,WHITE,t,al=.16);floor(c,hx('9E2A3A') if not ring else hx('C78B1E'));j=12*sin(t*55) if ring else 0
        with at(c,540+j,900,1.0*pop(t,.1),j*.004):
            for e in(-1,1):line(c,[(e*170,300),(e*230,400)],50);el(c,e*190,-330,100,80,YEL,12)
            rr(c,-20,-440,40,100,8,GREY);el(c,0,0,360,None,TEAL,16);el(c,0,0,290,None,WHITE,12)
            if not ring:
                a=2*pi*cl((t-.9)/1.9)*.98;c.new_path();c.move_to(0,0);c.arc(0,0,260,-pi/2+a,1.5*pi);c.close_path();c.set_source_rgba(*RED,.3);c.fill();v=max(0,300-int(300*cl((t-.9)/1.9)));text(c,f'{v//60}:{v%60:02d}',0,0,220,INK)
            else:text(c,'¡RIIING!',0,0,130,RED)
        label(c,'5 MINUTOS',540,280,pop(t,.5),140,INK,WHITE,-.03) if not ring else label(c,'PUEDES PARAR',540,280,pop(t,s[1]+.4),124,GRN,WHITE,.02)
    else:
        u=t-s[2];bg(c,hx('4A2C8F'),hx('D9539B'));rays(c,540,1000,YEL,t,18,1.2,.22);floor(c,hx('2C1A5C'),1330)
        for e in(-1,1):
            for i in range(3):h=200+70*sin(t*15+i*2+e);x=540+e*(190+i*70);poly(c,[(x-60,1080),(x-30,1080-h*.6),(x,1080-h),(x+30,1080-h*.6),(x+60,1080)],ORG)
        bru(c,540,1330,t,1.1,L=(-80,-120+30*sin(t*40)),R=(80,-120-30*sin(t*40)),bL=60,bR=-60,eyes='wide',mouth='grin',look=(0,.7),hy=10*abs(sin(t*12)))
        rr(c,60,1080,960,60,14,hx('8A4B2A'));rr(c,380,930,320,150,14,hx('4A5060'));el(c,540,1005,24,None,WHITE,0)
        for i in range(5):q=(u*1.3+i/5)%1;rr(c,700+q*330,900-300*q+400*q*q+i*8,90,110,6,WHITE,7)
        m=5+int(cl((u-.4)/1.6)*42);rr(c,250,390,580,200,30,INK,12);text(c,f'{m} MIN',540,490,170,GRN);label(c,'¡UNA MÁS!',540,270,pop(u,1.5),124,YEL,INK,-.04)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('F5476B'),hx('FBB1BD'));rays(c,540,850,WHITE,t,al=.18);floor(c,hx('A11D3F'))
        j=8*sin(t*45)
        def f():
            rr(c,-300,-500,600,1000,0,hx('5B3FB0'),0)
            for e in(-1,1):el(c,e*85,-90,58,70,WHITE,10);el(c,e*85-20,-80,22,None,INK,0)
            c.new_path();c.arc(0,40,100,0,pi);c.close_path();fs(c,hx('7A1F2B'),10)
        for e in(-1,1):limb(c,(650+e*170,900),(650+e*300,780+50*sin(t*12+e)),30*e,40,INK)
        phone(c,650+j,880,400,680,1,.03*sin(t*8),WHITE,f);bru(c,200,G,t,.85,L=(-60,-230),R=(60,-230),bL=80,bR=-80,eyes='wide',mouth='wavy',look=(.9,0),sweat=True)
        for i,(q,x,y) in enumerate((('¡Mírame!',800,470),('¡1 mensaje!',330,560),('¡Oferta!',870,1290))):bubble(c,x,y,370,120,(-60 if x>540 else 120,100 if y<900 else -100),q,pop(t,.2+i*.5,.25),62)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('6FC2D0'),hx('DDF3F5'));floor(c,hx('3B8794'));rr(c,560,520,420,870,10,hx('2A3550'),16)
        def f():
            for e in(-1,1):el(c,e*42,-40,28,34,WHITE,7);el(c,e*42,-30,10,None,INK,0)
            c.new_path();c.arc(0,60,34,1.2*pi,1.8*pi);fs(c,None,9)
        phone(c,770,1080,200,340,1,0,hx('9C8BE0'),f);k=ease(u,.65,.3);w=420*k
        if w>4:rr(c,980-w,520,w,870,10,hx('C9803F'),12);el(c,1010-w if w>70 else 980,960,18,None,YEL,8) if w>70 else None
        bru(c,300,G,t,1.05,L=(-120,-60),R=(170,-160),eyes='open' if k<1 else 'happy',mouth='line' if k<1 else 'grin',look=(.8,0));label(c,'A OTRO CUARTO',540,330,pop(u,.1),118,GRN,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('3A3F7A'),hx('7278C0'));floor(c,hx('242857'),1420);rr(c,90,760,900,640,50,hx('8A4B2A'));rr(c,60,1180,960,300,30,hx('E8E4F5'));gl=.5+.3*sin(t*8)
        el(c,540,1130,430,170,(.6,.95,1,.35*gl),0);rr(c,640,1130,240,60,18,INK);rr(c,655,1140,210,40,10,hx('BDF4FF'),0)
        rr(c,210,930,660,240,100,WHITE);head(c,480,960,t,'half','smile',(.9,.6),1.15,.1,skin=SK,hair=HR,beard=True)
        X_(c,540,960,230,pop(u,1.35),84);label(c,'NO CUENTA',540,400,pop(u,1.4),150,RED,WHITE,-.05)
def s12(c,t,s):
    bg(c,hx('58A5F0'),hx('D5EBFF'));dots(c,hx('72B4F3'),10);floor(c,hx('2E6CB0'));u=t-s[1];HS=[150,230,330,450,590];X=[270,390,530,700,900]
    for i in range(4,-1,-1):
        h=HS[i];w=h*.28;a=1.12*ease(t,1.1+i*.17,.3)**2 if i<4 else .9*cl((t-3.9)/.7)**2
        with at(c,X[i]+w/2,G-20,1,a):
            rr(c,-w,-h,w,h,10,[GRN,YEL,ORG,RED,hx('8C5BD6')][i],11)
            if i==4:
                with at(c,-82,-300,1,-pi/2):text(c,'TAREA',0,0,130)
    bru(c,130,G,t,.62,R=(150 if t>.9 else 90,-150),L=(-90,-50),eyes='open',mouth='smile',look=(.8,0));label(c,'5 MIN',250,1110,pop(t,.4),64,GRN,WHITE,-.05)
    for i,(q,a) in enumerate((('GANAS',0),('LUNES',.8),('MÚSICA ÉPICA',1.45))):
        k=pop(u,a,.25)
        if k>0:
            with at(c,430,270+i*150,k):rr(c,-350,-62,700,124,20,WHITE);text(c,q,-310,0,86,INK,al=0,maxw=510);X_(c,280,0,32,pop(u,a+.2,.2),34)
def s13(c,t,s):
    bg(c,hx('FFB84D'),hx('FFE9B8'));rays(c,300,900,WHITE,t,al=.25);floor(c,hx('B8702A'));op=t>1.0
    rr(c,640,600,370,790,10,hx('BDEBFA') if op else hx('B5713F'),16)
    if op:poly(c,[(1010,600),(1070,560),(1070,1430),(1010,1390)],hx('B5713F'));ganas(c,lerp(1250,820,ease(t,1.0,.7)),G+5,1.05,t,t<1.8)
    else:el(c,690,1000,20,None,YEL,8)
    bru(c,300,G,t,1.05,L=(-60,-90),R=(150,-200),bR=30,eyes='happy' if t<1 else 'half',mouth='smile',look=(.9,0));with_=pop(t,.3)
    if with_>0:
        with at(c,480,930,with_,-.08):rr(c,-150,-75,300,150,14,WHITE);text(c,'¡HECHO!',0,0,78,GRN,maxw=260);tick(c,135,-75,26,1,26)
    bubble(c,720,430,560,150,(80,190),'¿Llego tarde?',pop(t,s[1]+.05),90)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('2FB8A6'),hx('B8F2E6'));rays(c,540,900,WHITE,t,al=.18);floor(c,hx('1A7568'))
        if t<1.75:
            q=ease(t,.75,.6);rr(c,650,1090,250,300,20,GREY,12);[line(c,[(705+i*60,1140),(710+i*56,1350)],10) for i in range(3)]
            x=lerp(500,775,q);y=lerp(800,1130,q)-300*sin(pi*q);bru(c,300,G,t,1.05,L=(-120,-60),R=(150,-330) if t<.85 else(190,-200),eyes='open',mouth='grin',look=(.8,-.4))
            if q<.99:cal(c,x,y,.85-.35*q,'LUNES','4',q*5)
            label(c,'ADIÓS, LUNES',540,320,pop(t,.1),124,INK,WHITE,-.03)
        else:
            u=t-1.75;p=.9<u<1.15;rr(c,240,1130,600,200,40,hx('343A4C'),14);el(c,540,1110,240,90,hx('9E1F2A'),14);y=1050+(45 if p else 0);el(c,540,y,240,95,RED,14);text(c,'5 MIN',540,y-5,120)
            hy=y-40 if u>.9 else 760+30*sin(t*6);limb(c,(900,420),(560,hy-60),-60,80,SH);el(c,555,hy-20,66,None,SK);label(c,'EMPIEZA',540,300,pop(u,.1),170,YEL,INK,-.03)
            if u>.9:[line(c,[(540+300*cos(a),1060+190*sin(a)),(540+(380+30*sin(t*20))*cos(a),1060+260*sin(a))],16,YEL) for a in[pi+i*pi/7 for i in range(8)]]
    else:
        u=t-s[1];bg(c,hx('F0544F'),hx('F9B26B'));rays(c,540,850,WHITE,t,al=.15);floor(c,hx('5B606E'),1230)
        for i in range(12):
            for j in range(2):c.new_path();c.rectangle(i*90,1290+j*60,90,60);c.set_source_rgba(*(WHITE if (i+j)%2 else INK));c.fill()
        line(c,[(130,1330),(130,560)],24);line(c,[(950,1330),(950,560)],24);rr(c,90,480,900,170,20,INK,12);text(c,'HOY EMPIEZO:',540,540,76,YEL);text(c,'_ _ _ _ _ _' if (u*2)%1<.6 else '_ _ _ _ _  ',540,605,60)
        bru(c,540,G+20,t,.95,L=(-150,-140),R=(150,-140),bL=60,bR=-60,eyes='open',mouth='grin',lean=.03*sin(t*8));label(c,'¿Y TÚ?',540,280,pop(u,.05),190,YEL,INK,-.04)
SC=[s1b,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
