from kit import *
from esc import floor,G,city
KEY=set('ocupado avanzar hámster ernesto prisa ducha incendios solito desploma mudo corre dónde remar amarrado muelle importante cansancio medalla propósito destino uno tarea teléfono soltar peso pregunta ruido verdad mitad doble lejos sentado dirección vas'.split())
SH=hx('3C8FD9');HR=hx('1F1A24');SK=hx('E8B088');TI=dict(tie=True)
LK=dict(skin=SK,hair=HR,style='none',must=True)
def ern(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('3A3F4F')),**LK,**h})
def hamster(c,x,y,k,t,run=True):
    B=hx('E9A85B')
    with at(c,x,y-(abs(sin(t*18))*10 if run else 0),k):
        for e in(-1,1):p=t*18+(0 if e>0 else pi);line(c,[(e*70,60),(e*70+45*cos(p),115)],34);line(c,[(e*70,60),(e*70+45*cos(p),115)],18,hx('F7C9A0'))
        el(c,0,10,165,115,B,12);el(c,10,50,105,62,CREAM,0)
        for ex in(75,155):el(c,ex,-120,34,36,B,10);el(c,ex,-118,16,18,hx('F7A6A0'),0)
        el(c,120,-45,100,88,B,12)
        for ex in(98,165):el(c,ex,-62,22,27,WHITE,7);el(c,ex+7,-60,9,None,INK,0)
        el(c,150,-22,13,10,hx('E8707A'),6);rr(c,140,2,22,24,4,WHITE,6);el(c,82,-12,20,13,(1,.4,.4,.5),0)
def s1(c,t,s):
    m=t>=s[1];bg(c,hx('FF9F45') if m else hx('4D7CF0'),hx('FFE0A0') if m else hx('B5CCFF'));rays(c,540,950,WHITE,t,al=.15);floor(c,hx('B8651E') if m else hx('2C489E'))
    if not m:
        for i in range(7):x=(i*190-t*900)%1330-130;line(c,[(x,760+(i%4)*130),(x+130,760+(i%4)*130)],12,(1,1,1,.6))
        poly(c,[(760,1310),(840,1310),(880,840),(810,840)],GREY);rr(c,730,760,260,110,18,INK);text(c,'0.0 KM',860,815,66,GRN)
        rr(c,170,1300,680,80,30,hx('343A4C'));[rr(c,190+((i*110-t*700)%620),1312,46,20,6,GREY,0) for i in range(6)]
        ern(c,470,1305,t,1.0,legs='walk',spd=19,lean=.15,L=(-120+70*sin(t*19),-140),R=(120+70*sin(t*19),-150),eyes='wide',mouth='talk',look=(.6,0),sweat=True)
    else:
        u=t-s[1];poly(c,[(380,1400),(540,960),(700,1400)],hx('B5713F'));
        for lw,q in((58,INK),(38,RED)):el(c,540,960,360,None,None,lw,q)
        for i in range(14):a=i*pi/7-t*6;line(c,[(540+318*cos(a),960+318*sin(a)),(540+352*cos(a),960+352*sin(a))],12)
        hamster(c,520,1160,1.0,t);el(c,540,960,24,None,YEL);bubble(c,790,640,330,140,(-70,200),'¿Y yo qué?',pop(u,.55),66)
    label(c,'ESTAR OCUPADO',540,210,1,100,INK,WHITE,-.02);label(c,'NO ES AVANZAR',540,378,1,112,YEL,INK,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('F25C7A'),hx('FFC2B0'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('9E2A4E'));shadow(c,540,G,220);ern(c,540,G,t,1.25,L=(-110,-60),R=(165,-300+25*sin(t*14)),bR=50,eyes='open',mouth='grin',look=(.3,0));label(c,'ERNESTO',540,330,pop(t,.15),150,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('2FAE9A'),hx('BDF0DF'));floor(c,hx('1B7768'))
        for i in range(8):x=(i*170-t*1500)%1360-140;line(c,[(x,560+(i*137)%760),(x+190,560+(i*137)%760)],12,(1,1,1,.7))
        ern(c,540,G,t,1.05,legs='walk',spd=22,lean=.14,L=(-170,-120),R=(170,-120),eyes='wide',mouth='talk',sweat=True)
        for i in range(6):
            a=-pi*(.02+i*.192)+.12*sin(t*15+i);hxx,hy=540+20+330*cos(a),1010+260*sin(a);limb(c,(560,1060),(hxx,hy),26*(-1)**i,30,SH);el(c,hxx,hy,26,None,SK)
            with at(c,hxx,hy-48,1,.1*sin(t*9+i)):
                if i==0:rr(c,-28,-48,56,96,10,INK,7);rr(c,-20,-38,40,74,4,hx('BDF4FF'),0)
                elif i==1:rr(c,-36,-34,64,72,8,WHITE,8);el(c,-4,-34,32,10,hx('6B3F22'),7)
                elif i==2:clock(c,0,0,46,t*3,t*14)
                elif i==3:rr(c,-58,-40,116,84,8,ORG,8);rr(c,-46,-56,50,24,6,ORG,8)
                elif i==4:rr(c,-44,-56,88,112,6,WHITE,8);[line(c,[(-26,-30+j*24),(26,-30+j*24)],6,GREY) for j in range(4)]
                else:rr(c,-64,-36,128,80,14,hx('8A4B2A'),8);rr(c,-22,-54,44,24,8,None,8)
        ern(c,540,G,t,1.05,legs='none',lean=.14,L=(-60,-110),R=(60,-110),hand=False,eyes='wide',mouth='talk',sweat=True)
        label(c,'¡NUNCA PARA!',540,270,pop(u,.05)*(1+.03*sin(t*26)),120,RED,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('9BD8E8'),hx('D9F3F8'))
        for i in range(8):
            for j in range(12):rr(c,i*145-10,j*135-10,135,125,10,hx('B9E6F0'),0)
        floor(c,hx('5AA5BC'),1400);line(c,[(870,420),(870,300),(620,300)],46);line(c,[(870,420),(870,300),(620,300)],24,GREY);poly(c,[(520,380),(720,380),(670,300),(570,300)],GREY)
        ern(c,560,G,t,1.1,L=(-150,-150),R=(135,-235+20*sin(t*14)),bR=60,eyes='wide',mouth='talk',look=(.5,.6))
        for i in range(20):q=(t*2.2+i*.31)%1;x=470+(i*61)%310;line(c,[(x,395+q*950),(x,435+q*950)],8,hx('3C8FD9')) if abs(x-560)>120 or q<.28 else None
        rr(c,300,980,170,90,40,WHITE);el(c,385,985,84,24,hx('F2D08F'));[el(c,340+i*30,982+4*sin(t*9+i),12,9,[RED,ORG,YEL,GRN][i],5) for i in range(4)]
        with at(c,560+1.1*135,G-1.1*385+22*sin(t*14),1,-.6):line(c,[(0,0),(0,-90)],16,GREY);el(c,0,-105,20,28,GREY,7)
        for i in range(7):q=(t*.5+i/7)%1;el(c,250+i*95,1380-q*330,16+(i%3)*9,None,(1,1,1,.75),6)
        poly(c,[(60,480),(330,480),(300,1400),(40,1400)],hx('F47C9B'),12) if 0 else None
        label(c,'DESAYUNO EXPRÉS',540,190,pop(u,.35),92,INK,YEL,-.03)
def flame(c,x,y,k,t):
    with at(c,x,y,k,0,k*(1+.12*sin(t*17+x))):
        c.new_path();c.move_to(-90,0);c.curve_to(-130,-120,-40,-150,-50,-260);c.curve_to(30,-220,50,-160,45,-130);c.curve_to(70,-150,70,-180,68,-190);c.curve_to(130,-110,120,-40,90,0);c.close_path();fs(c,ORG);c.new_path();c.move_to(-45,0);c.curve_to(-60,-70,0,-80,-5,-140);c.curve_to(50,-90,60,-40,45,0);c.close_path();fs(c,YEL,0)
def s3(c,t,s):
    if t<1.25:
        bg(c,hx('6C5CE0'),hx('C7BFFF'));dots(c,hx('8375E8'));phone(c,540,900,560,1020,1,.03*sin(t*30),CREAM)
        for i in range(9):
            k=pop(t,.05+i*.11,.2);x=300+(i%2)*470+(i%3)*20;y=470+i*98
            bubble(c,x,y,340,100,(60 if i%2 else -60,85),['¿Ya?','¿Puedes?','¡Urgente!','¿Viste?','¡Ojo!','¿Y?','Hola??','¡YA!','...'][i],k,58,[WHITE,YEL,hx('9AF0C0')][i%3])
        label(c,'99+ MENSAJES',540,260,1,110,RED,WHITE,-.03)
    elif t<2.35:
        bg(c,hx('F2B84B'),hx('FFE9B5'));floor(c,hx('A8701A'),1300);rr(c,120,430,840,330,20,WHITE,14);line(c,[(180,690),(330,600),(480,650),(640,520),(880,600)],16,RED)
        ern(c,540,1330,t,.95,eyes='half',mouth='frown',L=(-60,-130),R=(48,-228),bR=70)
        for e in(-1,1):head(c,540+e*330,1000,t,'closed' if e<0 else 'half','talk',k=.95,style='long' if e<0 else 'flat',hair=[INK,hx('6B2E1F')][e<0],skin=[hx('A9683F'),hx('F2C6A0')][e<0],seed=e)
        c.new_path();c.save();c.translate(540,1240);c.scale(520,130);c.arc(0,0,1,0,2*pi);c.restore();fs(c,hx('8A4B2A'),14)
        label(c,'REUNIÓN #7',540,270,pop(t,1.27,.2),116,INK,WHITE,.03)
    elif t<s[1]:
        bg(c,hx('E8413C'),hx('F9A05A'));floor(c,hx('8E1F2A'))
        for i in range(3):flame(c,760+i*110,G+10,1.3+.3*(i==1),t)
        ern(c,290,G,t,1.05,L=(60,-110),R=(170,-170),eyes='angry',mouth='line',look=(.9,0));rr(c,330,1070,90,220,36,RED);rr(c,352,1040,46,34,8,INK,6)
        for i in range(9):q=(t*2.4+i/9)%1;el(c,470+q*300,1080+40*sin(i*2)*q,16+q*46,None,WHITE,5)
        label(c,'¡FUEGO!',540,270,pop(t,2.37,.2),140,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('2A2347'),hx('6A4A7C'));floor(c,hx('1B1630'));el(c,760,800,330,None,(1,.75,.3,.22),0)
        ern(c,430,G,t,1.2,L=(-110,-50),R=(165,-240),bR=30,eyes='open',mouth='wavy' if u>.6 else 'smile',look=(-.9 if u>.6 else .8,-.1),sweat=u>.6)
        x,y=430+1.2*165,G-1.2*390;line(c,[(x,y+10),(x+60,y-110)],20);line(c,[(x,y+10),(x+60,y-110)],9,hx('F2D08F'));flame(c,x+62,y-105,.5,t);label(c,'UPS...',540,330,pop(u,.65),170,WHITE,INK,-.05)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('1E2350'),hx('4C5796'));el(c,250,360,85,None,hx('FFF1B8'))
        for i in range(16):spark(c,(i*271)%1080,(i*173)%700,8+(i%3)*4,WHITE,0)
        floor(c,hx('141838'),1330);rr(c,110,1000,60,390,16,hx('8A4B2A'));rr(c,910,1130,60,260,16,hx('8A4B2A'))
        q=cl((t-.75)/.4);im=max(0,1-abs(t-1.2)*4) if t>1.1 else 0;rr(c,140,1170+22*im,800,160,40,WHITE);rr(c,150,1090+22*im,240,110,46,CREAM)
        a=lerp(0,-pi/2,q**2);x=lerp(800,840,q);y=lerp(1330,1135,q)+22*im
        if q<1:
            with at(c,x,1330-160*q,1,a):ern(c,0,0,t,.95,L=(-120,-40),R=(120,-40),eyes='closed',mouth='frown',hy=20)
        else:
            rr(c,380,1040+22*im,330,130,60,SH);rr(c,680,1060+22*im,190,90,36,hx('3A3F4F'));rr(c,850,1040+22*im,56,110,24,hx('3A2A2A'))
            with at(c,300,1085+22*im,1,-1.45):head(c,0,0,t,'closed','wavy',**LK)
            limb(c,(500,1080+22*im),(440,1240+22*im),20,34,SH);el(c,440,1245+22*im,25,None,SK)
            for i in range(3):p=((t-1.2)*.6+i/3)%1;text(c,'z',330+p*180,980-p*300,60+p*80,WHITE,8)
    else:
        u=t-s[1];bg(c,hx('3FB8C9'),hx('C9F2F5'));rays(c,540,900,WHITE,t,al=.16);floor(c,hx('22707C'));ern(c,600,G,t,1.15,L=(-110,-50),R=(110,-50),eyes='wide',mouth='line' if u<1.7 else 'o',look=(sin(t*3),-.5),sweat=u>1.2)
        limb(c,(-60,1240),(330,1010),-40,64,hx('8C5BD6'));line(c,[(330,1030),(400,930)],46);el(c,418,902,52,None,hx('4A4F5C'))
        bubble(c,430,440,760,220,(-330,260),'¿Qué lograste hoy?',pop(u,.1),88)
        if u>1.7:
            text(c,'cri... cri...',880,1230,74,INK) if (u*2)%1<.7 else None
            el(c,900,1375,46,22,GRN,8);el(c,945,1362,20,None,GRN,7);line(c,[(880,1372),(850,1335),(835,1392)],9);line(c,[(955,1348),(990,1310)],6)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('F9D65C'),hx('FFF1BD'));dots(c,hx('FBE080'),14);floor(c,hx('C99A22'));ern(c,400,G,t,1.05,eyes='half',mouth='wavy',look=(.8,-.2))
        X=760+20*sin(t*3);line(c,[(X+90,900),(X+190,1080)],62);line(c,[(X+90,900),(X+190,1080)],38,hx('8A4B2A'));el(c,X,790,170,None,(.8,.95,1,.4),24);text(c,'?',X,790,230,RED,10)
        label(c,'DIAGNÓSTICO',540,300,pop(t,.1),116,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('6CC45C'),hx('A9E08F'))
        for x,y in((150,520),(930,480),(120,1300),(960,1330),(540,985)):cloud(c,x,y,.55,hx('3F9A48'))
        for lw,q in((130,INK),(108,hx('E8C98A'))):
            c.new_path();c.save();c.translate(540,985);c.scale(360,385);c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgba(*q);c.set_line_width(lw);c.stroke()
        a0=-pi/2+u*3.4
        for i in range(26):
            a=a0-.25-i*.2
            if a>-pi/2-.1 or u>1.7:el(c,540+(360+(14 if i%2 else -14))*cos(a),985+(385+(14 if i%2 else -14))*sin(a),12,17,hx('8A6A3A'),0)
        x,y=540+360*cos(a0),985+385*sin(a0)
        ern(c,x,y+45,t,.5,flip=1 if sin(a0)<0 else -1,legs='walk',spd=20,lean=.15,L=(-120+60*sin(t*20),-130),R=(120+60*sin(t*20),-140),eyes='wide',mouth='talk',sweat=True)
        label(c,f'VUELTA #{37+int(u*1.2)}',540,205,pop(u,.1),110,RED,WHITE,-.03)
def boat(c,x,y,k,t,r=0,col=RED):
    with at(c,x,y,k,r):poly(c,[(-300,-90),(300,-90),(220,70),(-220,70)],col,13);rr(c,-320,-115,640,44,18,hx('C9935A'),11)
def s6(c,t,s):
    bg(c,hx('8FD8F5'),hx('E3F8FF'));el(c,850,430,95,None,YEL);cloud(c,230+t*12,380,.8,WHITE,8);m=t>=s[1]
    c.new_path();c.rectangle(-20,1080,1140,900);fs(c,hx('3C9BDC'))
    st=.5+.5*sin(t*9);x=640+18*st+(0 if not m else 10*sin(t*9));r=.03*sin(t*4.5)
    ern(c,x,1290,t,.95,legs='none',lean=-.18+.3*st,L=(110+60*st,-150),R=(150+60*st,-120),bL=-20,bR=20,eyes='angry',mouth='talk',look=(.8,0),sweat=True)
    boat(c,x,1240,1,t,r);a=.7*sin(t*9)
    with at(c,x+120,1150,1,a):line(c,[(0,-70),(0,260)],34);line(c,[(0,-70),(0,260)],16,hx('C9935A'));rr(c,-34,230,68,130,26,hx('C9935A'))
    for i in range(5):q=(t*1.6+i/5)%1;el(c,x+170+q*150,1400-160*sin(q*pi)+i*8,14,18,hx('BDE8FF'),6)
    k=ease(t,s[1]-.1,.5) if m else 0
    if k>0:
        o=-420*(1-k);rr(c,o-30,1130,250,60,10,hx('B5713F'));[rr(c,o+20+i*110,1180,44,330,8,hx('8A4B2A')) for i in(0,1)];rr(c,o+140,1020,56,130,14,hx('8A4B2A'));curve(c,(o+168,1070),((o+168+x-300)/2,1090+30*sin(t*9)),(x-295,1150),16,hx('E8C98A'),7)
        label(c,'¡SIGUE AMARRADO!',540,270,pop(t,s[1]+1.1),96,RED,WHITE,-.03)
    for i in range(7):c.new_path();c.arc((i*190+t*60)%1330-120,1450+(i%2)*70,50,1.1*pi,1.9*pi);fs(c,None,10,hx('CBEBFF'))
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('7B3FC4'),hx('E08BE8'));rays(c,540,800,YEL,t,18,.4,.28);floor(c,hx('4A2080'));k=1+.12*ease(t,.4,1.5)
        poly(c,[(430,1080),(650,1080),(840,G),(240,G)],RED);ern(c,540,G-10,t,1.1*k,L=(-60,-120),R=(60,-120),bL=60,bR=-60,eyes='closed',mouth='smile',hy=-10,hr=-.05)
        poly(c,[(445,600),(445,500),(495,560),(540,480),(585,560),(635,500),(635,600)],YEL,11) if 0 else None
        for e in(-1,1):
            for i in range(3):spark(c,540+e*(300+i*60),620+i*170,46*abs(sin(t*6+i)),YEL)
        label(c,'MUY IMPORTANTE',540,290,pop(t,.7),104,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('5C6478'),hx('A8AFBF'));floor(c,hx('3E4454'),1470);sw=.12*sin(t*3)
        with at(c,540,330,1,sw):
            for e in(-1,1):poly(c,[(e*150,-80),(e*60,-80),(-e*10,420),(e*70,420)],[RED,hx('3C8FD9')][e>0],11)
            el(c,0,600,240,None,YEL if u<1.5 else hx('B9A76A'),16);el(c,0,600,190,None,None,9)
            for e in(-1,1):line(c,[(e*35,560),(e*105,560+18)],12);el(c,e*70,600,36,16,hx('8E9AC0'),0)
            c.new_path();c.arc(0,690,40,1.15*pi,1.85*pi);fs(c,None,11);rr(c,-270,890,540,130,18,CREAM);text(c,'CANSANCIO',0,955,96,INK)
        X_(c,540,930,165,pop(u,1.35),72)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('F2743B'),hx('FFD28A'));el(c,540,900,380,None,hx('FFE9A8'),0);rays(c,540,900,WHITE,t,18,.12,.22);poly(c,[(-20,1420),(300,1240),(780,1240),(1100,1420),(1100,1940),(-20,1940)],hx('5A2436'),0)
        poly(c,[(470,860),(610,860),(820+40*sin(t*7),1230),(540,1190),(330+40*sin(t*7+1),1230)],RED);ern(c,540,1290,t,1.15,L=(-92,-20),R=(92,-20),bL=70,bR=-70,eyes='open',mouth='smile',look=(.6,-.5))
        poly(c,[(470,900),(470,900)],None,0) if 0 else None;label(c,'CON PROPÓSITO',540,300,pop(t,.75),120,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('3E8E7E'),hx('A8DCC8'));floor(c,hx('245A50'),1480)
        poly(c,[(90,460),(390,520),(690,460),(990,520),(990,1330),(690,1270),(390,1330),(90,1270)],hx('F7E3B0'),14);[line(c,[(x,a),(x,b)],7,hx('CDB47A')) for x,a,b in((390,525,1325),(690,465,1265))]
        for p in(((150,650),(300,560),(350,700),(220,800)),((720,1010),(900,960),(950,1160),(760,1220)),((440,600),(640,560),(650,740),(480,760))):poly(c,p,hx('9FD08A'),7)
        for i,(x,y) in enumerate(((240,700),(860,640),(300,1100),(560,660))):
            q=max(0,u-.95-i*.07);yy=y+900*q*q*1.4
            if yy<1700:c.new_path();c.arc(x,yy-60,34,pi*.85,pi*2.15);c.line_to(x,yy);c.close_path();fs(c,GREY,8)
        k=pop(u,1.0,.3)
        if k>0:
            c.set_dash([26,20]);line(c,[(170,1210),(360,1000),(520,1090),(700,980)],13,RED);c.set_dash([])
            with at(c,730,960,k*1.0):c.new_path();c.arc(0,-190,110,pi*.85,pi*2.15);c.line_to(0,0);c.close_path();fs(c,RED,14);el(c,0,-190,46,None,WHITE,10)
        label(c,'1. UN SOLO DESTINO',540,270,pop(u,.1),94,GRN,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('FFC48A'),hx('FFEBC8'));rr(c,120,430,840,520,20,hx('8FD3F5'),0);c.save();c.new_path();c.rectangle(120,430,840,520);c.clip();y=950-230*ease(t,.2,2.5);rays(c,540,y,hx('FFF3B0'),t,16,.2,.6);el(c,540,y,120,None,YEL);poly(c,[(100,950),(330,800),(560,950)],GRN);poly(c,[(500,950),(800,770),(1000,950)],hx('4FA85A'));c.restore();rr(c,120,430,840,520,20,None,24,WHITE);rr(c,120,430,840,520,20,None,8)
        floor(c,hx('B5713F'),1230);k=pop(t,1.7)
        if k>0:
            with at(c,540,1180,k,-.04):rr(c,-270,-190,540,380,8,YEL,12);text(c,'HOY:',0,-105,84,INK);text(c,'1 TAREA',0,20,136,RED);line(c,[(-160,110),(160,110)],12,RED)
        label(c,'2. LO IMPORTANTE',540,260,pop(t,.1),100,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('4A5BD4'),hx('B4C0FF'));floor(c,hx('2A3690'),1300);ern(c,330,1330,t,1.0,L=(-60,-120+16*sin(t*20)),R=(70,-120-16*sin(t*20)),bL=50,bR=-50,eyes='open',mouth='smile',look=(0,.7))
        rr(c,60,1110,960,60,14,hx('8A4B2A'));rr(c,220,1050,240,56,8,WHITE,9);[line(c,[(250,1068+i*18),(250+170*cl(u*1.2-i*.3),1068+i*18)],7,hx('3C8FD9')) for i in range(2)]
        j=9*sin(t*50) if (u*1.4)%1<.5 else 0
        with at(c,790+j,900,1):
            rr(c,-70,-90,140,240,20,INK);rr(c,-56,-72,112,200,8,hx('9C8BE0'),0);[el(c,e*24,0,15,19,WHITE,6) for e in(-1,1)];c.new_path();c.arc(0,70,20,1.2*pi,1.8*pi);fs(c,None,7)
        for i in range(6):line(c,[(650+i*56,720),(650+i*56,1100)],20);line(c,[(650+i*56,720),(650+i*56,1100)],9,GREY)
        rr(c,625,680,330,54,20,GREY);rr(c,625,1066,330,46,14,GREY);rr(c,745,1000,90,80,14,YEL)
        tick(c,340,560,80,pop(u,1.35),66);label(c,'ANTES DEL TELÉFONO',540,280,pop(u,.1),90,INK,WHITE,-.02)
def s10(c,t,s):
    bg(c,hx('58B4F0'),hx('DDF4FF'));up=max(0,t-s[1])
    for i in range(4):cloud(c,(i*330+90)%1080,(360+i*330+up*330+t*20)%1700-60,.8,WHITE,8)
    X=540+18*sin(t*2);Y=1000-90*ease(t,s[1]+.3,2.2)+10*sin(t*3)
    for e in(-1,1):line(c,[(X+e*190,Y-190),(X+e*110,Y+130)],9)
    c.new_path();c.move_to(X-110,Y-150);c.curve_to(X-430,Y-420,X-270,Y-690,X,Y-690);c.curve_to(X+270,Y-690,X+430,Y-420,X+110,Y-150);c.close_path();fs(c,RED,14)
    for a,b in((130,260),):c.new_path();c.move_to(X-45,Y-150);c.curve_to(X-170,Y-400,X-120,Y-650,X,Y-690);c.curve_to(X+120,Y-650,X+170,Y-400,X+45,Y-150);c.close_path();fs(c,YEL,10)
    ern(c,X,Y+260,t,.72,L=(-150,-150),R=(150,-190+30*sin(t*8)) if up else(130,-120),bR=30,eyes='open' if not up else 'happy',mouth='line' if not up else 'grin',look=(0,.6));rr(c,X-130,Y+110,260,170,24,hx('B5713F'),13);[line(c,[(X-125,Y+155+i*45),(X+125,Y+155+i*45)],7) for i in range(2)]
    for i,(q,e,a) in enumerate((('CHISMES',-1,.1),('SERIES',1,.65),('REUNIÓN #8',-1,1.2),('"URGENTE"',1,1.7))):
        d=max(0,up-a);x=X+e*(205+d*60);y=Y+(165 if i<2 else 320)+1100*d*d
        if y<1800:
            if d==0:line(c,[(X+e*120,Y+130),(x,y-60)],7)
            with at(c,x,y,1,e*d*1.5):c.new_path();c.move_to(-95,65);c.curve_to(-125,-20,-60,-50,-28,-66);c.line_to(28,-66);c.curve_to(60,-50,125,-20,95,65);c.close_path();fs(c,hx('C9A36A'),10);text(c,q,0,12,46,INK,maxw=170)
    label(c,'3. SUELTA PESO',540,215,pop(t,.1),108,GRN,WHITE,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('2B2A5C'),hx('5D5AA6'));floor(c,hx('1A1940'),1250);el(c,800,930,360,None,(1,.9,.5,.2),0);poly(c,[(690,930),(910,930),(860,760),(740,760)],YEL);line(c,[(800,930),(800,1130)],26);rr(c,700,1120,200,40,16,hx('8A4B2A'))
        rr(c,60,1160,960,60,14,hx('8A4B2A'));ern(c,350,1300,t,.95,L=(-60,-130),R=(48,-228),bR=70,eyes='open',mouth='line',look=(.6,-.7));rr(c,60,1160,960,60,14,hx('8A4B2A'));rr(c,220,1080,300,74,10,WHITE,9);label(c,'4. PREGÚNTATE',540,280,pop(t,.1),112,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('35B58A'));c.new_path();c.rectangle(-20,960,1140,1000);fs(c,hx('E8593C'),14)
        k=pop(u,.0,.25);ern(c,300+230*u,900,t,.68,legs='walk',spd=10,L=(-100,-90),R=(100,-90),eyes='open',mouth='smile',look=(.8,0));line(c,[(0,905),(W,905)],16);[poly(c,[(150+i*300,650),(150+i*300,730),(230+i*300,690)],YEL,8) for i in range(3)] if 0 else None
        label(c,'¿AVANCÉ?',540,280,k,140,WHITE,INK,-.03)
        if u>1.2:
            j=10*sin(t*40);el(c,540+j,1290,170,60,RED);rr(c,370+j,1290,340,170,0,YEL);el(c,540+j,1290,170,55,WHITE)
            for e in(-1,1):a=abs(sin(t*16+(e>0)*1.57));limb(c,(540+e*430,1240),(540+e*220,1190-90*a),0,40,SH);line(c,[(540+e*220,1190-90*a),(540+e*70,1270-60*a)],22);line(c,[(540+e*220,1190-90*a),(540+e*70,1270-60*a)],10,hx('E8C98A'))
            for i,q in enumerate(('¡POM!','¡PAM!')):text(c,q,185+i*710,1400+14*sin(t*20+i*2),92,WHITE,9)
            label(c,'¿O PURO RUIDO?',540,1050,pop(u,1.25),100,INK,WHITE,.02)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('F58AB0'),hx('FFDCE8'));rays(c,540,850,WHITE,t,al=.22);floor(c,hx('B04A75'));shadow(c,540,G,220);ern(c,540,G,t,1.25,L=(80,-190) ,R=(-70,-170),bL=60,bR=60,eyes='angry',mouth='smile',brow=8);label(c,'A PROBAR',540,330,pop(t,.2),150,YEL,INK,-.04)
    else:
        u=t-s[1];bg(c,hx('45AEE8'),hx('CFF0FF'));o=u*260;cloud(c,250-o*.1,640,.7,WHITE,8);cloud(c,900-o*.1,560,.8,WHITE,8);floor(c,GRN,1180);rr(c,-20,1270,1120,170,0,hx('5B606E'))
        for i in range(8):x=(i*200-o*2)%1500-200;rr(c,x,1345,110,18,6,WHITE,0)
        rr(c,60,200,400,400,16,WHITE,12)
        for i in range(6):
            line(c,[(130,255+i*58),(400,255+i*58)],16,hx('9AA3B2'))
            if i%2 and u>.35+i*.12:line(c,[(100,262+i*58),(425,246+i*58)],14,RED)
        ern(c,lerp(250,560,cl(u/2.6)),1400,t,.88,legs='walk',spd=9,L=(-110-40*sin(t*9),-90),R=(110-40*sin(t*9),-90),eyes='happy',mouth='grin')
        x=lerp(1500,880,ease(u,1.2,1.2));line(c,[(x,1330),(x,790)],24);poly(c,[(x,790),(x+190,860),(x,930)],RED,12);label(c,'EL DOBLE',760,400,pop(u,1.75),110,GRN,WHITE,.04) 
def s13(c,t,s):
    bg(c,hx('FFE07A'),hx('FFF5CF'));rays(c,820,420,WHITE,t,16,.15,.5);el(c,820,420,110,None,YEL);floor(c,hx('D49B3A'),1300);rr(c,390,860,60,470,12,hx('8A4B2A')) if 0 else None
    rr(c,170,900,60,470,14,hx('8A4B2A'));rr(c,170,1190,300,50,14,hx('8A4B2A'))
    ern(c,340,1390,t,1.05,legs='sit',L=(-60,-110),R=(130,-235+12*sin(t*4)),bR=60,eyes='happy',mouth='smile',hr=.04*sin(t*3))
    rr(c,430,1130,600,46,14,WHITE);rr(c,700,1170,50,240,10,hx('8A4B2A'));x,y=340+1.05*130,1390-1.05*385+12*sin(t*4);rr(c,x-10,y-55,90,86,14,RED);c.new_path();c.arc(x+84,y-14,22,-pi/2,pi/2);fs(c,None,10)
    el(c,790,1115,150,26,hx('DDE6F0'));el(c,750,1092,84,32,WHITE,8);el(c,750,1082,32,22,YEL,6);poly(c,[(830,1105),(830,1030),(920,1030),(920,1105)],hx('E0A35F'),9)
    for i in range(3):q=(t*.6+i/3)%1;c.new_path();a=x+20+i*16;c.move_to(a,y-70-q*150);c.curve_to(a+24,y-90-q*150,a-24,y-120-q*150,a,y-145-q*150);fs(c,None,9,(.6,.5,.4,1-q))
    for i in range(3):q=(t*.45+i/3)%1;note(c,560+q*330,700-q*230+22*sin(q*9),1.4*min(1,(1-q)*4,q*6),hx('B8701A'))
    label(c,'SENTADO',400,290,pop(t,1.6),140,GRN,WHITE,-.04)
def s14(c,t,s):
    if t<s[1]:
        v=t>=1.75;bg(c,hx('FF8E6B'),hx('FFE1A8'));el(c,800,620,150,None,YEL);c.new_path();c.rectangle(-20,1120,1140,900);fs(c,hx('2F8FC9'));x=440+40*t;y=1250+10*sin(t*3);r=.03*sin(t*2.4)
        with at(c,x,y,1,r):
            line(c,[(-20,-100),(-20,-760)],26);line(c,[(-20,-100),(-20,-760)],12,hx('8A4B2A'));w=.6+.4*ease(t,1.75,.5) if v else .6;c.new_path();c.move_to(0,-740);c.curve_to(330*w,-600,360*w,-330,300*w,-190);c.line_to(0,-190);c.close_path();fs(c,WHITE,13);text(c,'↑',0,0,1) if 0 else None
            with at(c,120*w,-380,w):poly(c,[(-60,30),(10,30),(10,70),(90,0),(10,-70),(10,-30),(-60,-30)],RED,9)
            ern(c,-170,-60,t,.66,legs='none',R=(120,-170),bR=20,eyes='open' if v else 'half',mouth='grin' if v else 'line',look=(.9,-.2))
        boat(c,x,y,1.15,t,r,hx('8C5BD6'))
        for i in range(8):c.new_path();c.arc((i*180-t*(260 if v else 90))%1330-120,1390+(i%2)*80,52,1.1*pi,1.9*pi);fs(c,None,10,hx('CBEBFF'))
        label(c,'MÁS PRISA',330,240,pop(t,.35),92,GREY,WHITE,-.03);label(c,'MÁS DIRECCIÓN',640,390,pop(t,1.9),104,GRN,WHITE,.02)
        if t>1.05:line(c,[(80,262),(80+500*ease(t,1.05,.25),222)],20,RED)
    else:
        u=t-s[1];bg(c,hx('27346E'),hx('6E7FD8'));rays(c,540,930,WHITE,t,al=.1);k=pop(u,.05)
        with at(c,540,960,k):
            el(c,0,0,390,None,YEL,18);el(c,0,0,325,None,CREAM,12);[text(c,q,a,b,96,INK) for q,a,b in(('N',0,-245),('S',0,245),('E',245,0),('O',-245,0))]
            c.save();c.rotate(1.1*sin(t*2.6)*max(.25,1-u*.3)+.2);poly(c,[(-46,0),(0,-215),(46,0)],RED,11);poly(c,[(-46,0),(0,215),(46,0)],hx('B8C0D0'),11);c.restore();el(c,0,0,34,None,YEL,10)
        label(c,'¿Y TÚ?',540,300,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04);label(c,'¿HACIA DÓNDE VAS?',540,1440,pop(u,.7),84,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
