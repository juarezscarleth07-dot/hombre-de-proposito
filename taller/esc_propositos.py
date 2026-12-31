from kit import *
from esc import floor,G,city
KEY=set('prometer otro sofá riendo baldomero catorce propósitos escalera trompeta mudarse vecinos fiesta sobras febrero nevera pizzería problema deseo plan taxi mejor solo propósito trece espera hora lugar siete salón diez minutos listo noche tropezar zapatillas enero hoy pequeño calendario tachó cinco seis garaje canción piso cambia martes empezar'.split())
SH=hx('7CCBF2');HR=hx('8A4F22');SK=hx('F9C9A6');SC_=hx('E23F4E')
LK=dict(skin=SK,hair=HR,style='curly',must=True)
def bal(c,x,y,t,k=1,flip=1,lean=0,hr=0,hy=0,legs='stand',spd=9,**h):
    guy(c,x,y,t,k,flip=flip,lean=lean,hr=hr,hy=hy,legs=legs,spd=spd,**{**dict(shirt=SH,pants=hx('4B3A6B'),tie=False),**LK,**h})
    hh=abs(sin(t*spd))*12 if legs=='walk' else 3*sin(t*3)
    with at(c,x,y,k*flip,0,k):
        with at(c,0,-150-hh,1,lean):
            if h.get('scarf',1):
                poly(c,[(20,-175),(62,-175),(72,-75),(30,-70)],SC_,9);rr(c,-88,-200,176,42,20,SC_,9)
            with at(c,0,-318+hy,1,hr):
                poly(c,[(-72,-172),(72,-172),(8,-345)],YEL,11)
                for a,b,q in((-22,-200,RED),(28,-205,TEAL),(4,-262,RED)):el(c,a,b,13,None,q,0)
                el(c,8,-348,24,None,WHITE,9)
def sheet(c,x,y,w,h,s='',size=60,f=WHITE,k=1,r=0,col=INK,face=None,t=0):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-w/2,-h/2,w,h,14,f,10)
        if face:
            for e in(-1,1):
                if face=='sleep':c.new_path();c.arc(e*w*.18,-h*.18,14,.1*pi,.9*pi);fs(c,None,7)
                else:el(c,e*w*.18,-h*.18,15,19,WHITE,6);el(c,e*w*.18+5,-h*.16,7,None,INK,0)
            c.new_path();c.arc(0,(h*.08 if face=='sad' else -h*.06),w*.13,(1.2 if face=='sad' else .15)*pi,(1.8 if face=='sad' else .85)*pi);fs(c,None,7)
            text(c,s,0,h*.27,size,col,maxw=w-24)
        else:text(c,s,0,0,size,col,maxw=w-30)
def cal(c,x,y,k,top,big,r=0,size=190,f=WHITE):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-200,-210,400,430,26,f,13);rr(c,-200,-210,400,120,26,RED,13);text(c,top,0,-148,78,WHITE,maxw=360);text(c,big,0,60,size,INK,maxw=350)
        for e in(-1,1):rr(c,e*110-13,-245,26,70,12,GREY,8)
def confetti(c,t,n=34):
    for i in range(n):
        x=(i*i*197+i*431+40*sin(t*2+i))%1080;y=(i*i*311+i*577+t*(230+i%5*40))%1600-40
        with at(c,x,y,1,t*4+i):rr(c,-13,-7,26,14,3,[RED,YEL,GRN,TEAL,WHITE][i%5],0)
def firework(c,x,y,r,p,col):
    if 0<p<1:
        for i in range(14):
            a=i*pi/7;q=ease(p,0,1);line(c,[(x+r*q*.5*cos(a),y+r*q*.5*sin(a)),(x+r*q*cos(a),y+r*q*sin(a))],12*(1-p)+2,col)
def sofa(c,x,y,k,t,f=hx('C4447A'),laugh=0,sleep=0):
    d=tuple(v*.82 for v in f)
    with at(c,x,y-(14*abs(sin(t*14)) if laugh else 0),k,0,k*(1+(.03*sin(t*28) if laugh else 0))):
        for e in(-1,1):rr(c,e*300-24,-50,48,60,10,hx('6B3A1E'))
        rr(c,-330,-430,660,330,70,f,13);rr(c,-300,-190,600,140,34,d,13)
        for e in(-1,1):rr(c,e*350-65,-300,130,260,60,f,13)
        for e in(-1,1):
            if laugh or sleep:c.new_path();c.arc(e*100,-315,40,(1.1 if laugh else .1)*pi,(1.9 if laugh else .9)*pi);fs(c,None,13)
            else:el(c,e*100,-330,40,48,WHITE,10);el(c,e*100+10,-322,16,None,INK,0)
        if laugh:c.new_path();c.arc(0,-285,75,0,pi);c.close_path();fs(c,hx('7A1F2B'),12);el(c,0,-232,34,16,hx('E8707A'),0)
        else:c.new_path();c.arc(0,-290,40,.15*pi,.85*pi);fs(c,None,12)
def trum(c,x,y,k,r,puff=0):
    B=hx('FFC63A')
    with at(c,x,y,k,r):
        rr(c,0,-14,300,28,12,B,10);rr(c,70,-14,150,76,34,None,24);rr(c,70,-14,150,76,34,None,10,B)
        for i in range(3):rr(c,105+i*34,-60,22,60,8,WHITE,8)
        c.new_path();c.move_to(280,-16);c.curve_to(360,-18,390,-50,410-0,-100-puff);c.line_to(410,100+puff);c.curve_to(390,50,360,18,280,16);c.close_path();fs(c,B,11);el(c,410,0,24,100+puff,hx('D9912A'),10);rr(c,-14,-20,26,40,8,WHITE,8)
def player(c,x,y,t,k,flip=1,eyes='closed',a=-.12,legs='stand',puff=0):
    bal(c,x,y,t,k,flip=flip,legs=legs,eyes=eyes,mouth='o',L=(60,-200),R=(150,-215),bL=60,bR=40,lean=-.04)
    with at(c,x,y,k*flip,0,k):
        trum(c,22,-383,1,a,puff)
        for q in((120,-372),(195,-385)):el(c,*q,25,None,SK,9)
def s1(c,t,s):
    if t<s[1]:
        city(c,t,(hx('1B1D55'),hx('7A4BA8')),hx('2C2F72'));floor(c,hx('17184A'))
        for i,(x,y,q) in enumerate(((180,640,YEL),(900,600,hx('FF7DA8')),(250,880,GRN),(860,860,hx('6EE0F5')))):firework(c,x,y,190,(t*.8+i*.27)%1,q)
        confetti(c,t);bal(c,540,G,t,1.1,L=(-150,-60),R=(165,-270+14*sin(t*6)),bR=40,eyes='happy' if t<1.6 else 'open',mouth='talk',look=(.5,-.3))
        sheet(c,775,900+14*sin(t*6),270,190,'SERÉ OTRO',60,CREAM,pop(t,.9),.08)
    else:
        u=t-s[1];bg(c,hx('F7B733'),hx('FFE9AE'));rays(c,540,1100,WHITE,t,al=.25);floor(c,hx('B26B16'));sofa(c,540,G+10,1.12,t,laugh=1)
        for i in range(4):
            q=(u*1.2+i/4)%1;text(c,'JA',250+i*195+20*sin(t*9+i),860-q*190,70+q*50,RED,9)
    label(c,'TU LISTA DE PROPÓSITOS',540,205,1,86,INK,WHITE,-.02);label(c,'NO ES UN PLAN',540,362,1,122,YEL,INK,.02)
def items(c,w,n,col=INK,done=0):
    pass
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('7A54D8'),hx('D9C2FF'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('42288F'));shadow(c,540,G,220);confetti(c,t,18)
        bal(c,540,G,t,1.15,L=(-115,-50),R=(160,-290+25*sin(t*14)),bR=50,eyes='open',mouth='grin');label(c,'BALDOMERO',540,300,pop(t,.12),140,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F2855E'),hx('FFD9BC'));floor(c,hx('8F3A24'));bal(c,280,G,t,.98,L=(20,-120),R=(120+22*sin(t*20),-150),bL=20,eyes='wide',mouth='talk',look=(.8,.3))
        n=min(14,int(u*6)+1);h=110+n*68;rr(c,520,400,470,h,12,WHITE,12)
        for i in range(n):
            y=460+i*68;text(c,f'{i+1}.',560,y,50,RED,al=0);line(c,[(640,y),(640+(180+(i*83)%120)*cl(u*6-i),y+4*sin(i))],13,hx('5B6FB8'))
        label(c,'14 PROPÓSITOS',540,235,pop(u,.9),110,INK,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('58B4F0'),hx('DDF4FF'));cloud(c,170+u*14,420,.7,WHITE,8);cloud(c,930-u*10,640,.55,WHITE,8);floor(c,GRN)
        rr(c,500,170,480,1190,12,WHITE,13)
        for i in range(14):y=250+i*78;text(c,f'{i+1}.',535,y,50,RED,al=0);line(c,[(615,y),(615+210+(i*83)%110,y)],12,hx('5B6FB8'))
        for e in(0,1):line(c,[(170+e*170,G+10),(300+e*170,560)],34);line(c,[(170+e*170,G+10),(300+e*170,560)],16,hx('D99A4E'))
        for i in range(9):
            q=i/9+.05;x=lerp(170,300,q);y=lerp(G,560,q);line(c,[(x,y),(x+170,y)],32);line(c,[(x,y),(x+170,y)],15,hx('D99A4E'))
        q=ease(u,.1,2.0);bal(c,lerp(280,340,q),lerp(1330,1130,q)+8*sin(t*12),t,.78,L=(-70,-215+30*sin(t*10)),R=(100,-215-30*sin(t*10)),eyes='wide',mouth='o' if u>1.4 else 'talk',look=(.9,-.7),sweat=True)
def s3(c,t,s):
    if t<s[1]:
        j=0 if t<1.05 else 1 if t<1.6 else 2 if t<2.2 else 3;st=[0,1.05,1.6,2.2][j];u=t-st
        bg(c,[hx('E8505B'),hx('2FA77F'),hx('F5A5C0'),hx('4C63D9')][j],[hx('FFB59E'),hx('BDF0D2'),hx('FFE8EF'),hx('BAC6FF')][j]);rays(c,540,900,WHITE,t,al=.18);floor(c,[hx('8A1F35'),hx('17604A'),hx('B4577A'),hx('28368F')][j])
        if j==0:
            bal(c,540,G,t,1.0,L=(-175,-330+18*sin(t*9)),R=(175,-330+18*sin(t*9)),bL=-40,bR=40,eyes='closed',mouth='wavy',sweat=True);y=G-150-335+18*sin(t*9)
            line(c,[(260,y),(820,y)],34);line(c,[(260,y),(820,y)],15,GREY)
            for e in(-1,1):rr(c,540+e*300-34,y-120,68,240,18,INK);rr(c,540+e*370-26,y-85,52,170,16,GREY)
        elif j==1:
            bal(c,540,G,t,1.1,L=(-115,-150),R=(115,-150),bL=20,bR=-20,eyes='half',mouth='line',look=(0,.8));
            for e in(-1,1):poly(c,[(540,1120),(540+e*210,1070),(540+e*210,1270),(540,1320)],WHITE,11);[line(c,[(540+e*30,1160+i*36),(540+e*180,1125+i*36)],7,GREY) for i in range(4)]
        elif j==2:
            P_=hx('F07FA0');x,y=540,1130;[rr(c,x+a,y+120,60,130,16,P_) for a in(-170,-70,30,120)];el(c,x,y,270,205,P_,13);[poly(c,[(x+a,y-175),(x+a+30,y-265),(x+a+95,y-150)],P_,11) for a in(60,150)];el(c,x+250,y+10,58,72,hx('F9A9BF'),11);[el(c,x+250+e*18,y+10,8,16,INK,0) for e in(-1,1)];[el(c,x+e,y-60,17,24,INK,0) for e in(110,195)];rr(c,x-90,y-212,130,20,8,INK,0)
            yy=lerp(560,930,cl((u%.6)/.45)**2);coin(c,x-25,yy,62,0)
        else:player(c,360,G,t,1.05,puff=14*abs(sin(t*14)));[poly(c,[(800+i*40,890-i*85),(850+i*40,860-i*90),(830+i*40,920-i*85),(890+i*40,890-i*90)],None,14,RED,False) for i in range(3)]
        label(c,['DEPORTE','LEER','AHORRAR','TROMPETA'][j],540,270,pop(u,.0,.2),140,INK,WHITE,-.03)
    else:
        u=t-s[1];m=u>2.1;bg(c,hx('F0C04A'),hx('FFF0C0'));floor(c,hx('A66F1C'));rr(c,60,480,430,880,10,hx('D96B4B'),12);[rr(c,115+a*175,560+b*200,120,130,10,hx('CDEBFA'),10) for a in(0,1) for b in(0,1,2)]
        w=max(0,u-2.1)*170
        for e,(x,st,h,sh,sk) in enumerate(((520,'melena',hx('3A2030'),hx('46B56A'),hx('D99A6C')),(820,'flat',GREY,hx('B565D9'),hx('F2C6A0')))):
            x+=w*.5
            guy(c,x,G,t,.88,legs='walk' if m else 'stand',L=(-122,-20) if m else (-120,-300),R=(130,-20) if m else (120,-300),bL=30 if m else -60,bR=-30 if m else 60,shirt=sh,style=st,hair=h,skin=sk,tie=False,eyes='half' if m else 'closed',mouth='line' if m else 'wavy',look=(.7,0))
            if m:rr(c,x+45,G-150,150,115,18,hx('8A4B2A'),11);rr(c,x+92,G-180,56,34,12,None,10)
        if not m:
            for i in range(3):q=(u*1.3+i/3)%1;text(c,'¡PRRRT!',[200,880,620][i]+q*40,[430,640,520][i]-q*40,60+40*q,RED,8)
        label(c,'14 PROPÓSITOS Y 1 MUDANZA' if 0 else 'SU PROPÓSITO: MUDARSE',540,290,pop(u,2.1),74,INK,YEL,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('3B56B8'),hx('A8BEFF'));floor(c,hx('20327A'));confetti(c,t*.3,20);cal(c,790,640,pop(t,.05),'ENERO','1',.06,260)
        sofa(c,440,G+10,.95,t,hx('E07B39'),sleep=1)
        with at(c,690,1180,1,-pi/2+.08):bal(c,0,0,t,.8,L=(-110,0),R=(110,0),eyes='closed',mouth='o',hy=0)
        for i in range(3):q=(t*.6+i/3)%1;text(c,'z',330+q*120,950-q*300,60+q*80,WHITE,8)
        label(c,'ES FIESTA',400,300,pop(t,1.4),120,YEL,INK,-.04)
    else:
        u=t-s[1];bg(c,hx('45B884'),hx('CDF5D8'));floor(c,hx('1F6E4B'));cal(c,860,550,.82*pop(u,.02),'ENERO','2',.05,260)
        bal(c,400,G,t,1.05,L=(-90,-120),R=(60+10*sin(t*12),-225),bR=60,eyes='half',mouth='talk',look=(.8,0));rr(c,40,1230,1000,60,14,hx('8A4B2A'))
        for i in range(5):rr(c,700+(i%2)*22-i*4,1150-i*82,230,74,16,[RED,ORG,YEL,TEAL,hx('B565D9')][i],10);rr(c,690+(i%2)*22-i*4,1138-i*82,250,24,10,WHITE,8)
        label(c,'QUEDAN SOBRAS',500,220,pop(u,.8),104,RED,WHITE,-.03)
def s5(c,t,s):
    bg(c,hx('F58AA8'),hx('FFE1E6'));dots(c,hx('F799B3'));floor(c,hx('9C3B5C'));m=t>=s[1];u=t-s[1]
    rr(c,130,330,540,1050,46,hx('E9F2F7'),14);line(c,[(130,690),(670,690)],13);[rr(c,590,y,34,h,14,GREY,9) for y,h in((520,130),(740,220))]
    sheet(c,350,1130,320,400,'14 COSAS',54,WHITE,1,.03+.02*sin(t*3),face='sad' if t>1 else 'ok',t=t);el(c,350,945,24,None,RED,8)
    if m:
        k=ease(u,.0,.18)
        with at(c,365,915,2.4-1.55*k,-.06):
            rr(c,-190,-230,380,460,14,YEL,12);text(c,'PIZZERÍA',0,-165,70,RED);poly(c,[(-120,-70),(120,-70),(0,150)],hx('FFE08A'),11);rr(c,-135,-105,270,46,22,hx('C9803A'),10);[el(c,a,b,22,None,RED,7) for a,b in((-45,-20),(42,-25),(0,55))];text(c,'MENÚ',0,195,54,INK);el(c,0,-215,24,None,TEAL,8)
    bal(c,850,G,t,.88,flip=-1,L=(-100,-50),R=(80,-215+12*sin(t*10)) if m else(110,-60),bR=60,eyes='happy' if m else 'half',mouth='talk' if m else 'line',look=(.6,.2))
    if m:x,y=850-.88*80,G-.88*(365)+12*sin(t*10)*.88;poly(c,[(x-95,y-30),(x+10,y-66),(x+20,y+40)],hx('FFE08A'),9);el(c,x-20,y-20,13,None,RED,5)
    label(c,'FEBRERO',540,200,pop(t,.1),120,INK,WHITE,-.03)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('E8413C'),hx('FF9C7A'));rays(c,540,900,WHITE,t,al=.15);floor(c,hx('8A1B24'));bal(c,540,G,t,1.1,L=(-190,-130),R=(190,-130),bL=-30,bR=30,eyes='wide',mouth='wavy',look=(sin(t*8),0));text(c,'?',220,700,300*pop(t,.1),YEL,14);text(c,'?',870,740,240*pop(t,.25),WHITE,14)
    else:
        u=t-s[1];bg(c,hx('39306E'),hx('8371C9'));floor(c,hx('221B49'))
        with at(c,245,900+16*sin(t*3),.85*pop(u,.0)):
            spark(c,0,0,230,YEL,13);[el(c,e*38,-10,16,22,INK,0) for e in(-1,1)];c.new_path();c.arc(0,20,28,.1*pi,.9*pi);fs(c,None,9)
        for i in range(5):spark(c,260+220*cos(i*1.25+t),900+230*sin(i*1.25+t),22,WHITE,0)
        k=pop(u,.7)
        if k>0:
            with at(c,790,900,k):
                rr(c,-200,-230,400,460,14,hx('2F7FD0'),13);[line(c,[(-180,-200+i*66),(180,-200+i*66)],3,(1,1,1,.35)) for i in range(7)];[line(c,[(-165+i*66,-215),(-165+i*66,215)],3,(1,1,1,.35)) for i in range(6)]
                poly(c,[(-130,150),(-50,150),(-50,40),(40,40),(40,-60),(130,-60),(130,-150)],None,18,WHITE,False);[text(c,q,a,b,54,YEL) for q,a,b in(('1',-90,105),('2',-5,-5),('3',85,-105))]
        for q in(0,1):line(c,[(490,870+q*70),(590,870+q*70)],34);line(c,[(490,870+q*70),(590,870+q*70)],17,WHITE)
        line(c,[(505,1010),(575,800)],34);line(c,[(505,1010),(575,800)],17,RED)
        label(c,'DESEO',290,1240,pop(u,.05),96,YEL,INK,-.03);label(c,'PLAN',790,1240,pop(u,.75),96,GRN,WHITE,.03)
def cabeza(c,x,y,t,**h):head(c,x,y,t,style='cap',hair=hx('4A4A55'),skin=hx('C98A5B'),beard=True,seed=1,**h)
def s7(c,t,s):
    if t<s[1]:
        city(c,t,(hx('FF9F68'),hx('FFE3B0')),hx('C46A8A'),v=60);floor(c,hx('5B606E'),1290)
        for i in range(7):rr(c,(i*210-t*600)%1470-200,1400,120,20,6,WHITE,0)
        x=540+16*sin(t*2)
        def d():
            head(c,75,-205,t,'open','line',(.8,0),.52,style='cap',hair=hx('4A4A55'),skin=hx('C98A5B'),beard=True,seed=1)
            head(c,-70,-200,t,'happy','talk',(0,0),.52,**LK)
        car(c,x,1360,hx('FFC928'),t,1.5,d);rr(c,x-95,1360-545,190,80,16,INK);text(c,'TAXI',x,1360-505,66,YEL)
        for i in range(6):rr(c,x-300+i*100,1360-120,50,26,0,INK,0)
        label(c,'¿A DÓNDE VAMOS?',540,290,pop(t,.5),104,WHITE,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('35506E'),hx('7FA0BF'));rr(c,-40,560,1160,640,60,hx('BFE6F7'),16);[poly(c,[(a-t*30%60,560),(a+90-t*30%60,560),(a-60-t*30%60,1190),(a-150-t*30%60,1190)],(1,1,1,.35),0) for a in(300,560,900)]
        cabeza(c,330,900,t,eyes='wide',mouth='line',look=(.9*sin(t*5),-.4),k=1.35,sweat=u>.7);rr(c,120,1075,420,330,90,hx('4A8F5A'),13)
        el(c,330,1390,250,None,None,54);el(c,330,1390,250,None,None,34,hx('3A3F4F'))
        rr(c,-40,1290,1160,700,0,hx('27303F'),14);el(c,330,1390,250,None,None,54) if 0 else None
        with at(c,790,1060,1,.03):rr(c,-215,-190,430,370,26,INK);rr(c,-190,-165,380,320,14,hx('DDF3C9'),0);text(c,'DESTINO:',0,-95,58,INK);text(c,'"UN SITIO',0,-15,62,RED);text(c,'MEJOR"',0,55,62,RED);text(c,'BUSCANDO'+'.'*(int(t*4)%4),0,122,44,INK)
        bubble(c,560,390,700,170,(-190,190),'Eh... ¿por dónde?',pop(u,.75),84)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('FFB32E'),hx('FFEDB8'));rays(c,540,820,WHITE,t,18,.25,.35);floor(c,hx('B0670F'));bal(c,540,G,t,1.02,L=(-80,-335),R=(80,-335),bL=-90,bR=90,eyes='happy' if t>1.7 else 'open',mouth='smile',look=(0,-.9),hy=10) if 0 else None
        k=pop(t,1.55)
        bal(c,300,G,t,1.0,L=(-110,-50),R=(170,-250),bR=40,eyes='happy' if k else 'open',mouth='grin' if k else 'line',look=(.8,-.2))
        for i in range(8):
            a=i*pi/4+t*1.2;f=ease(t,1.5,.6);sheet(c,740+(170+600*f)*cos(a),900+(230+600*f)*sin(a),130,90,'?',60,[CREAM,hx('BDE8FF'),hx('FFD0DC')][i%3],1,.2*sin(t*5+i))
        if k:sheet(c,740,900,380,280,'EL MÍO',110,WHITE,k,-.04);poly(c,[(620,740),(600,630),(680,685),(740,600),(800,685),(880,630),(860,740)],YEL,12)
        label(c,'1. UN SOLO PROPÓSITO',540,270,pop(t,1.2),88,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('8FCFC4'),hx('E4F7F0'));floor(c,hx('4B8F86'),1240);rr(c,180,340,720,130,18,hx('2B3A67'));text(c,'SALA DE ESPERA',540,405,86,WHITE);clock(c,540,600,90,t*.6,t*7)
        for r_ in(0,1):
            for i in range(5):
                x=150+i*195;y=960+r_*280;rr(c,x-78,y+40,156,40,12,hx('D9653B'),9);line(c,[(x-55,y+80),(x-55,y+150)],14);line(c,[(x+55,y+80),(x+55,y+150)],14)
                sheet(c,x,y-55+4*sin(t*4+i),130,175,['YOGA','CHINO','DIETA','SURF','TANGO','LEER','AHORRO','HUERTO','DEPORTE','AJEDREZ'][r_*5+i],40,[CREAM,hx('FFD0DC'),hx('BDE8FF')][(i+r_)%3],1,.04*sin(t*3+i),face=['sad','sleep','ok'][(i*2+r_)%3])
        with at(c,890,650,pop(u,.8),.06):rr(c,-120,-70,240,140,14,INK);text(c,'TURNO',0,-30,46,WHITE);text(c,'2.041',0,30,64,RED)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('3FA7E0'),hx('C6ECFF'));rays(c,540,900,WHITE,t,al=.18);floor(c,hx('1D5F8C'));k=pop(t,.55)
        if k:
            with at(c,300,940,k,.05*sin(t*5)):clock(c,0,0,210,7*pi/6,0,WHITE,RED)
        k=pop(t,.95)
        if k:
            with at(c,780,1130,k):el(c,0,20,90,20,(0,0,0,.25),0);c.new_path();c.arc(0,-250,165,pi*.85,pi*2.15);c.line_to(0,10);c.close_path();fs(c,RED,14);el(c,0,-250,72,None,WHITE,11)
        label(c,'2. HORA Y LUGAR',540,290,pop(t,.1),112,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F2A65E'),hx('FFE6C4'));floor(c,hx('A85A2A'));rr(c,40,1290,1000,40,0,hx('C97A45'),0)
        if u<1.65:
            bal(c,540,G,t,1.0,L=(-160,-150),R=(160,-150),eyes='half',mouth='talk',look=(.3,-.5));bubble(c,540,470,820,190,(0,170),'"Haré ejercicio"',pop(u,.35),104);X_(c,540,470,130,pop(u,1.05,.25),64)
        else:
            q=abs(sin(t*4));rr(c,740,900,300,40,10,WHITE,9) if 0 else None;line(c,[(900,G),(900,930)],22);poly(c,[(790,930),(1010,930),(960,770),(840,770)],YEL,11);rr(c,820,G-10,160,34,14,INK)
            bal(c,330,G+30*q*0,t,.92,L=(-160,-190-90*q),R=(160,-190-90*q),bL=-30,bR=30,eyes='open',mouth='grin',look=(.6,0),sweat=True,hy=8*q)
            for i,(a,q_,f) in enumerate(((1.95,'A LAS 7:00',RED),(3.15,'EN EL SALÓN',TEAL),(4.05,'10 MINUTOS',hx('7A54D8')))):label(c,q_,[540,560,540][i],250+i*165,pop(u,a),104,f,WHITE,[-.03,.02,-.02][i])
def shoe(c,x,y,k,r=0,f=RED,flip=1,face=1):
    with at(c,x,y,k*flip,r,k):
        c.new_path();c.move_to(-120,-120);c.curve_to(-60,-90,-30,-110,0,-120);c.curve_to(30,-60,130,-60,135,0);c.line_to(-120,0);c.close_path();fs(c,f,12);rr(c,-128,-8,270,34,14,WHITE,10)
        for i in range(3):line(c,[(5+i*24,-98+i*18),(35+i*24,-118+i*18)],10,WHITE)
        if face:[el(c,-70+e*42,-60,14,18,WHITE,6) for e in(0,1)];[el(c,-66+e*42,-57,6,None,INK,0) for e in(0,1)]
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('1F2A66'),hx('5563B5'));rr(c,90,440,380,400,18,hx('0F1640'),14,);el(c,330,570,70,None,hx('FFF1B8'),0);[spark(c,130+(i*97)%300,490+(i*71)%300,10,WHITE,0) for i in range(6)];rr(c,90,440,380,400,18,None,18,WHITE);rr(c,90,440,380,400,18,None,6);floor(c,hx('141B4A'),1290)
        for a in(690,930):line(c,[(a,1100),(a,1380)],24);line(c,[(a,1100),(a,1380)],10,hx('C9803A'))
        rr(c,650,700,320,400,24,hx('C9803A'));rr(c,630,1080,360,56,16,hx('C9803A'))
        poly(c,[(700,690),(920,690),(1000,800),(940,850),(920,810),(920,1040),(700,1040),(700,810),(680,850),(620,800)],GRN if t>.9 else (0,0,0,.15),12)
        if t>1.3:rr(c,700,1040,220,90,14,hx('2B3A67'))
        if t>1.7:[shoe(c,740+e*190,1440,.62,flip=1) for e in(0,1)]
        bal(c,350,1400,t,.95,L=(-100,-60),R=(165,-160-30*sin(t*8)),eyes='half' if t<1.8 else 'happy',mouth='smile',look=(.8,.2))
        label(c,'3. LISTO DESDE ANOCHE' if 0 else '3. LISTO LA NOCHE ANTES',540,270,pop(t,.35),80,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FFD45E'),hx('FFF4CC'));rays(c,900,420,WHITE,t,al=.35);el(c,900,420,100,None,ORG);floor(c,hx('C98A2B'));m=2.25
        if u<m:
            shoe(c,780,G+25,.95);shoe(c,900,G+40,.95,f=RED);bal(c,lerp(180,560,u/m),G,t,.98,legs='walk',spd=6,L=(-170,-190),R=(170,-190),bL=-20,bR=20,eyes='closed',mouth='o',hr=.08*sin(t*5))
        else:
            q=cl((u-m)/.45);a=lerp(.1,1.45,q);x=lerp(560,250,q);y=lerp(G,1290,q)-170*sin(q*pi)
            for i in(0,1):shoe(c,lerp(780,860+i*90,q),G-430*sin(min(1,(u-m)*.75)*pi)*(1-i*.35)+25,.95,(u-m)*(5-9*i) if u-m<1.33 else 0)
            with at(c,x,y,1,a):bal(c,0,0,t,.92,L=(-170,-250),R=(170,-250),bL=-30,bR=30,eyes='wide',mouth='o')
            if q>=1:[spark(c,760+130*cos(t*5+i*2.1),1030+50*sin(t*5+i*2.1),34) for i in range(3)]
            label(c,'¡DESPIERTO!',480,600,pop(u,m+.5),130,RED,WHITE,-.05)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('35C0D6'),hx('D4F7F5'));el(c,900,640,110,None,YEL);c.new_path();c.rectangle(-20,1000,1140,300);fs(c,hx('2487C4'));floor(c,hx('F2D08F'),1240)
        for a,b in(((230,1390),(420,1190)),((800,1390),(620,1190)),((200,1270),(850,1270))):line(c,[a,b],38);line(c,[a,b],18,hx('E2574C'))
        cal(c,520,1040+6*sin(t*3),.95,'ENERO','',-.12)
        with at(c,520,1040+6*sin(t*3),.95,-.12):
            rr(c,-150,-40,130,80,24,INK);rr(c,20,-40,130,80,24,INK);line(c,[(-30,-20),(30,-20)],14);c.new_path();c.arc(0,90,55,.1*pi,.9*pi);fs(c,None,12);limb(c,(200,40),(300,-60),-20,24,WHITE);rr(c,275,-150,70,100,12,ORG,9);line(c,[(320,-150),(350,-210)],10,RED)
        label(c,'4. NO LO DEJES',540,220,pop(t,.1),104,GRN,WHITE,-.03);label(c,'PARA ENERO',540,365,pop(t,.7),104,INK,YEL,.02)
    else:
        u=t-s[1]
        if u<1.7:
            bg(c,hx('F0563F'),hx('FFB98A'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('8F2418'))
            p=u>.45;rr(c,330,1190,420,200,30,GREY,13);el(c,540,1190+(26 if p else 0),170,62,GRN,13);text(c,'HOY',540,1325,100,INK)
            with at(c,540,0,1):bal(c,0,(1175+20) if p else 1090-200*sin(u/.45*pi*.9),t,.85,L=(-150,-280),R=(150,-280),bL=-50,bR=50,eyes='happy' if p else 'wide',mouth='grin')
            label(c,'EMPIEZA HOY',540,270,pop(u,.45),132,YEL,INK,-.03)
        else:
            bg(c,hx('6C5CE0'),hx('CFC7FF'));floor(c,hx('3A2E94'));sofa(c,700,G+10,.8,t,hx('35A98F'))
            cal(c,700,1010,.72,'ENERO','',.1)
            with at(c,700,1010,.72,.1):[(c.new_path(),c.arc(e*70,10,32,.1*pi,.9*pi),fs(c,None,11)) for e in(-1,1)];el(c,0,100,28,34+8*sin(t*4),hx('7A1F2B'),10);[limb(c,(e*200,40),(e*280,150),20*e,24,WHITE) for e in(-1,1)]
            for i in range(3):q=(t*.6+i/3)%1;text(c,'z',830+q*120,850-q*260,60+q*70,WHITE,8)
            q=abs(sin(t*4.5));bal(c,260,G,t,.88,L=(-150,-170-150*q),R=(150,-170-150*q),bL=-30,bR=30,eyes='open',mouth='talk',look=(.9,.1),sweat=True)
            for e in(-1,1):
                x,y=260+e*132,G-.88*(320+150*q);rr(c,x-62,y-14,124,28,10,GREY,9);[rr(c,x+f*62-18,y-42,36,84,10,INK,6) for f in(-1,1)]
            label(c,'ÉL NO ENTRENA POR TI',540,290,pop(u,2.3),86,INK,WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('F2607D'),hx('FFD2D2'));floor(c,hx('9A2744'));rr(c,470,190,520,1180,14,WHITE,13);n=0
        for i in range(14):
            y=262+i*80;star=i==9;text(c,['Yoga','Dieta','Chino','Surf','Deporte','Leer','Ahorrar','Tango','Ajedrez','TROMPETA','Huerto','Cocinar','Madrugar','Pintar'][i],540,y,58,RED if star else INK,al=0)
            if not star:
                q=cl((t-.12-n*.12)/.1);n+=1
                if q>0:line(c,[(520,y+6),(520+410*q,y-8)],18,hx('2B3A67'))
        if t>1.7:rr(c,510,262+9*80-42,420,84,20,None,12,GRN)
        bal(c,235,G,t,.92,L=(-90,-40),R=(210,-230+60*sin(t*24)),bR=30,eyes='angry',mouth='smile',look=(.9,-.2));y=G-.92*380+55*sin(t*24)
        line(c,[(425,y+20),(480,y-40)],38);line(c,[(425,y+20),(480,y-40)],20,NAVY)
    else:
        u=t-s[1];bg(c,hx('7E8CA3'),hx('D6DEE8'));[line(c,[(0,430+i*110),(1080,430+i*110)],6,hx('6B788E')) for i in range(9)];floor(c,hx('4C5568'),1330)
        rr(c,60,520,340,30,8,hx('A86A35'),9);[rr(c,80+i*105,440,80,80,10,[RED,YEL,GRN][i],8) for i in range(3)]
        el(c,880,590,130,None,WHITE,14);text(c,'6:00',880,590,90,INK)
        with at(c,870,1370,.95,0):
            car(c,0,0,hx('E07B39'),t*0,1);rr(c,-230,-60,10,10,2,INK,0)
        j=6*sin(t*40);player(c,300,1400,t,.95,puff=16*abs(sin(t*12)),a=-.2)
        for i in range(3):q=(t*1.1+i/3)%1;text(c,['¡PRRT!','¡MEC!','¡FUUU!'][i],760+j,880-q*160-i*10,50+q*40,RED,8) if i==int(t*1.6)%3 else None
        for i,(a,q,f) in enumerate(((1.35,'5 MIN',hx('7A54D8')),(2.2,'A LAS 6',RED),(3.15,'GARAJE',TEAL))):label(c,q,[190,520,865][i],[270,235,290][i],pop(u,a),70,f,WHITE,[-.05,.02,.05][i],pad=26)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('401F6E'),hx('8C3FA0'));poly(c,[(430,-20),(650,-20),(860,1400),(200,1400)],(1,.95,.7,.35),0);floor(c,hx('B5713F'),1320)
        for e in(-1,1):poly(c,[(540+e*560,-20),(540+e*330,-20),(540+e*(400+15*sin(t*2)),700),(540+e*380,1330),(540+e*560,1330)],RED,13)
        player(c,430,1390,t,1.05,puff=8*abs(sin(t*6)),a=-.25)
        for i in range(4):q=(t*.8+i/4)%1;note(c,840+30*sin(q*7),900-q*520,1.9*min(1,q*6),[YEL,WHITE,hx('6EE0F5')][i%3])
    else:
        u=t-s[1];bg(c,hx('F9A94B'),hx('FFECC4'));floor(c,hx('A6571C'));rays(c,540,700,WHITE,t,al=.2)
        for x,st,h,sh,sk,e in((330,'melena',hx('3A2030'),hx('46B56A'),hx('D99A6C'),1),(760,'flat',GREY,hx('B565D9'),hx('F2C6A0'),-1)):
            a=.09*sin(t*7);guy(c,x+18*sin(t*7),G,t,1.0,legs='stand',lean=a,L=(-150,-250+50*sin(t*14)),R=(150,-250-50*sin(t*14)),bL=-30,bR=30,shirt=sh,style=st,hair=h,skin=sk,tie=False,eyes='happy',mouth='grin')
        q=ease(u,.7,.7)
        with at(c,540+q*20,1330-60*sin(q*pi),1,-.1+q*.35):rr(c,-190,-70,380,150,14,WHITE,12);text(c,'BUSCO PISO',0,5,62,INK,maxw=330);line(c,[(-160,30),(-160+320*cl((u-1.0)*4),-25)],18,RED) if u>1 else None
        for i in range(4):p=(t*.6+i/4)%1;note(c,150+i*250,720-p*230,1.6*min(1,p*6,(1-p)*4),[RED,NAVY][i%2])
        label(c,'¡SE QUEDAN!',540,290,pop(u,.9),130,GRN,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        if t<1.75:
            city(c,t,(hx('151848'),hx('5D3A94')),hx('262A68'));[firework(c,x,y,230,(t*.9+i*.3)%1,q) for i,(x,y,q) in enumerate(((200,560,YEL),(880,640,GRN),(560,480,hx('FF7DA8'))))]
            floor(c,hx('10123A'));bal(c,540,G,t,1.05,L=(-120,-60),R=(120,-60),eyes='half',mouth='line',look=(0,-.8));label(c,'AÑO NUEVO',540,300,pop(t,.05),130,WHITE,INK,-.03);X_(c,540,300,110,pop(t,1.0),56)
        else:
            u=t-1.75;bg(c,hx('3DB8A0'),hx('D0F6E6'));rays(c,740,760,WHITE,t,18,.2,.35);floor(c,hx('1C7565'));cal(c,750,780,1.25*pop(u,.05),'UN DÍA','MARTES',.04,120);player(c,270,G,t,.9,a=-.1) if 0 else bal(c,290,G,t,1.0,L=(-110,-50),R=(170,-260+16*sin(t*8)),bR=40,eyes='happy',mouth='grin')
            tick(c,760,985,70,pop(u,1.35),60);label(c,'LO QUE HACES HOY' if 0 else 'UN MARTES CUALQUIERA',540,280,pop(u,1.35),86,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('FFC23C'),hx('FFF0B8'));rays(c,540,900,WHITE,t,al=.35)
        with at(c,540,900,pop(u,.02),-.02):
            rr(c,-370,-330,740,660,20,(0,0,0,.2),0);rr(c,-385,-345,740,660,20,WHITE,14);rr(c,-385,-345,740,150,20,RED,14);text(c,'HOY EMPIEZO:',-15,-268,100,WHITE)
            [line(c,[(-320,y),(290,y)],6,GREY) for y in(-40,90,220)]
            if (t*2)%1<.6:line(c,[(-300,-140),(-300,-60)],12,RED)
        q=80+26*sin(t*3)
        with at(c,330+q*1.6,960+8*sin(t*9),1,.6):poly(c,[(-26,-40),(26,-40),(0,10)],hx('F2D08F'),9);rr(c,-26,-300,52,262,8,TEAL,11);rr(c,-26,-340,52,50,14,hx('F07FA0'),10)
        label(c,'¿Y TÚ?',540,300,pop(u,.05)*(1+.02*sin(t*6)),180,INK,YEL,-.04);label(c,'¿QUÉ EMPIEZAS HOY?',540,1400,pop(u,.9),84,GRN,WHITE,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
