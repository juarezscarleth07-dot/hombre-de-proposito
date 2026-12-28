from kit import *
from esc import floor,G,front
KEY=set('ladrón dinero alegría martín feliz teléfono playa carro maratón calcetín mojado trampa foto detrás debe llora ensayo escena absurda distinta distinto limpia pantalla silénciala envidia pregunta aprender contigo año atrás subido vida miraba jardín verde plástico comparando'.split())
SH=hx('7A6BE8');HR=hx('3A2418');SK=hx('CF9263');GR=hx('6FBF4B')
def mar(c,x,y,t,k=1,**h):
    h={**dict(shirt=SH,tie=False,skin=SK,hair=HR,style='curly',pants=hx('33405E')),**h};guy(c,x,y,t,k,**h)
def mh(c,x,y,t,e,m,k=1,r=0,look=(0,0),**h):head(c,x,y,t,e,m,look,k,r,skin=SK,hair=HR,style='curly',**h)
def thief(c,x,y,t,k=1,run=False,**h):
    for_=dict(shirt=hx('2A2733'),tie=False,skin=SKIN,hair=INK,style='flat',pants=hx('2A2733'),eyes='open',mouth='smile');for_.update(h)
    guy(c,x,y,t,k,legs='walk' if run else 'stand',spd=16,**for_)
def mask(c,x,y,k):
    with at(c,x,y,k):
        rr(c,-126,-58,252,82,34,INK,0)
        for e in(-1,1):el(c,e*48,-18,34,28,WHITE,0);el(c,e*48+12,-16,11,None,INK,0)
def joy(c,x,y,r,t):
    for i in range(12):a=i*pi/6+t;line(c,[(x+r*1.15*cos(a),y+r*1.15*sin(a)),(x+r*1.4*cos(a),y+r*1.4*sin(a))],12,YEL)
    el(c,x,y,r,None,YEL,11)
    for e in(-1,1):el(c,x+e*r*.35,y-r*.2,r*.1,r*.16,INK,0)
    c.new_path();c.arc(x,y+r*.05,r*.5,.1*pi,.9*pi);fs(c,None,10)
def palm(c,x,y,k,t):
    with at(c,x,y,k,.02*sin(t*2)):
        curve(c,(0,0),(-40,-200),(40,-400),34,hx('B5713F'),INK if 0 else 9) if 0 else limb(c,(0,0),(40,-400),40,34,hx('B5713F'))
        for i in range(6):
            a=-pi+.15+i*.56;x1,y1=40+210*cos(a),-400+150*sin(a)+50;c.new_path();c.move_to(40,-400);c.curve_to(40+90*cos(a),-480+60*sin(a),x1,y1-60,x1,y1);c.curve_to(x1-30,y1-20,40+60*cos(a),-390,40,-400);c.close_path();fs(c,GRN,8)
def s1(c,t,s):
    if t<s[1]:
        bg(c,hx('4A6FA5'),hx('2F4A73'))
        for i in range(14):line(c,[(i*90-40,0),(i*90-40,H)],3,(1,1,1,.07))
        u=ease(t,.35,.5);y=lerp(1250,860,u)
        phone(c,540,y+60,430,900,1,0,hx('BDEBFA'),lambda:(head(c,0,-170,t,'open','smile',k=1.15,style='flat',hair=INK),mask(c,0,-170,1.15)))
        c.new_path();c.move_to(150,1020);c.curve_to(300,1110,780,1110,930,1020);c.line_to(930,1450);c.line_to(540,1560);c.line_to(150,1450);c.close_path();fs(c,hx('3D5F94'),14);c.set_dash([26,18]);c.new_path();c.move_to(185,1070);c.curve_to(320,1145,760,1145,895,1070);c.line_to(895,1425);c.line_to(540,1520);c.line_to(185,1425);c.close_path();fs(c,None,8,ORG);c.set_dash([])
    elif t<s[2]:
        u=t-s[1];bg(c,hx('3DB88B'),hx('C5F2DD'));rays(c,540,900,WHITE,t,al=.16);floor(c,hx('1E7A58'))
        rr(c,250,860,560,390,40,hx('8A4B2A'),14);[rr(c,300+i*30,790-i*22,440,120,10,hx('8FD17A'),8) for i in(2,1,0)];rr(c,250,900,560,350,40,hx('A55F38'),14);rr(c,650,1020,190,110,30,hx('8A4B2A'),11);el(c,710,1075,22,None,YEL,8);tick(c,430,1080,60,pop(u,.35),50);label(c,'TU DINERO: OK',540,620,pop(u,.1),96,WHITE,INK,-.02)
    else:
        u=t-s[2];bg(c,hx('5B2A86'),hx('B14FA0'));rays(c,540,900,WHITE,t,al=.08);floor(c,hx('35174F'));x=300+300*u
        joy(c,x-20,690+14*sin(t*16),120,t*2);thief(c,x,G,t,.95,True,L=(-120,-420),R=(80,-420),bL=-30,bR=30,lean=.14)
        with at(c,x,G-.95*160-abs(sin(t*16))*11,.95,.14):mask(c,0,-318,1)
        for i in range(3):cloud(c,x-240-i*90,G-20,.22-.04*i,WHITE,8)
    title(c,'EL LADRÓN DE','TU ALEGRÍA',100,120) if t<s[2] else label(c,'EL LADRÓN DE',540,215,1,100,INK,WHITE,-.03)
    if t>=s[2]:label(c,'TU ALEGRÍA',540,365,1,120,YEL,INK,.02)
def s2(c,t,s):
    q=ease(t,s[1]+.55,.5);mx=lambda a,b:tuple(lerp(p,r,q) for p,r in zip(hx(a),hx(b)))
    bg(c,mx('6CCBF5','6B7280'),mx('DDF6FF','A5ABB5'))
    if q<.9:rays(c,860,420,hx('FFF3B0'),t,16,.2,.5*(1-q))
    el(c,860,420,100,None,mx('FFC928','8E939C'));cloud(c,230+t*15,480,.8,WHITE if q<.5 else hx('8A909B'),8);floor(c,mx('6CC45C','5F6670'),1200)
    rr(c,170,1330,740,120,20,mx('E8413C','7A6068'))
    for i in range(6):rr(c,190+i*122,1345,55,40,4,WHITE if q<.5 else hx('B0B0B8'),0)
    if t<s[1]:
        mar(c,540,G,t,1.15,L=(-130,-60),R=(170,-250),bR=50,eyes='happy',mouth='grin',hr=.05*sin(t*5));x,y=540+1.15*170,G-1.15*400;poly(c,[(x-42,y-20),(x+42,y-20),(x,y+110)],hx('E0A35F'));el(c,x,y-55,56,None,hx('F9A8C9'));el(c,x,y-120,42,None,hx('9AE0C5'));label(c,'MARTÍN',400,280,pop(t,.2),140,SH,WHITE,-.04)
    else:
        mar(c,540,G,t,1.15,L=(-60,-120),R=(60,-120),bL=40,bR=-40,eyes='happy' if q<.3 else 'half',mouth='grin' if q<.3 else 'frown',look=(0,.8));rr(c,475,980,130,210,18,INK);rr(c,488,996,104,176,8,hx('BDF4FF'),0)
        if q>.1:cloud(c,540,430,1.0*q,hx('5D6678'))
def s3(c,t,s):
    i=0 if t<s[1] else 1 if t<s[2] else 2;u=t-[0,s[1],s[2]][i];bg(c,hx('F06CA8'),hx('F9A66C'));dots(c,hx('F58CBB'),12);floor(c,hx('B53F78'),1480)
    x=540+(1-ease(u,0,.25))*900*(1 if i else 0)
    with at(c,x,840,1,[-.03,.03,-.02][i]):
        rr(c,-430,-590,860,1180,30,WHITE,14);el(c,-350,-515,40,None,[ORG,TEAL,RED][i],8);text(c,['@vida_de_playa','@mi_carrazo','@5am_club'][i],-290,-515,60,INK,al=0)
        c.save();c.new_path();c.rectangle(-390,-440,780,850);c.clip()
        if i==0:
            c.new_path();c.rectangle(-390,-440,780,850);fs(c,hx('7ED3F7'),0);el(c,210,-300,70,None,YEL,9);c.new_path();c.rectangle(-420,0,840,170);fs(c,hx('2F9ED8'),9);c.new_path();c.rectangle(-420,140,840,300);fs(c,hx('F7D99B'),9);palm(c,-280,250,1.2,t)
            line(c,[(-120,350),(250,350)],30);line(c,[(-120,340),(-190,190)],30);limb(c,(-60,300),(200,310),0,44,SKIN);rr(c,-110,230,170,90,40,RED)
            head(c,-120,165,t,'happy','grin',k=.75,r=-.25,style='cap',hair=INK);rr(c,-185,125,60,42,14,INK,5);rr(c,-112,107,60,42,14,INK,5);poly(c,[(180,190),(270,190),(240,285),(210,285)],ORG,8);line(c,[(235,190),(262,130)],8)
        elif i==1:
            c.new_path();c.rectangle(-390,-440,780,850);fs(c,hx('343A6B'),0);rays(c,0,50,hx('FFE98A'),t,14,.4,.25);c.new_path();c.rectangle(-420,240,840,300);fs(c,hx('20244A'),9)
            car(c,-10,320,RED,t,1.05);guy(c,240,350,t,.62,L=(-120,-250),R=(120,-60),eyes='happy',mouth='grin',shirt=WHITE,tie=False,hair=hx('D9A441'));[spark(c,-250+j*150,-60+(j%2)*90,40*abs(sin(t*6+j)),WHITE) for j in range(4)]
        else:
            c.new_path();c.rectangle(-390,-440,780,850);fs(c,hx('1D2450'),0);el(c,220,-300,60,None,hx('FFF1B8'),8);[spark(c,-340+j*85,-380+(j*97)%260,10,WHITE,0) for j in range(9)];c.new_path();c.rectangle(-420,240,840,300);fs(c,hx('4A5080'),9)
            guy(c,-20,330,t,.95,legs='walk',spd=14,L=(-110+60*sin(t*14),-140),R=(110+60*sin(t*14),-140),eyes='happy',mouth='grin',shirt=hx('B8F24A'),tie=False,style='long',hair=hx('6B2E1F'),skin=hx('F2C6A0'),lean=.12);rr(c,130,-190,220,100,14,INK,8);text(c,'5:00',240,-140,84,hx('FF6B5E'))
        c.restore();rr(c,-390,-440,780,850,6,None,10)
        k=1+.18*max(0,sin(u*9))
        with at(c,-330,490,k):c.new_path();c.move_to(0,45);c.curve_to(-85,-15,-45,-70,0,-28);c.curve_to(45,-70,85,-15,0,45);c.close_path();fs(c,RED,9)
        text(c,f'{[9800,24500,71300][i]+int(u*400):,}'.replace(',','.')+' me gusta',-250,490,60,INK,al=0)
def s4(c,t,s):
    bg(c,hx('7D8CA3'),hx('B9C4D2'));cloud(c,220+t*10,300,1.1,hx('6B7688'));cloud(c,860-t*8,260,.9,hx('6B7688'));floor(c,hx('5B6675'),1440)
    for i in range(20):q=(t*1.8+i*.37)%1;x=(i*197)%1080;line(c,[(x,420+q*980),(x-8,465+q*980)],7,hx('5CA0DB'))
    curve(c,(-20,480),(540,560),(1100,480),12,INK);k=pop(t,.15)
    with at(c,520,530,k*1.0,.07*sin(t*2.5)):
        c.new_path();c.move_to(-165,0);c.line_to(165,0);c.line_to(165,470);c.curve_to(200,560,420,540,420,690);c.curve_to(410,790,250,790,120,770);c.curve_to(-90,760,-165,700,-165,480);c.close_path();fs(c,hx('8FA7E8'),14)
        for i in range(2):c.new_path();c.rectangle(-158,110+0*i,316,0);fs(c,None,0)
        rr(c,-175,-15,350,95,16,WHITE,14);rr(c,-20,-70,40,100,10,hx('C9935A'),9)
        for e in(-1,1):
            el(c,e*68,270,48,56,WHITE,10);el(c,e*68,290,16,None,INK,0);line(c,[(e*28,195),(e*120,225)],15)
            q=(t*.9+(e>0)*.5)%1;c.new_path();yy=330+q*170;c.move_to(e*85,yy-24);c.curve_to(e*85+26,yy+14,e*85-26,yy+14,e*85,yy-24);fs(c,hx('6EC8F5'),7)
        c.new_path();c.arc(0,440,48,1.15*pi,1.85*pi);fs(c,None,13)
        for i in range(5):q=(t*1.4+i*.2)%1;el(c,-90+i*105,775+q*150,10,16,hx('6EC8F5'),6)
    label(c,'SU VIDA, SEGÚN ÉL',540,260,pop(t,1.1),96,INK,WHITE,-.03)
def s5(c,t,s):
    u=t-s[1]
    if t<s[1]:
        bg(c,hx('E8413C'),hx('8E1F3A'));rays(c,540,850,YEL,t,16,.5,.2);floor(c,hx('5E1226'));shadow(c,540,G,300);k=pop(t,.15)
        with at(c,540,1130,k):
            el(c,0,110,330,80,GREY,14);el(c,0,95,270,58,hx('343A4C'),10)
            a=-.95+.12*sin(t*14)
            c.new_path();c.move_to(-300,90);c.curve_to(-300,-260,300,-260,300,90);fs(c,None,46);c.new_path();c.move_to(-300,90);c.curve_to(-300,-260,300,-260,300,90);fs(c,None,26,GREY)
            for i in range(9):x=-260+i*65;poly(c,[(x-22,105),(x,30),(x+22,105)],WHITE,7)
            rr(c,-85,20,170,110,16,INK);[line(c,[(-60,50+i*28),(60,50+i*28)],8,hx('BDEBFA')) for i in range(3)]
        label(c,'¡TRAMPA!',540,560,pop(t,.55)*(1+.03*sin(t*20)),190,YEL,INK,-.05)
    else:
        q=ease(u,1.15,.55);bg(c,hx('7ED3F7'),hx('E3F8FF'));floor(c,GR,1240)
        ox=-290*q
        # detrás
        if q>0:
            X=1150-600*q+0
            for i,(a,b,w,col) in enumerate(((150,1330,'DEUDAS',hx('4A4F5C')),(400,1380,'ESTRÉS',hx('5E6472')),(330,1130,'PLEITOS',hx('6B5B7A')))):
                c.new_path();c.move_to(X+a-110,b+50);c.curve_to(X+a-140,b-110,X+a-30,b-130,X+a,b-160);c.curve_to(X+a+30,b-130,X+a+140,b-110,X+a+110,b+50);c.close_path();fs(c,col);text(c,w,X+a,b-15,54,WHITE,7,maxw=200)
            for i in range(3):p=t*3+i*2;el(c,X+320+130*cos(p),960+50*sin(p*1.7),8,None,INK,0)
        if q>.5:
            with at(c,540+ox,1330,max(.05,(q-.5)*1.0),0,1):
                WD=hx('C9935A');rr(c,-360,-560,720,560,4,WD,12);poly(c,[(-420,-540),(0,-860),(420,-540)],hx('B57A45'),12)
                for i in range(1,6):line(c,[(-355,-560+i*93),(355,-560+i*93)],7)
            label(c,'PURO CARTÓN',540+ox,900,pop(u,1.75),54,WHITE,INK,-.05)
            for i in range(2):p=[(400,800+i*200),(590-i*70,1340)];line(c,p,42);line(c,p,22,hx('E0B07A'))
        else:
          with at(c,540+ox,1330,1,0):
            c.save();c.scale(max(.05,1-1.9*q),1);rr(c,-360,-560,720,560,8,hx('FFE3EE'),12);poly(c,[(-420,-540),(0,-860),(420,-540)],hx('E86AA0'),12);rr(c,-80,-230,160,230,70,hx('8C5BD6'))
            for e in(-1,1):rr(c,e*220-75,-430,150,150,14,hx('BDEBFA'));line(c,[(e*220,-430),(e*220,-280)],9)
            for i in range(6):x=-310+i*124;line(c,[(x,0),(x,-60)],9,GRN) if abs(x)>90 else None;el(c,x,-75,26,None,[YEL,RED,ORG][i%3],7) if abs(x)>90 else None
            c.restore()
        if q<1:
            z=20;[line(c,[(x,y+dy*110),(x,y),(x+dx*110,y)],z,WHITE) for x,y,dx,dy in((90,400,1,1),(990,400,-1,1),(90,1420,1,-1),(990,1420,-1,-1))]
        label(c,'LA FOTO' if q<.3 else 'LO DE ATRÁS',540,270,pop(u,.05) if q<.3 else pop(u,1.3),130,WHITE if q<.3 else RED,INK if q<.3 else WHITE,-.03)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('FFB85C'),hx('FFE7A8'));el(c,860,400,100,None,YEL);c.new_path();c.rectangle(-20,1000,1140,260);fs(c,hx('2F9ED8'));floor(c,hx('F2D08F'),1230);palm(c,110,1330,1.15,t)
        L=cl((t-1.2)/1.2);
        guy(c,360,G,t,1.0,L=(-120,-60),R=(150,-230),bR=30,shirt=RED,tie=False,style='cap',hair=INK,eyes='happy' if t<1.1 else 'wide',mouth='grin' if t<1.1 else 'wavy',look=(.9,0),sweat=t>1.1)
        if t>.9:receipt(c,560,480,420,lerp(120,820,L),[(f'Cuota {i}','$$') for i in range(1,8)],50,'VIAJE',('FALTAN','35'))
        label(c,'36 CUOTAS',540,280,pop(t,2.0),130,RED,WHITE,-.04)
    else:
        u=t-s[1];bg(c,hx('39406E'),hx('6C76B5'));[line(c,[(x,(t*900+x*7)%1900-100),(x-10,(t*900+x*7)%1900-30)],7,hx('9FC6F0')) for x in range(20,1080,75)];floor(c,hx('23284A'),1330)
        with at(c,540,1420,1.55,.008*sin(t*30)):
            for e in(-1,1):rr(c,e*215-50,-70,100,120,24,hx('2A2733'))
            c.new_path();c.move_to(-240,-230);c.line_to(-175,-500);c.curve_to(-160,-545,160,-545,175,-500);c.line_to(240,-230);c.close_path();fs(c,RED);P=[(-195,-235),(-145,-490),(145,-490),(195,-235)];poly(c,P,hx('CDEBFA'),8)
            c.save();c.new_path();[c.line_to(*p) for p in P];c.close_path();c.clip();head(c,0,-325,t,'closed','talk',k=.8,r=.06*sin(t*10),hair=hx('D9A441'))
            for e in(-1,1):
                for i in range(3):q=(t*1.8+i/3)%1;el(c,e*(48+q*60),-330+q*80,10,14,hx('6EC8F5'),5)
            c.restore();poly(c,P,None,9);rr(c,-285,-245,570,215,60,RED)
            for e in(-1,1):el(c,e*205,-150,44,None,hx('FFF3B0'))
            rr(c,-110,-170,220,70,20,hx('3A3F4F'));rr(c,-300,-65,600,58,24,hx('D5DAE3'))
        bubble(c,540,430,520,160,(30,140),'¡Buaaaa!',pop(u,.7),110);label(c,'CARRO NUEVO',540,255,pop(u,.1),96,YEL,INK,-.03)
def s7(c,t,s):
    bg(c,hx('4C5470'),hx('767F9C'));m=1.75
    c.save();c.new_path();c.rectangle(0,0,540,H);c.clip();floor(c,hx('8A6A4A'),1330);line(c,[(270,0),(270,430)],7);el(c,270,460,34,42,YEL);[rr(c,40+i*90,1290-i*14,80,30,4,WHITE,7) for i in range(4)]
    mar(c,270,G,t,.95,L=(-110,-60),R=(90,-200),bR=40,shirt=hx('B8C4D8'),pants=hx('B8C4D8'),eyes='half',mouth='talk',hr=.08*sin(t*5));rr(c,300,1090,120,150,6,WHITE,8);[line(c,[(320,1120+i*28),(400,1120+i*28)],6,GREY) for i in range(4)];c.restore()
    for i in range(9):c.new_path();c.rectangle(540+i*62,-20,62,1960);fs(c,RED if i%2 else hx('C9302C'),8)
    line(c,[(540,0),(540,H)],20);label(c,'?',810,850,1+.05*sin(t*6),200,YEL,INK,0)
    k=ease(t,m-.35,.4);x0=540+540*(1-k)
    if k>0:
        c.save();c.new_path();c.rectangle(x0,0,W,H);c.clip();c.set_source_rgb(*hx('3A1030'));c.paint();poly(c,[(760,100),(860,100),(1060,1420),(560,1420)],(1,.95,.6,.4),0);floor(c,hx('B5713F'),1330)
        guy(c,810,G,t,.95,L=(-150,-330),R=(150,-330),bL=-40,bR=40,shirt=YEL,tie=False,style='tuft',hair=hx('D9A441'),eyes='happy',mouth='grin')
        for i in range(14):q=(t*.8+i*.13)%1;rr(c,560+i*37,300+q*1000,20,20,3,[RED,YEL,TEAL,WHITE][i%4],4)
        for x in(540,970):
            for i in range(3):c.new_path();c.move_to(x+i*42-10,-20);c.curve_to(x+i*42+30,600,x+i*42-20,1000,x+i*42+5,1380);c.line_to(x+i*42+50,1380);c.line_to(x+i*42+45,-20);c.close_path();fs(c,RED,8)
        c.restore();line(c,[(x0,0),(x0,H)],20)
    label(c,'TU ENSAYO',275 if k>.0 else 275,280,pop(t,.75),78,INK,WHITE,-.03);label(c,'SU MEJOR ESCENA',805,400,pop(t,m+.15),54,YEL,INK,.03)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('5CC1EE'),hx('D9F4FF'));cloud(c,200,330,.8,WHITE,8);cloud(c,880,420,.6,WHITE,8);floor(c,hx('D9643C'),760)
        for i in range(4):line(c,[(0,970+i*200),(W,970+i*200)],10,WHITE)
        for i,(o,sp) in enumerate(((0,110),(.4,170),(.9,90))):
            y=955+i*200;x=[150,560,200][i]+max(0,t-o)*sp
            if i==0:mar(c,x,y,t,.46,legs='walk',spd=10,L=(-90,-110),R=(90,-110),eyes='wide',mouth='talk',look=(.8,.4),sweat=True)
            elif i==1:guy(c,x,y,t,.46,legs='walk',spd=15,L=(-100,-120),R=(100,-120),shirt=WHITE,pants=WHITE,tie=False,eyes='happy',mouth='smile',style='flat',hair=INK);el(c,x,y-.46*468-6,86,None,(.75,.92,1,.4),10);rr(c,x-82,y-160,28,70,8,GREY,7)
            else:el(c,x,y-60,95,62,GR);[el(c,x+e*30,y-70,20,15,hx('4B8F35'),6) for e in(-1,0,1)];el(c,x+115,y-80,34,None,hx('A5D977'),9);el(c,x+124,y-88,7,None,INK,0);[el(c,x+e*55,y-8,22,16,hx('A5D977'),8) for e in(-1,1)]
        label(c,'CARRERA ABSURDA',540,250,pop(t,.7),104,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FFCB69'),hx('FFF0C2'));rays(c,540,900,WHITE,t,al=.25);floor(c,hx('B8812B'))
        for i in range(3):clock(c,210+i*330,390,115*max(.01,pop(u,.2+i*.2)),1.2+i*1.7,.5+i*2.1+t*.6,WHITE,[RED,TEAL,SH][i])
        rr(c,515,640,50,760,10,hx('8A4B2A'))
        for i,(q,col,e) in enumerate((('LA LUNA',SH,1),('LA PLAYA',TEAL,-1),('TU META',RED,1),('LA SIESTA',ORG,-1))):
            k=pop(u,1.75+i*.3)
            if k>0:
                with at(c,540,730+i*150,k,.04*e+.01*sin(t*4+i)):
                    p=[(-190,-58),(230,-58),(310,0),(230,58),(-190,58)];poly(c,[(a*e,b) for a,b in p],col);text(c,q,20*e,0,82,WHITE,maxw=370)
        mar(c,170,G,t,.72,L=(-90,-50),R=(48,-228),bR=70,eyes='open',mouth='line',look=(.9,-.4))
def s9(c,t,s):
    bg(c,hx('4FB3E8'),hx('CDEEFF'));dots(c,hx('6CC2EE'),12);floor(c,hx('2874A6'),1470);u=t-s[1]
    if t<s[1]:
        q=cl((t-1.2)/1.6)
        def f():
            c.set_source_rgb(*hx('E9FBFF'));c.paint();y0=-560
            for i in range(9):
                a,b=-250+(i*173)%520,-460+(i*241)%950
                if b>y0+1120*q:el(c,a,b,70,46,hx('8A7A4A'),8);el(c,a+40,b+30,30,None,hx('6E6038'),0)
            for i in range(4):
                a,b=-190+i*130,-400+i*220
                if b<y0+1120*q-80:spark(c,a,b,46*abs(sin(t*5+i)),YEL)
        phone(c,540,870,660,1160,1,0,WHITE,f);y=310+1090*q;x=540+190*sin(t*11)*(1 if q<1 else 0);limb(c,(x+260,y+420),(x,y+70),0,42,hx('8A4B2A'));rr(c,x-190,y-25,380,64,14,YEL,11);rr(c,x-205,y+28,410,26,8,INK,6);el(c,x+170,y+300,46,None,SK)
        label(c,'1. LIMPIA',400,250,pop(t,.7),124,GRN,WHITE,-.04)
    else:
        m=u>1.75
        guy(c,330,G+20,t,1.05,L=(-190,-330+20*sin(t*12)),R=(150,-300) if not m else(120,-60),bL=-40,shirt=hx('E86AA0'),tie=False,hair=hx('D9A441'),eyes='happy' if not m else 'wide',mouth='talk' if not m else 'tape')
        for i in range(3):
            if not m:q=(t*2+i/3)%1;c.new_path();c.arc(420,920,120+q*330,-.45,.35);fs(c,None,18,(1,1,1,1-q))
        if not m:bubble(c,620,520,620,150,(-150,150),'¡Mi vida es PERFECTA!',pop(u,.2),62)
        with at(c,820,1130,pop(u,.6)*(.9 if 1.7<u<1.85 else 1)):
            el(c,0,0,160,None,RED if m else GREY,14);poly(c,[(-90,-35),(-40,-35),(20,-85),(20,85),(-40,35),(-90,35)],WHITE,9)
            if m:X_(c,75,0,34,1,32)
            else:[(c.new_path(),c.arc(30,0,35+i*35,-.7,.7),fs(c,None,13,WHITE)) for i in range(2)]
        label(c,'SILENCIAR',780,1350,pop(u,.8),84,INK,WHITE,-.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('27452F'),hx('5E9E4F'));floor(c,hx('17301F'));q=ease(t,1.3,.3);rays(c,540,900,hx('C8F26B'),t,al=.12)
        if q<1:
            with at(c,540,G,(1-q)*1.25*(1+.03*sin(t*9))):
                c.new_path();c.move_to(-260,0);c.curve_to(-300,-300,-160,-560,0,-560);c.curve_to(160,-560,300,-300,260,0);c.close_path();fs(c,hx('7CC142'),14)
                for e in(-1,1):limb(c,(e*230,-230),(e*330,-90+30*sin(t*6)),30*e,50,hx('7CC142'));curve(c,(e*60,-545),(e*120,-650),(e*170,-610),20,hx('7CC142'),8);el(c,e*85,-370,58,48,YEL,10);el(c,e*85+20*sin(t*3),-370,9,34,INK,0);line(c,[(e*30,-440),(e*150,-410-20)],18)
                c.new_path();c.arc(0,-200,90,1.1*pi,1.9*pi);fs(c,None,13);text(c,'ENVIDIA',0,-80,110,WHITE,9)
        if t>1.35:
            k=pop(t,1.4);rays(c,540,850,YEL,t,16,.6,.35)
            with at(c,540,840,k*1.25,.04*sin(t*5)):
                el(c,0,-30,190,200,YEL,14);rr(c,-85,140,170,130,24,GREY,12);[line(c,[(-80,180+i*38),(80,175+i*38)],9) for i in range(2)];text(c,'?',0,-30,270,INK)
        label(c,'2. CAMBIA',540,260,pop(t,.1),124,GRN,WHITE,-.04)
    else:
        u=t-s[1];bg(c,hx('F6A6C1'),hx('FFE3EC'));dots(c,hx('F9B9CE'),12);floor(c,hx('C2577F'),1480)
        with at(c,560,790,pop(u,0),-.03):
            rr(c,-390,-420,800,960,24,CREAM,14);[rr(c,-420,-360+i*100,70,26,12,GREY,7) for i in range(9)];[line(c,[(-300,-170+i*120),(370,-170+i*120)],5,hx('9CC5E8')) for i in range(6)]
            for i,(q,col) in enumerate((('¿Qué puedo',INK),('APRENDER',RED),('de esta persona?',INK))):
                full=q;n=int(cl((u-.15-i*.4)/.4)*len(full));text(c,full[:n],-300,-260+i*135,[100,124,84][i],col,al=0)
            for i,q in enumerate(('su constancia','su orden')):
                if u>1.35+i*.25:tick(c,-255,150+i*125,22,1,22);text(c,q,-200,150+i*125,76,hx('2F6FB0'),al=0)
        px=330+ (u*600)%500;limb(c,(px+250,1500),(px,1210+20*sin(t*20)),30,70,SH);el(c,px,1205+20*sin(t*20),54,None,SK);line(c,[(px-20,1190+20*sin(t*20)),(px-80,1100+20*sin(t*20))],26,YEL)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('4657C9'),hx('A9B7FF'));rays(c,540,800,WHITE,t,al=.14);floor(c,hx('2A3690'))
        rr(c,390,1080,300,310,10,YEL,14);rr(c,110,1190,280,200,10,GREY,14);rr(c,690,1230,280,160,10,ORG,14);text(c,'1',540,1230,200,INK)
        mar(c,540,1080,t,.92,L=(-150,-300),R=(150,-300),bL=-40,bR=40,eyes='open',mouth='line' if t<1.4 else 'smile',look=(sin(t*4),0))
        for x,y in((250,1190),(830,1230)):text(c,'?',x,y-90,170,WHITE,12)
        label(c,'3. SOLO UNO',540,260,pop(t,.2),124,GRN,WHITE,-.04)
    else:
        u=t-s[1];bg(c,hx('8E5BD0'),hx('E3CCFF'));dots(c,hx('A273DB'),12);floor(c,hx('5A3394'))
        rr(c,560,480,420,900,200,hx('C9935A'),14);rr(c,600,520,340,820,170,hx('CFF0FA'),10);c.save();rr(c,600,520,340,820,170,None,0);c.new_path();c.rectangle(605,540,330,795);c.clip();mar(c,770,1350,t,.62,flip=-1,L=(-90,-50),R=(140,-300 if u>.7 else -60),bR=30,shirt=hx('9FB0C8'),eyes='half' if u<.7 else 'open',mouth='line' if u<.7 else 'smile',look=(.8,-.3));c.restore();line(c,[(640,760),(720,620)],14,WHITE)
        mar(c,290,G+20,t,1.08,L=(-120,-60),R=(150,-330 if u>.6 else -60),bR=30,eyes='open',mouth='smile',look=(.9,0));label(c,'HACE 1 AÑO',770,1395,pop(u,.25),62,INK,WHITE,-.03);label(c,'HOY',280,400,pop(u,.05),110,YEL,INK,-.04)
def s12(c,t,s):
    bg(c,hx('FF9A76'),hx('FFE3B3'));el(c,230,520,120,None,YEL);q=ease(t,s[1]-.3,.9)
    with at(c,540+(-20)*q,960+20*q,lerp(1.25,1.0,q)):
        with at(c,-540,-820):
            poly(c,[(-100,1500),(340,900),(560,1500)],hx('B58AD6'));poly(c,[(80,1520),(760,560),(1300,1520)],hx('7C5BB8'),14);poly(c,[(640,730),(760,560),(860,730),(800,700),(755,745),(705,700)],WHITE)
            P=[(170,1440),(520,1380),(330,1230),(620,1150),(500,1000),(700,930),(650,800)]
            c.set_dash([30,22]);line(c,P,16,YEL);c.set_dash([])
            for i,(x,y,w) in enumerate(((330,1230,'TE CAÍSTE'),(620,1150,'SEGUISTE'),(500,1000,'APRENDISTE'))):
                k=pop(t,s[1]+.2+i*.4)
                if k>0:
                    with at(c,x,y,k):line(c,[(0,0),(0,-105)],11);rr(c,-6,-140,230,72,8,[RED,ORG,GRN][i],8);text(c,w,109,-104,46,WHITE,maxw=205)
            f=1 if t<.9 else -1
            mar(c,750,600,t,.5,flip=f,L=(-120,-60),R=(110,-330 if t>s[1]+.3 else -60),bR=30,eyes='open' if t<s[1] else 'wide',mouth='line' if t<s[1] else 'grin',look=(.8,.5))
    floor(c,hx('5B3F8F'),1500);label(c,'MIRA ATRÁS' if t<s[1] else 'TODO ESO YA LO SUBISTE',340 if t<s[1] else 540,225,pop(t,.9) if t<s[1] else pop(t,s[1]+1.0),96 if t<s[1] else 80,INK,WHITE,-.03)
def s13(c,t,s):
    q=ease(t,s[1]+.1,.6);bg(c,hx('8FD3F0'),hx('EAF9FF'));floor(c,GR,1230)
    for x in range(560,1200,95):poly(c,[(x-34,1240),(x-34,960),(x,915),(x+34,960),(x+34,1240)],hx('D9A46A'),8)
    rr(c,760,560,420,360,8,hx('F2C6A0'));poly(c,[(720,570),(950,400),(1180,570)],RED)
    mar(c,410,G+20,t,1.1,L=(-110,-50) if q<.5 else(-160,-90),R=(110,-280) if q<.5 else(-60,-100),bR=60 if q<.5 else 20,eyes='open' if q<.5 else 'happy',mouth='line' if q<.5 else 'grin',look=(.9,0),hr=0 if q<.5 else -.1)
    if q<.5:
        y=G+20-1.1*(150+318)-20
        with at(c,470,y,1):[rr(c,20+0*e,-46+e*48,150,54,20,hx('343A4C'),9) for e in(0,1)];rr(c,160,-54,36,120,12,GREY,9)
        c.new_path();c.move_to(680,y-20);c.line_to(1080,y-190);c.line_to(1080,y+170);c.close_path();c.set_source_rgba(1,1,.6,.4);c.fill();label(c,'AFUERA',540,270,pop(t,.2),130,GREY,WHITE,-.03)
    else:
        g=ease(t,s[1]+.6,.9);poly(c,[(70,1270),(290,1270),(260,1440),(100,1440)],hx('C9643C'));limb(c,(180,1270),(180,1270-330*g),20*sin(t*2),16,GRN)
        for e in(-1,1):
            for i in(1,2):
                if g>i*.3:
                    with at(c,180,1270-120*i,min(1,(g-i*.3)*3),e*.5):el(c,e*60,0,60,24,GRN,8)
        if g>.7:
            k=pop(t,s[1]+1.15)
            with at(c,180,930,k,.05*sin(t*4)):[el(c,72*cos(i*pi/4),72*sin(i*pi/4),46,None,hx('F9709A'),9) for i in range(8)];el(c,0,0,52,None,YEL,9);[el(c,e*18,-8,6,9,INK,0) for e in(-1,1)];c.new_path();c.arc(0,6,20,.1*pi,.9*pi);fs(c,None,6)
        label(c,'LO TUYO',540,270,pop(t,s[1]+.4),150,GRN,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        q=ease(t,3.1,.7);bg(c,hx('58BDF0'),hx('DDF5FF'));el(c,880,380,95,None,YEL);cloud(c,250+t*14,360,.9,WHITE,8);rr(c,120,540,560,420,8,hx('FFF1D6'),12);poly(c,[(60,560),(400,330),(740,560)],hx('5B7BE0'),12);rr(c,340,740,130,220,10,hx('8A4B2A'));[rr(c,x,640,120,120,8,hx('BDEBFA')) for x in(170,520)]
        floor(c,hx('A87A4A'),950)
        c.new_path();c.move_to(-20,955);c.line_to(1100,955);c.line_to(1100,1390-330*q);c.curve_to(1000-220*q,1390-60*q,900-200*q,1390,760-60*q,1390);c.line_to(-20,1390);c.close_path();fs(c,hx('3FD14B'),12)
        for i in range(26):
            x,y=(i*173)%1040+20,1000+(i*97)%350
            if x<680:line(c,[(x-14,y),(x-6,y-26),(x,y),(x+8,y-26),(x+14,y)],6,hx('259E33'))
        if q>0:
            c.new_path();c.move_to(1100,1390-330*q);c.curve_to(1000-220*q,1390-60*q,900-200*q,1390,760-60*q,1390);c.line_to(800-60*q,1230-60*q);c.curve_to(900,1130,1000,1100-60*q,1100,1040);c.close_path();fs(c,hx('CFE3D2'),12);limb(c,(1050,1560),(860,1290),20,60,SH);el(c,860,1290,48,None,SK);label(c,'100% PLÁSTICO',430,1200,pop(t,3.6),92,WHITE,RED,-.05)
        label(c,'EL JARDÍN DEL VECINO',540,215,pop(t,.2),84,INK,WHITE,-.02)
        if q<.1:[spark(c,150+i*250,1060+(i%2)*160,40*abs(sin(t*4+i)),WHITE) for i in range(4)]
    else:
        u=t-s[1];bg(c,hx('F2664B'),hx('FFC857'));rays(c,540,850,WHITE,t,al=.17);floor(c,GR);mar(c,540,G,t,1.15,L=(-130,-60),R=(150,-230),bR=50,eyes='open',mouth='smile',hr=.04*sin(t*4))
        with at(c,790,930,pop(u,.3),.06*sin(t*3)):line(c,[(0,130),(0,300)],50);line(c,[(0,130),(0,300)],30,hx('8A4B2A'));el(c,0,0,140,170,hx('C9935A'),14);el(c,0,0,112,142,hx('CFF0FA'),9);text(c,'TÚ',0,0,120,RED);line(c,[(-70,-50),(-30,-100)],11,WHITE)
        el(c,540+1.15*150,G-1.15*380,1,None,None,0);label(c,'¿Y TÚ?',540,300,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04)
        for i in range(6):x=80+i*185;line(c,[(x,1450),(x,1400)],9,hx('3B8F2F'));el(c,x,1390,24,None,[RED,WHITE,hx('F9709A')][i%3],7)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
