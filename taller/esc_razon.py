from kit import *
from esc import floor,G
KEY=set('ganar discusión solo damián razón confirma atajo lago cerró insistió persiana loro dije ganó nadie cansaron gol equipo marcador propósito pregunta contestar batallas toalla batalla frase tenías duele lado contra problema termómetro cuéntame más minuto quieran acompañado cenar'.split())
SK=hx('A8683F');HR=hx('231A1C');SH=hx('8CC63F');MO=hx('D6336C')
def dam(c,x,y,t,k=1,**h):
    a={**dict(shirt=SH,pants=hx('4B4F73'),skin=SK,hair=HR,style='flat',must=True,tie=False),**h}
    guy(c,x,y,t,k,**a)
    if not a.get('lean') and a.get('legs')!='walk':
        with at(c,x,y-k*(150+158),k):
            for e in(-1,1):poly(c,[(0,0),(e*46,-26),(e*46,26)],MO,8)
            el(c,0,0,13,None,MO,7)
def cla(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=hx('FF8A5C'),pants=hx('3E5C76'),skin=hx('E0A27A'),hair=hx('7A2E3A'),style='melena',tie=False,seed=2),**h})
def kid(c,x,y,t,k=.7,**h):guy(c,x,y,t,k,**{**dict(shirt=hx('4FB3E8'),pants=hx('6B4A8A'),skin=SK,hair=HR,style='curly',tie=False,seed=4),**h})
def parrot(c,x,y,k,t,talk=False,heart=False,stache=True):
    G1=hx('E8413C')
    with at(c,x,y,k,.05*sin(t*5)):
        poly(c,[(-40,150),(40,150),(60,400),(0,440),(-50,390)],hx('2F7FD8'),11)
        el(c,0,40,140,190,G1,12);el(c,10,80,85,120,hx('FFB84D'),0)
        for e in(-1,1):
            with at(c,e*125,30,1,e*(-.15-(.35*abs(sin(t*12)) if talk else 0))):el(c,0,50,46,130,hx('2F7FD8'),11);el(c,0,20,30,60,YEL,0)
        for i in(-1,0,1):
            with at(c,i*22,-275,1,i*.4):el(c,0,-20,18,52,[YEL,G1,hx('2F7FD8')][i],9)
        el(c,0,-165,125,118,G1,12)
        for e in(-1,1):el(c,e*55,-185,46,50,WHITE,8);el(c,e*55+6*sin(t*2),-180,15,None,INK,0)
        o=24*abs(sin(t*13)) if talk else 0
        poly(c,[(-26,-118),(26,-118),(0,-70+o)],hx('7A1F2B'),8)
        c.new_path();c.move_to(-42,-140);c.curve_to(-30,-175,30,-175,42,-140);c.curve_to(36,-110,14,-95,0,-78);c.curve_to(-14,-95,-36,-110,-42,-140);c.close_path();fs(c,hx('3A3344'),9)
        if stache:
            for e in(-1,1):c.new_path();c.move_to(0,-96);c.curve_to(e*30,-112,e*70,-96,e*88,-66);c.curve_to(e*50,-62,e*20,-66,0,-84);c.close_path();fs(c,HR,7)
            for e in(-1,1):poly(c,[(0,-28),(e*50,-54),(e*50,-2)],MO,8)
            el(c,0,-28,14,None,MO,7)
        for e in(-1,1):line(c,[(e*45,225),(e*45,250)],26,INK);line(c,[(e*45,225),(e*45,250)],12,ORG)
def heart(c,x,y,k,f=RED,lw=9):
    if k<=0:return
    with at(c,x,y,k):c.new_path();c.move_to(0,60);c.curve_to(-110,-15,-60,-90,0,-35);c.curve_to(60,-90,110,-15,0,60);c.close_path();fs(c,f,lw)
def medal(c,x,y,k,t):
    with at(c,x,y,k):
        for e in(-1,1):poly(c,[(e*70,-190),(e*30,-190),(-e*8,-40),(e*30,-40)],[RED,hx('3C8FD9')][e>0],8)
        el(c,0,20,82,None,YEL,11);el(c,0,20,62,None,None,6);text(c,'Nº1',0,20,54,INK)
def candle(c,x,y,k,t):
    with at(c,x,y,k):
        rr(c,-17,-110,34,110,6,WHITE,8);el(c,0,-142,14,30+4*sin(t*17),ORG,7);el(c,0,-134,6,13,YEL,0);el(c,0,0,42,13,GREY,8)
def plate(c,x,y,k=1,food=True):
    with at(c,x,y,k):
        el(c,0,0,105,28,WHITE,9);el(c,0,-3,66,15,hx('DDE6F0'),0)
        if food:el(c,-22,-22,42,28,hx('C9793B'),8);el(c,34,-18,24,20,GRN,7);el(c,62,-10,14,None,RED,6)
def table(c,x0,x1,y,cloth=RED,h=230):
    rr(c,x0,y,x1-x0,52,14,cloth);n=8;w=(x1-x0-30)/n
    for i in range(n):poly(c,[(x0+15+i*w,y+48),(x0+15+(i+1)*w,y+48),(x0+15+(i+.5)*w,y+100)],WHITE if i%2 else cloth,8)
    for a in(x0+70,x1-100):rr(c,a,y+90,34,h,8,hx('8A4B2A'))
def monster(c,x,y,k,t,fear=False,txt='PROBLEMA'):
    P=hx('7A4FC9')
    with at(c,x+(8*sin(t*45) if fear else 0),y,k):
        for e in(-1,1):poly(c,[(e*70,-330),(e*150,-440),(e*140,-280)],CREAM,11)
        p=[]
        for i in range(36):a=i*2*pi/36;r=1 if i%2 else 1.13;p.append((205*r*cos(a),-190+205*r*sin(a)))
        poly(c,p,P,12)
        for e in(-1,1):
            line(c,[(e*70,0),(e*70,30)],50);el(c,e*80,32,52,20,P,10)
            limb(c,(e*190,-190),(e*(110 if fear else 270),-90 if fear else -330),20,36,P)
            el(c,e*62,-245,48,56 if fear else 46,WHITE,9);el(c,e*62-(14 if fear else 0),-240,10 if fear else 17,None,INK,0)
            line(c,[(e*18,-300+(-18 if fear else 18)),(e*108,-300+(12 if fear else -22))],15)
        if fear:c.new_path();c.move_to(-60,-150);c.curve_to(-30,-185,-20,-115,0,-150);c.curve_to(20,-185,30,-115,60,-150);fs(c,None,11)
        else:
            c.new_path();c.arc(0,-165,72,0,pi);c.close_path();fs(c,hx('3A1650'),10)
            for e in(-1,1):poly(c,[(e*50,-165),(e*20,-165),(e*35,-128)],WHITE,6)
        rr(c,-165,-85,330,84,12,WHITE,9);text(c,txt,0,-43,56,INK,maxw=300)
def night(c,t,y=1200,a=hx('1C2454'),b=hx('5E5BA8')):
    bg(c,a,b)
    for i in range(22):spark(c,(i*271)%1080,130+(i*173)%850,6+(i%3)*4+2*sin(t*4+i),WHITE,0)
def s1(c,t,s):
    if t<s[1]-.05:
        bg(c,hx('FF7A3D'),hx('FFD98A'));rays(c,540,900,WHITE,t,16,.4,.28);floor(c,hx('B5481C'));poly(c,[(230,G+20),(290,1250),(790,1250),(850,G+20)],hx('3C8FD9'));text(c,'1',540,1325,110,WHITE,8)
        dam(c,540,1255,t,1.12,L=(-190,-330+20*sin(t*14)),R=(190,-330+20*sin(t*14+1)),bL=-40,bR=40,eyes='happy',mouth='grin');medal(c,540,1035,.62,t)
        for i in range(24):q=(t*.7+i*.137)%1;poly(c,[(a+(i*97)%1080,b+480+q*900) for a,b in((0,0),(24,8),(16,34),(-8,24))],[RED,YEL,GRN,hx('3C8FD9')][i%4],5)
    else:
        u=t-s[1];night(c,t);floor(c,hx('141A40'),1300);el(c,540,1010,430,None,(1,.8,.4,.16),0)
        dam(c,300,1500,t,1.05,L=(-70,-150),R=(66,-222),bL=40,bR=70,eyes='half',mouth='frown',look=(.8,.1));medal(c,300,1235,.42,t)
        rr(c,800,900,180,330,24,hx('8A4B2A'));rr(c,825,930,130,190,12,hx('B5713F'),7)
        line(c,[(800,900),(860,1000),(980,900)],4,WHITE);line(c,[(860,1000),(830,1060)],4,WHITE);el(c,828,1075+14*sin(t*3),14,None,INK,0)
        table(c,90,990,1230,hx('B8324A'));candle(c,560,1232,1,t);plate(c,370,1226);plate(c,790,1226,1,False)
    label(c,'TENER SIEMPRE LA RAZÓN',540,215,1,78,INK,WHITE,-.02);label(c,'SALE CARO',540,365,1,124,YEL,INK,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('27B3A5'),hx('C5F5E4'));rays(c,540,850,WHITE,t,al=.22);floor(c,hx('14776C'));shadow(c,540,G,220);dam(c,540,G,t,1.25,L=(-110,-60),R=(160,-300+25*sin(t*14)),bR=50,eyes='open',mouth='grin');label(c,'DAMIÁN',540,330,pop(t,.12),160,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('2A1F55'),hx('6B3FA0'));floor(c,hx('1B1338'));on=(u*5)%1<.7 or u>1
        rr(c,150,250,780,250,40,INK,16,YEL if on else GREY);text(c,'LA RAZÓN',540,375,150,YEL if on else GREY,0)
        with at(c,540,600+14*sin(t*9),1):poly(c,[(-45,-60),(45,-60),(45,10),(105,10),(0,120),(-105,10),(-45,10)],YEL if on else GREY,12)
        el(c,540,1080,330,None,(1,.9,.4,.16),0);dam(c,540,G,t,.98,L=(-150,-200),R=(30,-150),bL=40,bR=70,eyes='closed',mouth='smile',hr=-.06)
    else:
        u=t-s[2];bg(c,hx('F05D7A'),hx('FFD0C0'));floor(c,hx('9E2A4E'));dam(c,430,G,t,1.2,L=(-110,-50),R=(-20,-120),bR=80,eyes='half',mouth='talk',look=(.8,.1))
        limb(c,(1120,1240),(800,990),30,60,hx('3C6FD9'));line(c,[(790,1040),(690,880)],40);line(c,[(790,1040),(690,880)],22,GREY);el(c,672,850,56,None,hx('3A3F4F'));el(c,802,995,46,None,hx('F2C6A0'))
        bubble(c,560,480,860,170,(-60,190),'Sí. Tengo razón.',pop(u,.1),96);stamp(c,'CONFIRMADO POR ÉL',560,1240,pop(u,1.15,.2),84,-.1)
def tree(c,x,y,k):
    with at(c,x,y,k):rr(c,-18,-120,36,120,6,hx('8A4B2A'));cloud(c,0,-190,.8,hx('3F9A48'))
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('6CC7F2'),hx('E0F6FF'));floor(c,GRN,1150);rr(c,-20,1230,1120,200,0,hx('5B606E'))
        for i in range(5):tree(c,(i*300-t*500)%1500-200,1190,.9)
        for i in range(8):rr(c,(i*200-t*900)%1500-200,1325,110,18,6,WHITE,0)
        car(c,480,1330,hx('F2A33A'),t,1.35,lambda:dam(c,30,75,t,.52,eyes='angry',mouth='talk',R=(170,-140),look=(.8,.2)))
        bubble(c,700,500,620,190,(-60,360),'Gire a la derecha',pop(t,.1),74,hx('BDF4FF'));bubble(c,290,730,420,170,(120,150),'¡QUE NO!',pop(t,.75),92,YEL)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F7D774'),hx('FFF3C4'));dots(c,hx('FBE28F'))
        with at(c,540,860,1,-.03):
            rr(c,-420,-440,840,880,24,hx('DDF0C8'),14)
            for p in(((-420,-200),(420,-120)),((-150,-440),(-210,440)),((180,-440),(240,440))):line(c,p,34,WHITE)
            c.set_dash([30,24]);line(c,[(-300,330),(-180,330),(-180,-160),(210,-130),(230,-330)],16,hx('3C8FD9'));c.set_dash([])
            q=cl(u/.9);p=[(-300,330),(-120,250),(-40,60),(60,170),(130,-30),(20,-90),(140,-250),(230,-330)];n=q*(len(p)-1);j=int(n);pp=p[:j+1]+([(lerp(p[j][0],p[j+1][0],n-j),lerp(p[j][1],p[j+1][1],n-j))] if j<len(p)-1 else [])
            if len(pp)>1:line(c,pp,30);line(c,pp,17,RED)
            el(c,-300,330,30,None,YEL);el(c,230,-330,34,None,RED)
        limb(c,(250,1560),(400,1240-60*sin(u*3)),20,60,SH);el(c,400,1235-60*sin(u*3),44,None,SK);label(c,'ATAJO "SECRETO"',540,270,pop(u,.1),104,INK,YEL,-.03)
    else:
        u=t-s[2];bg(c,hx('8FD8F5'),hx('E3F8FF'));poly(c,[(-20,1000),(250,760),(520,1000)],hx('4FA85A'));poly(c,[(420,1000),(800,700),(1120,1000)],GRN);c.new_path();c.rectangle(-20,1000,1140,1000);fs(c,hx('3C9BDC'))
        y=1245+16*sin(t*3)+60*ease(u,.0,.6);c.save()
        with at(c,480,y,1.35,.06*sin(t*2)):car(c,0,0,hx('F2A33A'),0,1,lambda:dam(c,30,75,t,.52,eyes='wide',mouth='line',look=(-.3,0)))
        c.restore();c.new_path();c.rectangle(-20,1225,1140,800);fs(c,(.24,.6,.86,.8),0)
        for i in range(7):c.new_path();c.arc((i*190+t*60)%1330-120,1255+(i%2)*110,50,1.1*pi,1.9*pi);fs(c,None,10,hx('CBEBFF'))
        with at(c,890,1250+12*sin(t*4),1.1):
            el(c,0,0,95,55,WHITE);el(c,-70,-70,48,46,WHITE);poly(c,[(-112,-72),(-165,-58),(-110,-45)],ORG,8);el(c,-82,-80,8,None,INK,0);curve(c,(0,-10),(45,15),(80,-30),9)
        bubble(c,790,850,460,130,(60,230),'¿Se ha perdido?',pop(u,.6),58);label(c,'HA LLEGADO',540,290,pop(u,.25),130,GRN,WHITE,-.03)
def s4(c,t,s):
    if t<s[2]:
        ins=t>=s[1];u=t-s[1];bg(c,*((hx('F2603C'),hx('FFC98A')) if ins else (hx('5A6BD8'),hx('C5CEFF'))));floor(c,hx('8E2A1C') if ins else hx('323C8E'))
        if ins:rays(c,340,900,YEL,t,16,.5,.3)
        for i in range(0 if ins else 4):rr(c,40+i*270,640+(i%2)*90,220,900,10,hx('7484E0'),0);[rr(c,75+i*270+j*85,700+(i%2)*90+m*130,55,75,6,YEL,0) for j in(0,1) for m in range(3)]
        if not ins:floor(c,hx('323C8E'))
        cla(c,790,G,t,1.0,L=(-140,-190) if not ins else(-60,-120),R=(120,-40),bL=40,eyes='open' if not ins else 'half',mouth='talk' if not ins else 'line',look=(-.8,0))
        dam(c,320,G,t,1.08,legs='stand',L=(-120,-40),R=(140,-330+30*sin(t*16)) if ins else(110,-40),bR=40,eyes='closed' if not ins else 'angry',mouth='talk' if ins else 'smile',look=(.7,0))
        if not ins:bubble(c,640,500,780,190,(150,230),'Ese ya cerró.',pop(t,.7),100)
        else:label(c,'¡ESTÁ ABIERTO!',540,330,pop(u,.05,.2)*(1+.02*sin(t*30)),124,YEL,INK,-.04)
    else:
        u=t-s[2];night(c,t,a=hx('2B2F5C'),b=hx('6A5F95'));floor(c,hx('24264A'),1350);rr(c,110,560,860,800,16,hx('A34A3A'),14)
        rr(c,170,640,740,690,8,hx('B9C2CF'),12);[line(c,[(176,690+i*48),(904,690+i*48)],7,hx('8A94A5')) for i in range(13)]
        rr(c,150,440,780,130,20,hx('F2A33A'));text(c,'RESTAURANTE',540,505,88,INK)
        with at(c,540,800,1,.05*sin(t*3)):line(c,[(-110,-60),(0,-130),(110,-60)],8);rr(c,-190,-62,380,124,14,RED);text(c,'CERRADO',0,0,82,WHITE)
        dam(c,300,1560,t,.88,L=(-60,-130),R=(70,-150),eyes='half',mouth='frown',look=(.4,-.4));cla(c,780,1560,t,.88,L=(-70,-170),R=(60,-170),bL=60,bR=-60,eyes='angry',mouth='line',look=(-.9,0))
        rr(c,130,1335,820,46,12,CREAM);[rr(c,a,1380,34,110,6,hx('8A4B2A')) for a in(190,860)];candle(c,540,1337,.9,t);rr(c,345,1290,90,46,8,YEL,8);rr(c,640,1290,90,46,8,YEL,8);text(c,'galletas',390,1313,20,INK);text(c,'galletas',685,1313,20,INK)
        label(c,'CENA ROMÁNTICA',540,260,pop(u,.3),104,INK,YEL,-.03)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('F2C14E'),hx('FFEFC2'));floor(c,hx('A8701A'),1300);rr(c,650,480,280,220,12,WHITE,12);poly(c,[(670,680),(760,560),(830,640),(870,590),(910,680)],GRN,7)
        rr(c,400,960,640,330,60,hx('5A8FD0'),13);cla(c,570,1420,t,.85,legs='none',L=(-70,-60),R=(70,-60),eyes='half',mouth='line',look=(0,.1),hr=.05*sin(t*6),hy=8*sin(t*6));kid(c,850,1420,t,.72,legs='none',L=(-60,-60),R=(60,-60),eyes='half',mouth='line',hr=.05*sin(t*6+1),hy=8*sin(t*6+1))
        rr(c,380,1230,680,150,40,hx('6FA5E2'),13);dam(c,205,G+40,t,1.0,L=(-90,-50),R=(130,-280+30*sin(t*12)),bR=40,eyes='closed',mouth='talk')
        for x,y,a,q in((600,800,.5,'Ajá...'),(880,850,1.2,'Sí, sí...')):bubble(c,x,y-10,270,110,(20,85),q,pop(t,a),56)
        label(c,'NADIE DISCUTE',540,290,pop(t,.15),120,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('3FA66B'),hx('C6F0C2'));rays(c,540,900,WHITE,t,al=.16)
        for x,y in((90,650),(1000,620),(60,1350),(1010,1330)):cloud(c,x,y,.8,hx('2C7F4C'))
        line(c,[(150,1235),(930,1235)],50);line(c,[(150,1235),(930,1235)],30,hx('8A4B2A'));parrot(c,540,980,1.08,t,u>1.4)
        bubble(c,540,470,820,190,(20,170),'¡TE LO DIJE!',pop(u,1.6),124,YEL)
def battery(c,x,y,q,k=1):
    with at(c,x,y,k):
        rr(c,-95,-48,190,96,16,WHITE,11);rr(c,95,-20,18,40,5,INK,0)
        if q>.03:rr(c,-82,-35,164*q,70,8,GRN if q>.5 else ORG if q>.2 else RED,0)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('3558C8'),hx('A9BEFF'));rays(c,540,1000,YEL,t,16,.4,.25);floor(c,hx('1F3480'));dam(c,540,G+20,t,1.05,L=(-190,-250),R=(190,-250),bL=-90,bR=90,eyes='closed',mouth='grin')
        rr(c,130,240,820,360,30,INK,14,YEL);text(c,'DISCUSIONES',540,310,80,WHITE);text(c,'DAMIÁN',330,405,66,YEL);text(c,'LOS DEMÁS',730,405,66,YEL,maxw=330);text(c,'214',330,510,140,GRN);text(c,'0',730,510,140,RED)
    else:
        u=t-s[1];bg(c,hx('5C6478'),hx('B8BECB'));floor(c,hx('3E4454'));q=1-cl((u-.4)/2.4)
        dr=u>2.4;cla(c,310,G,t,1.02,L=(-110,-30),R=(110,-30),eyes='closed' if dr else 'half',mouth='line' if not dr else 'frown',hy=35*ease(u,2.0,.8));kid(c,770,G,t,.85,L=(-110,-30),R=(110,-30),eyes='closed' if dr else 'half',mouth='line' if not dr else 'frown',hy=35*ease(u,2.2,.8))
        battery(c,310,625,q,1.1);battery(c,770,710,max(0,q*1.15-.15),1.1);label(c,'GANAS DE HABLAR',540,300,pop(u,.1),108,INK,WHITE,-.03)
        if dr:
            for i in range(3):p=((u-2.4)*.8+i/3)%1;text(c,'z',560+p*60,900-p*220,50+p*60,WHITE,8)
        text(c,f'{int(q*100)}%',310,730,72,WHITE,9) if False else None
def ball(c,x,y,r,a):
    with at(c,x,y,1,a):el(c,0,0,r,None,WHITE,9);el(c,0,0,r*.36,None,INK,0);[el(c,r*.78*cos(i*1.257),r*.78*sin(i*1.257),r*.18,None,INK,0) for i in range(5)]
def s7(c,t,s):
    bg(c,hx('6CC7F2'),hx('DDF6FF'));c.new_path();c.rectangle(-20,950,1140,1000);fs(c,GRN,12)
    for i in range(3):c.new_path();c.rectangle(-20,1030+i*200,1140,90);fs(c,hx('48C473'),0)
    if t<s[1]:
        for i in range(9):line(c,[(560+i*56,560),(560+i*56,1180)],5,WHITE);line(c,[(560,600+i*70),(1030,600+i*70)],5,WHITE)
        line(c,[(550,1190),(550,550),(1040,550),(1040,1190)],40);line(c,[(550,1190),(550,550),(1040,550),(1040,1190)],22,WHITE)
        q=cl((t-.75)/.4);cla(c,800,1210,t,.8,shirt=SH,L=(-170,-190),R=(170,-190),eyes='wide',mouth='o' if q>.5 else 'line',look=(-.8,0))
        dam(c,250,1400,t,1.0,L=(-150,-120),R=(130,-190),eyes='angry',mouth='grin',look=(.8,0));ball(c,lerp(370,960,q),lerp(1360,680,q)-330*sin(q*pi),52-8*q,t*9)
        if t>1.15:label(c,'¡GOOOL!',470,330,pop(t,1.15,.2)*(1+.03*sin(t*25)),170,YEL,INK,-.05)
    else:
        u=t-s[1];x=430+90*ease(u,.0,1.0)
        for i in range(6):poly(c,[(a+(i*190+30),b+700+((i*83+u*260)%520)) for a,b in((0,0),(24,8),(16,34),(-8,24))],[RED,YEL,WHITE][i%3],5)
        for e in(-1,1):line(c,[(x-150+e*20,1395+e*12),(x-330,1395+e*12)],12,hx('8A6A3A'))
        dam(c,x,1470,t,1.1,legs='sit',L=(-200,-330),R=(200,-330),bL=-30,bR=30,eyes='happy',mouth='grin')
        k=pop(u,1.1)
        if k>0:
            with at(c,540,390,k):rr(c,-440,-160,880,320,30,INK,14,WHITE);text(c,'MI CASA',-225,-80,84,YEL);text(c,'PROBLEMAS',210,-80,84,YEL,maxw=390);text(c,'0',-225,60,170,WHITE);text(c,'1',210,60,170,RED)
        cla(c,930,1230,t,.55,shirt=SH,L=(-60,-20),R=(60,-20),eyes='half',mouth='frown',look=(-.8,0))
def s8(c,t,s):
    if t<s[1]:
        night(c,t,a=hx('18204A'),b=hx('4A3F86'));poly(c,[(-20,1420),(420,1180),(1100,1000),(1100,1940),(-20,1940)],hx('0F1430'));x=330+130*t;y=1300-55*t;el(c,x+190,y-330,420,None,(1,.8,.35,.2),0);el(c,x+190,y-330,250,None,(1,.85,.4,.28),0)
        dam(c,x,y,t,.95,legs='walk',spd=7,L=(-90,-60),R=(190,-230),bR=30,eyes='open',mouth='smile',look=(.8,-.2))
        X,Y=x+.95*190,y-.95*380+30;c.new_path();c.arc(X,Y,34,pi,2*pi);fs(c,None,9);rr(c,X-42,Y,84,110,14,YEL);el(c,X,Y+60,18,28,ORG,0);rr(c,X-50,Y-8,100,22,8,GREY,8);rr(c,X-50,Y+100,100,22,8,GREY,8)
        label(c,'¿QUÉ HACER?',540,310,pop(t,.2),128,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('F58AB0'),hx('FFDCE8'));floor(c,hx('B04A75'));k=pop(u,.45,.5)
        cla(c,810,G,t,1.0,L=(-130,-170),R=(110,-40),bL=40,eyes='happy' if u>2 else 'open',mouth='talk' if u>.5 else 'smile',look=(-.8,0));dam(c,300,G,t,1.1,L=(-110,-40),R=(90,-60),eyes='open',mouth='smile' if u<1.9 else 'talk',look=(.8,0))
        if k>0:
            with at(c,425,875,.2+.8*k,.06*sin(t*5)):
                c.new_path();c.move_to(-15,70);c.curve_to(-60,-150,150,-190,150,-30);c.curve_to(150,60,70,60,60,130);c.curve_to(40,190,-20,150,-15,70);c.close_path();fs(c,SK,12);c.new_path();c.move_to(25,40);c.curve_to(0,-90,105,-110,100,-20);c.curve_to(95,30,50,20,45,80);fs(c,None,10)
        bubble(c,500,490,880,180,(-150,200),'¿Qué me quieres decir?',pop(u,1.9),84);label(c,'1. PREGUNTA ANTES',540,250,pop(u,.05),94,GRN,WHITE,-.03)
def pot(c,x,y,k):
    with at(c,x,y,k):c.new_path();c.arc(0,0,135,pi,2*pi);c.close_path();fs(c,GREY,12);rr(c,-155,-16,310,36,14,hx('7C8798'));poly(c,[(0,-130),(-60,-230),(-10,-200),(20,-260),(50,-190),(60,-150)],RED,9)
def sword(c,x,y,r,k=1,bend=0):
    with at(c,x,y,k,r):
        c.new_path();c.move_to(-22,-40);c.curve_to(-22,-200,-22+bend*.4,-280,bend,-380);c.curve_to(22+bend*.6,-280,22,-200,22,-40);c.close_path();fs(c,hx('DDE6F0'),10);rr(c,-75,-50,150,28,12,YEL,10);rr(c,-15,-26,30,80,10,hx('8A4B2A'),9)
def knight(c,x,y,t,k,**h):
    dam(c,x,y,t,k,shirt=hx('8E9AC0'),**h);pot(c,x,y-k*545,k)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('E8593C'),hx('FFC27A'));floor(c,hx('8E2A1C'));rays(c,540,900,WHITE,t,al=.14);poly(c,[(690,G+5),(690,850),(730,790),(770,850),(770,900),(850,900),(850,790),(900,740),(950,790),(950,900),(1010,900),(1010,G+5)],hx('B08A6A'))
        knight(c,400,G,t,1.05,L=(-120,-120),R=(190,-240+20*sin(t*12)),bR=40,eyes='angry',mouth='line',look=(.7,0));sword(c,400+1.05*190,G-1.05*390+20*sin(t*12),.3)
        with at(c,275,1130,1):c.new_path();c.move_to(-95,-110);c.line_to(95,-110);c.curve_to(100,40,50,110,0,140);c.curve_to(-50,110,-100,40,-95,-110);c.close_path();fs(c,SH);text(c,'YO',0,0,100,WHITE,8)
        label(c,'2. ELIGE TUS BATALLAS',540,250,pop(t,.1),88,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('7CCBD8'),hx('E0F7F8'));floor(c,hx('3E8C9A'));b=150*ease(u,1.1,.6)
        rr(c,640,1130,360,270,14,WHITE)
        for i in range(3):rr(c,660-i*4,1062-i*62,320+i*8,66,26,[hx('F58AB0'),hx('FFC928'),hx('F58AB0')][i],11)
        for e in(-1,1):el(c,820+e*50,970,22,27,WHITE,7);el(c,820+e*50-7,974,9,None,INK,0)
        c.new_path();c.arc(820,1010,18,.1*pi,.9*pi);fs(c,None,7)
        knight(c,310,G,t,1.05,L=(-110,-30),R=(150,-190),bR=40,eyes='angry' if u<1.1 else 'open',mouth='line' if u<1.1 else 'wavy',look=(.9,.2));sword(c,310+1.05*150,G-1.05*340,.25,1,b)
        stamp(c,'NO ES BATALLA',540,400,pop(u,1.2,.2),112,-.07)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('4A5BD4'),hx('B4C0FF'));floor(c,hx('2A3690'));u=ease(t,.9,.9);y=lerp(1130,760,u)+8*sin(t*40)*(t>.6);kk=1.05
        hy=(y-(G-150*kk))/kk;dam(c,540,G,t,kk,L=(-190,hy),R=(190,hy),bL=-30*u,bR=30*u,eyes='angry' if u<.9 else 'wide',mouth='wavy',sweat=True)
        line(c,[(170,y),(910,y)],34);line(c,[(170,y),(910,y)],16,GREY)
        for e in(-1,1):rr(c,540+e*390-120,y-125,240,250,40,RED if e<0 else hx('B8324A'),13);text(c,['TENÍAS','RAZÓN'][e>0],540+e*390,y,64,WHITE,7);el(c,540+e*190*kk,y,30,None,SK,9)
        label(c,'3. LA FRASE DIFÍCIL',540,260,pop(t,.1),94,GRN,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('FFC928'),hx('FFF0B8'));rays(c,540,1000,WHITE,t,18,.3,.4);floor(c,hx('B8861A'));dam(c,540,G,t,1.25,L=(-80,-140),R=(80,-140),bL=70,bR=-70,eyes='closed',mouth='talk',hr=.04*sin(t*30))
        bubble(c,540,390,900,210,(0,190),'Tenías razón tú',pop(u,.05,.25),122)
    else:
        u=t-s[2];bg(c,hx('8C5BD6'),hx('E0CCFF'));floor(c,hx('4A2A80'));dam(c,320,G,t,1.05,L=(-110,-50),R=(150,-210),bR=30,eyes='half',mouth='smile' if u<.7 else 'wavy',look=(.8,-.2))
        r=1-.28*ease(u,.5,.8);x,y=750,800+10*sin(t*4);curve(c,(320+1.05*150,G-1.05*360),(640,1100),(x,y+220*r),8);
        c.new_path();c.save();c.translate(x,y);c.scale(200*r,235*r);c.arc(0,0,1,0,2*pi);c.restore();fs(c,RED,13);poly(c,[(x-24,y+262*r),(x+24,y+262*r),(x,y+225*r)],RED,9);text(c,'EGO',x,y-60*r,130*r,WHITE,9)
        with at(c,x+10,y+80*r,r,-.3):rr(c,-90,-32,180,64,30,hx('F2D0A0'),9);rr(c,-32,-32,64,64,4,hx('E0B27A'),6);[el(c,a,b,5,None,INK,0) for a in(-12,12) for b in(-12,12)]
        label(c,'¡AY!',330,520,pop(u,.8),150,YEL,INK,-.08)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('35B58A'),hx('C6F5DC'));floor(c,hx('1E7A5A'));q=ease(t,.45,.75);c.set_dash([50,36]);line(c,[(500,G+110),(500,620)],18,WHITE);c.set_dash([])
        cla(c,830,G,t,1.0,L=(-60,-130),R=(110,-40),eyes='open',mouth='smile' if q>.7 else 'line',look=(-.8,0));dam(c,lerp(230,565,q),G-260*sin(q*pi),t,1.0,L=(-150,-60-150*sin(q*pi)),R=(130,-60-190*sin(q*pi)),eyes='wide' if .05<q<.95 else 'happy',mouth='o' if .05<q<.95 else 'grin')
        label(c,'4. CAMBIA DE LADO',540,270,pop(t,.1),100,GRN,WHITE,-.03)
    else:
        u=t-s[1];f=u>1.7;bg(c,hx('FF9F45'),hx('FFE6B0'));rays(c,300,950,WHITE,t,al=.25);floor(c,hx('B8651E'))
        if not f:dam(c,250,G,t,.95,L=(-90,-40),R=(150,-200),eyes='angry',mouth='line',look=(.8,0));cla(c,830,G,t,.95,L=(-150,-200),R=(90,-40),eyes='angry',mouth='line',look=(-.8,0));X_(c,540,850,95,pop(u,.55,.25),60)
        else:
            v=u-1.7;cla(c,180,G,t,.92,L=(-60,-120),R=(90,-60),eyes='angry',mouth='smile',look=(.9,0));dam(c,455,G,t,.95,L=(-90,-150),R=(170,-210),bL=20,eyes='angry',mouth='smile',look=(.9,0));monster(c,850,G-25,1.0-.32*ease(v,.7,.8),t,v>.75)
        label(c,'LOS DOS JUNTOS' if f else 'TÚ CONTRA ELLA',540,320,pop(u,1.75 if f else .05,.25),112,GRN if f else GREY,WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        a=t>2.6;bg(c,hx('4FB3E8'),hx('D8F3FF'));rr(c,90,470,300,360,14,hx('FFF3C4'),12);line(c,[(240,470),(240,830)],10);line(c,[(90,650),(390,650)],10);floor(c,hx('23709A'))
        cla(c,790,G,t,1.05,L=(-120,-30) if not a else(-150,-170),R=(120,-30) if not a else(150,-170),eyes='wide' if a else 'open',mouth='o' if a else 'line',look=(-.8,0));dam(c,310,G,t,1.08,L=(-100,-40),R=(20,-160),bR=70,eyes='open',mouth='talk',look=(.8,0))
        bubble(c,500,430,840,190,(-150,230),'Tenías razón.',pop(t,2.45),116)
        if a:
            for i in range(3):b=-pi/2+(i-1)*.45;line(c,[(790+200*cos(b),890+200*sin(b)),(790+260*cos(b),890+260*sin(b))],14,RED)
    else:
        u=t-s[1];bg(c,hx('FF8E6B'),hx('FFE1C8'));floor(c,hx('B04A2A'));cla(c,850,G+60,t,1.15,L=(-300,-330),R=(90,-60),bL=-20,eyes='wide',mouth='wavy',look=(-.9,0),front='R');dam(c,380,G+110,t,1.4,L=(-110,-40),R=(110,-40),eyes='half',mouth='line',look=(.4,.5))
        with at(c,395,975,1,.35):rr(c,-10,-17,250,34,17,WHITE,9);rr(c,20,-6,150*cl(u/.8),12,6,RED,0);el(c,-4,0,20,None,RED,8)
        limb(c,(765,1085),(545,745),-30,40,hx('FF8A5C'));el(c,530,735,42,34,hx('E0A27A'),10)
        label(c,'¿TIENES FIEBRE?',540,290,pop(u,.2),110,WHITE,INK,-.03)
def s13(c,t,s):
    if t<s[1]:
        night(c,t);el(c,850,430,100,None,hx('FFF1B8'));floor(c,hx('141A40'),1330);clock(c,240,420,130,.5+t*1.05,t*12.6)
        rr(c,130,1080,820,230,40,hx('B8324A'),13);dam(c,340,1440,t,.95,legs='none',L=(-90,-60),R=(110,-150),eyes='happy',mouth='smile',look=(.8,0));cla(c,740,1440,t,.95,legs='none',L=(-120,-180+20*sin(t*8)),R=(90,-60),eyes='happy',mouth='talk')
        rr(c,110,1265,860,130,36,hx('D04A62'),13)
        for i in range(3):q=(t*.6+i/3)%1;heart(c,540+30*sin(q*8),950-q*380,.9*min(1,q*5,(1-q)*4))
    else:
        u=t-s[1];bg(c,hx('F58AB0'),hx('FFE3EC'));rays(c,540,900,WHITE,t,al=.25)
        for x,y in((90,650),(1000,620),(60,1350),(1010,1330)):cloud(c,x,y,.8,hx('5FBF7A'))
        line(c,[(150,1235),(930,1235)],50);line(c,[(150,1235),(930,1235)],30,hx('8A4B2A'));parrot(c,540,980,1.08,t,u>2.0);bubble(c,540,470,880,190,(20,170),'¡CUÉNTAME MÁS!',pop(u,2.1),112,WHITE)
        for i in range(4):heart(c,[170,910,220,860][i],[830,800,1110,1090][i]+10*sin(t*4+i),.8*pop(u,2.3+i*.1),RED)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('5C6BD8'),hx('C8D0FF'));rr(c,500,560,80,90,14,GREY);clock(c,540,960,330,0,t/s[1]*2*pi*.97,WHITE,YEL);label(c,'1 MINUTO',540,330,pop(t,.5),140,INK,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('FFB55A'),hx('FFEBC0'));el(c,540,560,300,None,(1,1,1,.3),0);line(c,[(540,120),(540,420)],10);poly(c,[(400,520),(680,520),(610,410),(470,410)],YEL)
        dam(c,250,1480,t,.95,L=(-70,-150),R=(80,-150),eyes='happy',mouth='smile');kid(c,545,1450,t,.8,L=(-150,-290),R=(150,-290),eyes='happy',mouth='grin');cla(c,835,1480,t,.95,L=(-80,-150),R=(70,-150),eyes='happy',mouth='talk',look=(-.6,0))
        table(c,70,1010,1260,RED,170);[plate(c,x,1256,.95) for x in(250,545,835)];parrot(c,960,640,.4,t,False)
        rr(c,890,738,140,16,6,hx('8A4B2A'),8);heart(c,540,640,1.5*pop(u,.9)*(1+.05*sin(t*8)))
    else:
        u=t-s[2];bg(c,hx('3A4270'),hx('6B74A8'));k=ease(u,1.2,.4)
        c.save();c.new_path();c.rectangle(540,0,560,1920);c.clip();bg(c,hx('FFB55A'),hx('FFEBC0'));c.restore()
        el(c,270,1000,200,46,WHITE,11);el(c,270,994,130,26,hx('DDE6F0'),0);medal(c,270,930,1.25,t)
        cla(c,900,1290,t,.62,eyes='happy',mouth='smile',L=(-60,-120),R=(60,-120));dam(c,680,1290,t,.62,eyes='happy',mouth='grin',L=(-60,-120),R=(60,-120));rr(c,560,1180,500,44,12,RED);[plate(c,x,1172,.75) for x in(690,900)];heart(c,790,770,1.0*(1+.08*sin(t*8)))
        line(c,[(540,0),(540,1920)],16);label(c,'¿Y TÚ?',540,290,pop(u,.05)*(1+.02*sin(t*6)),180,YEL,INK,-.04)
        label(c,'¿GANAR?',275,600,pop(u,.75),76,GREY,WHITE,-.04);label(c,'¿JUNTOS?',800,600,pop(u,1.6),76,GRN,WHITE,.04);text(c,'Cuéntamelo en los comentarios',540,1425,66,WHITE,9)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
