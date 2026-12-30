import kit
from kit import *
from esc import floor,G
KEY=set('semilla gritando casimiro flexión músculos inglés turista ruido dejó funciona devuelvan horno prisa microondas puerta minuto bizcocho hunde cambios debajo raíces árbol días resultados piedra bote mes hijo rápido pequeño diez minutos año lunes primer día vecino nada meses veinte flexiones alemán riega escarbar pronto'.split())
CHE=hx('6B3A1C');SK2=hx('F4C39C');STR=hx('2E5FB8');BR=hx('8A4B2A');WOOD=hx('C27E45');EARTH=hx('7A4A2B');LEAF=hx('5CC45A');TERR=hx('E07A45');PINK=hx('F58AB0')
_head=kit.head
def bars(c,col=STR):
    for q in(-172,-126,-80,-34):
        a=89 if q<-160 else 99
        rr(c,-a,q,2*a,22,4,col,0)
    c.new_path();c.move_to(-72,-215);c.curve_to(-112,-205,-112,-60,-98,12);c.line_to(98,12);c.curve_to(112,-60,112,-205,72,-215);c.close_path();fs(c,None)
def head2(c,x,y,t,ex=(),**h):
    if 'ray' in ex:bars(c)
    if 'flor' in ex:
        for a,b,q in((-55,-150,YEL),(50,-165,WHITE),(-50,-60,WHITE),(55,-70,YEL),(0,-20,WHITE)):[el(c,a+13*cos(i*1.257),b+13*sin(i*1.257),9,None,q,0) for i in range(5)];el(c,a,b,6,None,RED,0)
    if 'pan' in ex:
        poly(c,[(-62,-212),(62,-212),(34,-150),(0,-118),(-34,-150)],ORG,9)
    _head(c,x,y,t,**h)
    with at(c,x,y,h.get('k',1),h.get('r',0)):
        if 'tupe' in ex:
            for e in(-1,1):rr(c,e*113-15,-60,30,92,12,CHE,8)
            c.new_path();c.move_to(-128,-50);c.curve_to(-160,-130,-150,-215,-60,-225);c.curve_to(-10,-275,120,-275,150,-205);c.curve_to(185,-150,130,-105,95,-112);c.curve_to(125,-95,128,-75,126,-48);c.curve_to(105,-85,80,-95,30,-92);c.curve_to(-40,-88,-95,-95,-128,-50);c.close_path();fs(c,CHE)
            curve(c,(-95,-150),(10,-235),(105,-165),11,hx('A5673A'));curve(c,(-70,-125),(10,-185),(80,-135),9,hx('A5673A'))
        if 'chiva' in ex:
            c.new_path();c.move_to(-24,122);c.curve_to(-26,152,-12,176,0,182);c.curve_to(12,176,26,152,24,122);c.close_path();fs(c,CHE,8)
        if 'paja' in ex:
            el(c,0,-92,205,40,hx('F2D27A'),11);c.new_path();c.move_to(-112,-100);c.curve_to(-105,-235,105,-235,112,-100);c.curve_to(60,-80,-60,-80,-112,-100);c.close_path();fs(c,hx('F2D27A'),10);line(c,[(-106,-118),(-50,-104),(50,-104),(106,-118)],20,RED)
        if 'gor' in ex:
            c.new_path();c.move_to(-122,-60);c.curve_to(-120,-195,120,-195,122,-60);c.close_path();fs(c,TEAL);rr(c,-160,-76,170,30,15,TEAL)
kit.head=head2
LK=dict(skin=SK2,hair=CHE,style='none')
def cas(c,x,y,t,k=1,**h):kit.guy(c,x,y,t,k,**{**dict(shirt=WHITE,pants=hx('B5463C'),tie=False,ex=('ray','pan','tupe','chiva')),**LK,**h})
def tur(c,x,y,t,k=1,**h):kit.guy(c,x,y,t,k,**{**dict(shirt=hx('F2607A'),pants=hx('E3CFA0'),tie=False,ex=('flor','paja'),skin=hx('FFC2AE'),hair=hx('F2C94C'),style='flat',must=True,blush=True),**h})
def vec(c,x,y,t,k=1,**h):kit.guy(c,x,y,t,k,**{**dict(shirt=hx('4E9A4A'),pants=hx('4A5570'),tie=False,skin=hx('A9683F'),hair=hx('E8E8EE'),style='flat',beard=True,ex=()),**h})
def brote(c,x,y,k,t,col=LEAF):
    if k<=0:return
    with at(c,x,y,k,.08*sin(t*3)):
        curve(c,(0,0),(-14,-60),(0,-120),13,hx('3F9A48'),6)
        for e in(-1,1):c.new_path();c.move_to(0,-115);c.curve_to(e*20,-180,e*90,-190,e*120,-160);c.curve_to(e*95,-105,e*40,-95,0,-115);c.close_path();fs(c,col,9)
def tiesto(c,x,y,k,t,face=None,j=0,col=TERR):
    with at(c,x+j,y,k):
        poly(c,[(-130,-190),(130,-190),(95,0),(-95,0)],col,12);el(c,0,-205,140,26,EARTH,10);rr(c,-155,-215,310,56,16,col,12);el(c,0,-212,128,17,EARTH,8)
        if face:
            for e in(-1,1):
                if face=='zen':c.new_path();c.arc(e*42,-108,20,pi*.1,pi*.9);fs(c,None,8)
                else:el(c,e*42,-108,26,30 if face!='susto' else 36,WHITE,8);el(c,e*42+(8*sin(t*1.7) if face=='mira' else 0),-104,9,None,INK,0)
            if face=='susto':el(c,0,-48,16,20,hx('7A1F2B'),7)
            elif face=='mira':line(c,[(-20,-52),(20,-52)],8)
            else:c.new_path();c.arc(0,-68,26,pi*.15,pi*.85);fs(c,None,8)
def regadera(c,x,y,k,r,t,on=True,F=130):
    if on:
        for i in range(12):
            q=(t*1.9+i/12)%1;a=x+k*(-190-60*q-(i%4)*16);line(c,[(a,y+k*(20+q*F)),(a-5,y+k*(46+q*F))],8,hx('3C9BDC'))
    with at(c,x,y,k,r):
        line(c,[(-70,50),(-190,-50)],44);line(c,[(-70,50),(-190,-50)],24,TEAL);poly(c,[(-225,-60),(-170,-105),(-150,-40),(-190,-10)],YEL,9);c.new_path();c.arc(60,-60,70,pi,2*pi+.6);fs(c,None,34);c.new_path();c.arc(60,-60,70,pi,2*pi+.6);fs(c,None,16,TEAL);rr(c,-80,-60,170,170,24,TEAL,12)
def flexion(c,x,y,k,t,q,**h):
    """q 0=arriba 1=abajo; cabeza a la izquierda"""
    with at(c,x,y,k):
        hh=lerp(230,120,q);a=math.atan2(hh-60,470)
        shadow(c,40,6,330)
        with at(c,-150,-hh,1,a):
            for e in(0,1):limb(c,(250,10+e*8),(505,20+e*8),0,38,hx('B5463C'))
            rr(c,480,-6,44,86,18,hx('3A2A2A'),9)
            rr(c,-50,-85,320,165,70,WHITE,11);c.save();c.new_path();c.rectangle(-42,-80,300,154);c.clip();[rr(c,20+i*52,-90,24,175,0,STR,0) for i in range(5)];c.restore();rr(c,-50,-85,320,165,70,None,11)
        limb(c,(-110,-hh+10),(-140,-14),lerp(6,75,q),36,WHITE);el(c,-140,-16,32,24,SK2,9)
        poly(c,[(-190,-hh-70),(-120,-hh-78),(-110,-hh+55),(-160,-hh+40)],ORG,9)
        head2(c,-250,-hh-85,t,**{**dict(ex=('tupe','chiva'),r=-.12),**LK,**h})
    return hh
def pesa(c,x,y,k,r=0):
    with at(c,x,y,k,r):line(c,[(-90,0),(90,0)],30);line(c,[(-90,0),(90,0)],14,GREY);[rr(c,e*105-26,-62,52,124,12,hx('4A4F5C'),10) for e in(-1,1)]
def s1(c,t,s):
    m=t>=s[1];bg(c,hx('F2553D') if m else hx('35B6E0'),hx('FFC07A') if m else hx('D6F5E4'));rays(c,540,1000,WHITE,t,al=.16);floor(c,hx('A83224') if m else hx('2E8C6A'))
    if not m:
        shadow(c,720,G,230);cas(c,740,G,t,1.05,L=(-130,-190),R=(-10,-150),bR=60,eyes='happy',mouth='grin');tiesto(c,300,G,1.05,t,'zen');regadera(c,560,1010,.95,-.35,t)
    else:
        u=t-s[1];j=9*sin(t*60);cas(c,760,G,t,1.1,lean=-.14,L=(-150,-235),R=(-60,-190),bR=60,eyes='angry',mouth='talk',look=(-.8,.4),sweat=True,hr=-.05)
        x,y=520,1000;poly(c,[(x+75,y-32),(x+75,y+18),(x-120,y+95),(x-120,y-130)],YEL,12);el(c,x-120,y-18,34,112,hx('D99A1E'),10)
        for i in range(3):q=(t*2.2+i/3)%1;c.new_path();c.arc(x-120,y,90+q*230,pi*.78,pi*1.1);fs(c,None,16*(1-q)+4,WHITE)
        tiesto(c,240,G,1.05,t,'susto',j);label(c,'¡CRECEEE!',330,640,pop(u,.1)*(1+.04*sin(t*30)),120,WHITE,RED,-.08)
    title(c,'LO QUIERES TODO...','¡PARA AYER!',92,118)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('8A5BE0'),hx('E0C8FF'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('5A32A0'));shadow(c,540,G,220);cas(c,540,G,t,1.2,L=(-110,-60),R=(140,-330+14*sin(t*12)),bR=60,eyes='open',mouth='grin');label(c,'CASIMIRO',540,300,pop(t,.12),150,YEL,INK,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('FFB52E'),hx('FFEBB0'));dots(c,hx('FFC75A'));floor(c,hx('C96F1E'),1250);q=.5-.5*cos(min(u,2.0)/2.0*2*pi);rr(c,60,1290,960,100,30,hx('3DB8A8'))
        flexion(c,570,1360,1.12,t,q,eyes='angry' if u<1.7 else 'happy',mouth='wavy' if u<1.7 else 'grin',sweat=True)
        rr(c,560,390,440,310,30,INK,12);text(c,'FLEXIONES',780,455,66,WHITE);text(c,'1' if u>1.7 else '0',780,590,190*(1 if u<1.7 else pop(u,1.7)+.001),GRN if u>1.7 else GREY)
        if u>1.7:
            for i in range(26):a=i*2.4;d=(u-1.7)*(500+i*22);el(c,540+d*cos(a),620+d*sin(a)+500*(u-1.7)**2,14,None,[RED,GRN,WHITE,PINK][i%4],5)
        label(c,'LUNES, 9:00',540,260,pop(u,.1),110,RED,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('3FC0B0'),hx('D0F5EA'));floor(c,hx('1E7F74'));rr(c,520,480,500,930,40,hx('D99A3A'),14);rr(c,560,520,420,850,24,hx('DDF4FF'),9)
        c.save();c.new_path();c.rectangle(566,526,408,838);c.clip();line(c,[(560,900),(900,520)],36,(1,1,1,.7));cas(c,785,1350,t,.82,L=(-170,-300),R=(170,-300),bL=-70,bR=70,eyes='half',mouth='line',look=(-.8,-.2));c.restore()
        cas(c,250,G,t,1.0,R=(135,-330),bR=80,L=(-110,-50),eyes='wide',mouth='smile',look=(.9,0))
        X=250+lerp(140,175,.5+.5*sin(t*3));line(c,[(X+20,1000),(X-30,1130)],34);line(c,[(X+20,1000),(X-30,1130)],16,BR);el(c,X+40,930,95,None,(.85,.97,1,.55),18)
        bubble(c,770,620,330,130,(0,120),'¿Hola?',pop(u,.9),80);label(c,'LUNES, 17:00',540,260,pop(u,.1),110,RED,WHITE,-.03)
def libro(c,x,y,k,s='INGLÉS',r=0):
    with at(c,x,y,k,r):rr(c,-135,-95,270,190,14,hx('3C6FD9'),11);rr(c,-122,-82,16,164,4,WHITE,6);text(c,s,14,0,62,WHITE,maxw=210)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('2E7FD0'),hx('C4E4FF'));floor(c,hx('1B4F8C'),1240);clock(c,840,640,150,t*.4,t*4,WHITE,YEL);cas(c,480,1330,t,1.1,L=(-70,-110),R=(80,-110),eyes='open',mouth='talk',look=(.1,.8),glasses=True)
        for i,(w,a) in enumerate((('yes',.5),('the cat',.9),('hello',1.3),('apple',1.7))):
            q=cl((t-a)/1.2);
            if 0<q<1:text(c,w,[190,880,200,890][i],[1000,1040,960,1160][i]-q*160,80,YEL,9)
        rr(c,60,1190,960,64,16,WOOD);libro(c,480,1165,1.15)
        for i in range(8):rr(c,150+i*0,1190,1,1,1,None,0) if 0 else None
        label(c,'MARTES: 10 MINUTOS',540,280,pop(t,.1),94,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FF9ABF'),hx('FFE3C9'))
        for i in range(5):rr(c,i*230-30,520+(i*97)%200,210,900,8,[hx('F2C06B'),hx('E88F6B'),hx('8FCBC0')][i%3],9);[rr(c,i*230+20+a*70,600+(i*97)%200+b*130,44,66,6,hx('FFF3C4'),7) for a in(0,1) for b in(0,1,2)]
        floor(c,hx('9C5A7A'));tur(c,810,G,t,1.0,flip=-1,L=(-60,-60),R=(130,-330+20*sin(t*12)) if u<1.9 else (90,-250),bR=60,eyes='happy' if u<1.9 else 'wide',mouth='grin' if u<1.9 else 'o',look=(.8,0),hy=0 if u<1.9 else -8)
        cas(c,290,G,t,1.0,L=(-110,-50),R=(130,-300) if u<1.9 else(60,-120),bR=60,eyes='open' if u<1.9 else 'wide',mouth='smile' if u<1.9 else 'wavy',look=(.8,0),sweat=u>1.9)
        rr(c,745,1130,130,90,14,INK,8);el(c,810,1175,32,None,hx('8FD3F5'),8)
        if u<1.9:bubble(c,780,560,360,150,(20,130),'Hello!',pop(u,.3),92)
        else:bubble(c,400,570,620,220,(-80,150),'¡GRBLFFF!',pop(u,1.9)*(1+.03*sin(t*40)),128,YEL,RED,.04)
        label(c,'MIÉRCOLES',540,270,pop(u,.1),120,RED,WHITE,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('5A6480'),hx('B9C2D6'));floor(c,hx('3A4258'));cas(c,480,G,t,1.15,L=(-110,-40),R=(150,-300),bR=50,eyes='half',mouth='frown')
        x,y=480+1.15*150,G-1.15*450;a=.12*sin(t*6);line(c,[(x-20,y+90),(x+40,y-250)],26);line(c,[(x-20,y+90),(x+40,y-250)],12,BR);p=[(x+40,y-250)]+[(x+40+i*50,y-250+20*sin(t*8-i)) for i in range(1,6)]+[(x+20+i*50,y-90+20*sin(t*8-i)) for i in range(5,0,-1)]+[(x+14,y-90)];poly(c,p,WHITE,11)
        label(c,'JUEVES: ME RINDO',540,280,pop(t,.1),104,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F2C84B'),hx('FFF1BF'));floor(c,hx('B07A1E'));rr(c,130,330,820,150,20,NAVY,12);text(c,'DEVOLUCIONES',540,405,104,YEL)
        for e in(-1,1):line(c,[(540+e*330,130),(540+e*330,330)],9)
        kit.guy(c,790,1290,t,1.0,legs='none',flip=-1,shirt=hx('7A4FC0'),tie=True,ex=(),skin=hx('8A5634'),hair=INK,style='melena',glasses=True,eyes='half' if u<2.2 else 'wide',mouth='line' if u<2.2 else 'o',L=(-60,-130),R=(80,-130),look=(.7,.3))
        cas(c,270,G,t,.96,L=(-110,-60),R=(150,-215-10*abs(sin(t*9))),bR=40,eyes='angry',mouth='talk',look=(.8,0))
        rr(c,430,1130,640,290,16,WOOD);rr(c,400,1095,700,60,14,BR)
        with at(c,590,1095,pop(u,.15),.03*sin(t*8)):rr(c,-110,-170,220,170,10,hx('D9A566'),11);rr(c,-110,-120,220,34,0,hx('F2D9A8'),6);text(c,'1 FLEXIÓN',0,-45,56,INK,maxw=195)
        if u>2.4:
            with at(c,820,1240,pop(u,2.4),-.05):rr(c,-210,-55,420,110,10,WHITE,9);text(c,'¿CON TICKET?',0,0,66,RED,maxw=380)
        bubble(c,350,585,500,140,(-60,115),'¡NO FUNCIONA!',pop(u,.5),70)
def horno(c,x,y,k,t,op,fn=None,txt=None):
    with at(c,x,y,k):
        rr(c,-300,-640,600,640,34,hx('F0F2F7'),14);rr(c,-300,-640,600,120,34,hx('D94F4F'),12);[(el(c,-210+i*95,-580,30,None,WHITE,9),line(c,[(-210+i*95,-580),(-210+i*95+22*sin(i+t),-580-22*cos(i+t))],8)) for i in range(3)];rr(c,90,-615,170,70,10,INK,8)
        if txt:text(c,txt,175,-580,46,GRN,maxw=150)
        rr(c,-250,-480,500,400,22,hx('5A2A1E'),12)
        c.save();c.new_path();c.rectangle(-244,-474,488,388);c.clip();el(c,0,-90,330,220,(1,.55,.15,.75),0)
        if fn:fn()
        c.restore();line(c,[(-240,-105),(240,-105)],9,GREY)
        if op<.98:
            h=400*(1-op);rr(c,-250,-80-h,500,h,min(22,h/2),(.35,.45,.55,.45),12);line(c,[(-170,-80-h+40*(1-op)),(170,-80-h+40*(1-op))],24)
        if op>.02:w=op*150;poly(c,[(-250,-80),(250,-80),(250+w*.4,-80+w),(-250-w*.4,-80+w)],hx('C9CEDA'),12)
def bizcocho(c,x,y,k,t,sag,face):
    with at(c,x,y,k):
        c.new_path();c.move_to(-165,-90);c.curve_to(-170,-190+60*sag,-90,-215+70*sag,0,-225+190*sag);c.curve_to(90,-215+70*sag,170,-190+60*sag,165,-90);c.close_path();fs(c,hx('F0B55A'),11);poly(c,[(-180,-105),(180,-105),(150,0),(-150,0)],hx('B8C0D0'),11)
        for e in(-1,1):
            el(c,e*48,-62,24,30,WHITE,8);el(c,e*48+(-8 if face=='mira' else 0),-58,8,None,INK,0)
        c.new_path();c.arc(0,-12 if face!='triste' else -4,16,1.15*pi,1.85*pi);fs(c,None,7)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('E85A8A'),hx('FFD0DD'));floor(c,hx('9A2E58'))
        for i in range(6):clock(c,150+(i%2)*780,560+(i//2)*260,95,t*2+i,t*9+i,WHITE,[YEL,TEAL,ORG][i%3])
        cas(c,540,G,t,1.15,L=(120,-200),R=(105,-100),bL=60,bR=-60,eyes='wide',mouth='wavy',look=(.5,.7),sweat=True);label(c,'¿QUÉ LE PASA?',540,270,pop(t,.1),116,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('46B8D8'),hx('D8F6F2'));[line(c,[(0,i*150),(W,i*150)],5,(1,1,1,.35)) for i in range(13)];floor(c,hx('2A7A94'))
        horno(c,280,G,.78,t,0,None,'6 MESES');label(c,'HORNO',280,800,pop(u,.55),90,ORG,WHITE,-.04)
        rr(c,560,1130,500,270,14,WOOD);rr(c,540,1100,540,56,14,BR);j=6*sin(t*50)
        with at(c,810+j,1100):
            rr(c,-240,-290,480,290,26,hx('3A3F55'),13);rr(c,-210,-255,300,220,18,(1,.9,.45),9)
            with at(c,-60,-60,abs(cos(t*5))+.05,0,1):poly(c,[(-50,-130),(50,-130),(34,-60),(-34,-60)],YEL,8);line(c,[(0,-60),(0,-20)],16);rr(c,-40,-25,80,20,6,BR,6)
            rr(c,112,-250,106,60,8,INK,6);text(c,f'0:{max(0,30-int(u*9)):02d}',165,-220,46,GRN);[el(c,140+(i%2)*50,-150+(i//2)*46,14,None,GREY,6) for i in range(6)]
        cas(c,850,810,t,.62,legs='none',L=(-110,-60),R=(95,-60),eyes='wide',mouth='grin',look=(0,.8)) if 0 else None
        with at(c,790,690+8*sin(t*20)):head2(c,0,0,t,ex=('tupe','chiva'),eyes='wide',mouth='grin',look=(0,.9),k=.95,**LK)
        [el(c,790+e*150,800,28,None,SK2,9) for e in(-1,1)]
        label(c,'CON PRISA DE MICROONDAS',540,270,pop(u,1.4),76,RED,WHITE,-.03)
def s6(c,t,s):
    if t<s[1]:
        op=cl(1.3*abs(sin(t*2.6))-.15);bg(c,hx('FFA94D'),hx('FFE7C2'));dots(c,hx('FFBC73'));floor(c,hx('B8602A'));horno(c,640,G,1.15,t,op,lambda:bizcocho(c,0,-105,1.05,t,.35*cl(t/3),'mira'),'¡OTRA!')
        cas(c,175,G,t,1.0,lean=.1+.1*op,L=(-60,-50),R=(170,-150+60*op),bR=30,eyes='wide',mouth='o' if op>.5 else 'smile',look=(.9,.2));n=1+int(t*2.6/pi+.4)
        bubble(c,790,480,420,140,(-110,140),'¡Cierraaa!',pop(t,.8),82);label(c,f'¿YA? ¿YA? ¿YA?',540,260,pop(t,.1)*(1+.02*sin(t*20)),110,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('4C4A78'),hx('A9A4CC'));floor(c,hx('2C2A50'));q=ease(u,.25,.8);rr(c,560,1130,470,280,14,WOOD);rr(c,530,1100,530,56,14,BR);bizcocho(c,795,1100,1.35,t,.35+.65*q,'triste')
        k=ease(u,1.15,.7);
        with at(c,280,G,1+.22*k,0,1-.42*k):cas(c,0,0,t,1.1,L=(-120,-30),R=(120,-30),eyes='half',mouth='frown',look=(0,.6))
        for i in range(3):p=(t*.7+i/3)%1;c.new_path();a=720+i*75;c.move_to(a,850-p*150);c.curve_to(a+30,825-p*150,a-30,790-p*150,a,765-p*150);fs(c,None,9,(1,1,1,1-p))
        label(c,'PFFFFF...',680,560,pop(u,.35),130,WHITE,INK,-.06)
def raiz(c,x,y,q,t):
    P=[((0,0),(-60,120),(-20,420)),((-10,90),(-190,120),(-330,300)),((0,110),(180,130),(340,280)),((-15,220),(-130,260),(-210,430)),((-10,240),(120,280),(200,440)),((-250,210),(-330,200),(-440,230)),((240,190),(330,180),(440,220))]
    for i,(a,b,d) in enumerate(P):
        k=cl(q*1.6-i*.1)
        if k<=0:continue
        b=(lerp(a[0],b[0],k),lerp(a[1],b[1],k));d=(lerp(a[0],d[0],k),lerp(a[1],d[1],k));w=[44,34,34,24,24,20,20][i]
        curve(c,(x+a[0],y+a[1]),(x+b[0],y+b[1]),(x+d[0],y+d[1]),w,hx('E8C08A'),7)
def lombriz(c,x,y,k,t):
    with at(c,x,y,k):
        p=[(i*22,18*sin(i*.7+t*7)) for i in range(8)];line(c,p,56);line(c,p,38,PINK);hx_,hy=p[-1];el(c,hx_+14,hy-14,42,None,PINK,9)
        for e in(0,1):el(c,hx_+8+e*26,hy-20,12,15,WHITE,5);el(c,hx_+11+e*26,hy-18,5,None,INK,0)
        c.new_path();c.arc(hx_+14,hy-36,42,pi,2*pi);c.close_path();fs(c,YEL,9);line(c,[(hx_-36,hy-36),(hx_+66,hy-36)],12)
def s7(c,t,s):
    m=t>=s[1];u=t-s[1];w=.05*sin(t*5) if m else 0
    bg(c,hx('8A9BC0') if m else hx('8FD8F5'),hx('E3F8FF'));y0=900
    if m:
        for i in range(8):x=(i*230+t*900)%1500-250;line(c,[(x,430+(i*83)%430),(x+170,430+(i*83)%430)],11,(1,1,1,.75))
    else:el(c,870,520,80,None,YEL);cloud(c,220+t*14,560,.7,WHITE,8)
    floor(c,EARTH,y0);rr(c,-30,y0-24,1140,56,10,LEAF,10)
    for i in range(16):el(c,(i*271)%1080,1010+(i*163)%450,16+(i%3)*8,14,hx('5C3520'),0)
    if not m:
        brote(c,540,y0-20,.55,t);raiz(c,540,y0+30,.55*ease(t,.3,2.0),t);lombriz(c,60+60*t,1330,1,t);lombriz(c,790-30*t,1290,.85,t+1);label(c,'AQUÍ ARRIBA: NADA',540,280,pop(t,.1),94,GREY,WHITE,-.03);label(c,'AQUÍ ABAJO: ¡OBRAS!',540,1440,pop(t,1.0),84,YEL,INK,.03) if t<9 else None
    else:
        raiz(c,540,y0+30,.55+.45*ease(u,0,.8),t);k=pop(u,.02,.5)
        with at(c,540,y0-15,k,w):
            poly(c,[(-48,0),(48,0),(32,-260),(-32,-260)],BR,12)
            B=[(-140,-300,95),(0,-390,120),(140,-300,95),(-70,-270,85),(75,-270,85)]
            [el(c,*a,None,INK,22) for a in B];[el(c,*a,None,hx('4FB85A'),0) for a in B]
            for a,b in((-140,-300),(20,-400),(130,-280),(-20,-290)):el(c,a,b,22,None,RED,7)
        label(c,'¡FIUUUU!',185,770,pop(u,.5),58,WHITE,INK,-.08);label(c,'LO QUE NO SE VE, SUJETA',540,270,pop(u,1.2),78,GRN,WHITE,-.03)
def piedra(c,x,y,r,i,cara=True):
    el(c,x,y,r*1.15,r*.85,[hx('A9B4C8'),hx('E0A98A'),hx('8FC0B0'),hx('C9A8D8')][i%4],8)
    if cara:[el(c,x+e*r*.35,y-r*.1,5,None,INK,0) for e in(-1,1)];c.new_path();c.arc(x,y+r*.12,r*.25,.15*pi,.85*pi);fs(c,None,5)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('3E8EDB'),hx('CFE8FF'));rays(c,540,900,WHITE,t,al=.14);floor(c,hx('22599A'));a=1.9
        cas(c,540,G,t,1.0,L=(-230,-300),R=(230,-300),bL=-40,bR=40,eyes='open',mouth='talk',look=(-.8 if t<a+.7 else .8,-.2))
        for e,s1_,s2_,z in((-1,'DÍAS','CUMPLIDOS',a-.3),(1,'RESUL-','TADOS',a+.5)):
            x=540+e*325;k=pop(t,.4 if e<0 else .7)
            if k>0:
                with at(c,x,740,k,e*.04):rr(c,-185,-190,370,330,24,WHITE,12);text(c,s1_,0,-110,78,INK,maxw=320);text(c,s2_,0,-30,62,INK,maxw=320)
        tick(c,215,805,42,pop(t,a),40);X_(c,865,805,38,pop(t,a+1.0),42);label(c,'1. CUENTA DÍAS',540,290,pop(t,1.0),110,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F2A03D'),hx('FFE9BF'));floor(c,hx('A8601E'),1250);cas(c,230,1400,t,1.05,L=(-100,-60),R=(210,-440),bR=60,eyes='happy',mouth='grin',look=(.8,0))
        x=680;rr(c,x-250,1260,560,60,14,BR);rr(c,x-190,760,380,500,60,(.85,.96,1,.55),14)
        P=[(-110,1200),(-20,1205),(75,1200),(135,1190),(-65,1130),(30,1132),(110,1120),(-125,1125),(-20,1062),(70,1055),(-100,1050)]
        for i,(a,b) in enumerate(P):piedra(c,x+a,b,44,i) if i<9 or u>.8+(i-9)*.8 else None
        for i in(9,10):
            q=cl((u-.3-(i-9)*.8)/.5)
            if 0<q<1:piedra(c,x+lerp(-210,P[i][0],q),lerp(700,P[i][1],q*q),44,i)
        rr(c,x-150,730,300,46,16,None,13);rr(c,x-120,880,240,96,10,WHITE,8);text(c,'MIS DÍAS',x,928,56,INK,maxw=215);label(c,'¡CLONC!',800,560,pop(u,.85),110,YEL,INK,.06)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('2B3170'),hx('7A78C0'));el(c,860,520,85,None,hx('FFF1B8'));[spark(c,(i*271)%1080,400+(i*173)%450,9+(i%3)*4,WHITE,0) for i in range(12)];floor(c,hx('3FA06A'),1330)
        for x in(110,970):rr(c,x-30,760,60,640,16,BR)
        a=.05*sin(t*2.4);c.new_path();c.move_to(110,860);c.curve_to(300,1280,780,1280,970,860);c.curve_to(780,1130,300,1130,110,860);c.close_path();fs(c,ORG,13)
        with at(c,540,1040,1,a):
            rr(c,-140,-150,280,260,70,YEL,13);
            for e in(-1,1):c.new_path();c.arc(e*52,-50,24,.1*pi,.9*pi);fs(c,None,10)
            el(c,0,20,18+5*sin(t*3),20+5*sin(t*3),hx('7A1F2B'),8)
        c.new_path();c.move_to(130,905);c.curve_to(300,1300,780,1300,950,905);c.curve_to(780,1210,300,1210,130,905);c.close_path();fs(c,ORG,13)
        with at(c,640,1130,1,-.5+a):rr(c,0,-27,330,54,4,hx('FFF3B0'),10);[line(c,[(30+i*30,-25),(30+i*30,-2 if i%2 else 10)],7) for i in range(10)];rr(c,318,-40,22,80,6,GREY,9)
        for i in range(3):p=(t*.6+i/3)%1;text(c,'z',680+p*110,880-p*230,60+p*60,WHITE,8)
        label(c,'NO MOLESTAR',540,1390,pop(t,.7),80,WHITE,INK,.02);label(c,'2. UNA VEZ AL MES',540,270,pop(t,.1),104,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F7D04A'),hx('FFF3C2'));dots(c,hx('FADB70'));floor(c,hx('C08A2A'));x=770
        for e in(-1,1):line(c,[(x+e*110,1180),(x+e*170,G+10)],44);line(c,[(x+e*110,1180),(x+e*170,G+10)],24,WOOD)
        rr(c,x-150,820,300,370,50,TEAL);rr(c,x-90,1010,180,150,50,PINK);head2(c,x,930,t,eyes='half',mouth='line',look=(-.8,0),k=.95,skin=SK2,hair=CHE,style='none');curve(c,(x,803),(x+50,740),(x+5,730),13,CHE,5)
        rr(c,x-210,1140,420,56,18,WHITE);el(c,x+80,1120,62,22,hx('BDE8FF'),8);el(c,x+80,1108,40,16,ORG,6)
        l=30*ease(u,.5,1.5);cas(c,250+l,G,t,1.05,lean=.12,L=(100,-335),R=(170,-335),bL=70,bR=60,eyes='wide',mouth='line',look=(.9,0),front='')
        hx0=250+l+75;hy=G-1.05*475
        for e in(0,1):rr(c,hx0+e*2,hy-40+e*46,150,46,12,hx('3A3F4F'),9);el(c,hx0+152,hy-17+e*46,16,26,hx('8FD3F5'),7)
        el(c,hx0+60,hy+66,28,None,SK2,9)
        bubble(c,330,540,360,140,(-10,120),'¿Ya? ¿Ya?',pop(u,.35),76);label(c,'+0 CM',800,600,pop(u,1.6),110,RED,WHITE,.05)
        label(c,'NO CRECE POR MIRARLO',540,270,pop(u,1.0),84,INK,WHITE,-.03)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('9C6BE8'),hx('E9D6FF'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('5F36A8'));q=.5+.5*sin(t*9);cas(c,500,G,t,1.15,L=(-110,-50),R=(175,-230-90*q),bR=50,eyes='happy',mouth='grin',look=(.8,0));pesa(c,500+1.15*175,G-1.15*(150+262+90*q),.5);label(c,'3. HAZLO PEQUEÑO',540,280,pop(t,.1),104,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('6FCF7A'),hx('D4F5C4'));c.new_path();c.rectangle(-20,960,1140,1100);fs(c,hx('F27A6A'),14)
        line(c,[(0,905),(W,905)],14,hx('3F9A48'));x=250+190*u
        for i in range(12):
            if 60+i*88<x:tick(c,60+i*88,440,17,1,20)
        cas(c,x if x<800 else 800,895,t,.58,legs='walk',spd=11,L=(-100,-90),R=(100,-90),eyes='happy',mouth='grin');label(c,'10 MIN CADA DÍA',540,250,pop(u,.15),96,WHITE,INK,-.02)
        k=ease(u,1.8,.7)
        if u>1.4:
            floor(c,hx('A83A34'),1370);c.new_path();c.move_to(180,1420);c.curve_to(230,1330,400,1290,560,1330);c.curve_to(760,1280,880,1350,930,1420);c.close_path();fs(c,WHITE,12)
            for i in range(4):curve(c,(330+i*110,1330),(320+i*110,1370),(335+i*110,1412),20,STR)
            with at(c,540,1290,1.05,.12*sin(t*2),.62+.1*sin(t*3)):head2(c,0,0,t,ex=('tupe','chiva'),eyes='half',mouth='wavy',sweat=True,**LK)
            [el(c,540+e*330,1395,34,20,SK2,9) for e in(-1,1)]
        label(c,'5 HORAS UN LUNES',540,1035,pop(u,1.75),84,INK,WHITE,.02)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('2FB5A2'),hx('CFF5E8'));floor(c,hx('1A7568'))
        with at(c,285,900,pop(t,.35),-.04):
            rr(c,-215,-330,430,660,16,WOOD,13);rr(c,-180,-295,360,530,8,hx('C9CEDA'),9);c.save();c.new_path();c.rectangle(-176,-290,352,520);c.clip();cas(c,0,330,t,.78,L=(-105,-30),R=(105,-30),eyes='half',mouth='frown',look=(0,.5));c.restore();text(c,'DÍA 1',0,282,72,WHITE,7)
        cas(c,780,G,t,1.1,L=(-160,-250),R=(170,-290),bL=-70,bR=70,eyes='happy',mouth='grin');label(c,'4. CONTRA TU DÍA 1',540,270,pop(t,.1),100,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('7CC8F0'),hx('E8F8FF'));floor(c,hx('5FB85A'),1200);[rr(c,528,900+0*i,30,440,8,WHITE,9) for i in(0,)]
        x,y=800,1290;[el(c,x+a*95,y-170,b,215,ORG,12) for a,b in((-1.6,110),(1.6,110),(-.8,120),(.8,120),(0,125))];poly(c,[(x-25,y-375),(x+25,y-375),(x+45,y-450),(x+5,y-440)],hx('3F9A48'),10);vec(c,x,y-370,t,.72,L=(-120,-60),R=(130,-280),bR=50,eyes='happy',mouth='grin')
        cas(c,270,G,t,1.0,L=(-100,-50),R=(60,-120),eyes='wide',mouth='wavy',look=(.9,-.7),sweat=True);tiesto(c,455,G,.55,t,'mira');brote(c,455,G-112,.4,t)
        label(c,'20 AÑOS',830,1440,pop(u,.9),84,YEL,INK,.02);label(c,'NO CONTRA EL VECINO',540,270,pop(u,.1),88,RED,WHITE,-.03)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('F58A4B'),hx('FFE0A8'));rays(c,540,850,WHITE,t,al=.22);floor(c,hx('B0502A'));cas(c,540,G,t,1.2,L=(70,-215),R=(-60,-190),bL=60,bR=60,eyes='angry',mouth='smile',brow=8);label(c,'OTRA VEZ',540,290,pop(t,.12),150,YEL,INK,-.04)
    else:
        u=t-s[1];n=0 if u<1.6 else 1 if u<3.45 else 2;v=u-[0,1.6,3.45][n];bg(c,[hx('5AA8E8'),hx('E888B0'),hx('46BE8E')][n],[hx('D6ECFF'),hx('FFE0EC'),hx('DDF8E0')][n]);floor(c,[hx('2F6BA8'),hx('A04A74'),hx('22785A')][n])
        tiesto(c,330,G,1.35,t,'mira' if n<2 else 'feliz')
        if n==0:cas(c,800,G,t,1.0,flip=-1,L=(-100,-50),R=(110,-120),eyes='open',mouth='smile',look=(.8,.4))
        elif n==1:
            cas(c,810,G,t,1.0,flip=-1,L=(-60,-130),R=(48,-228),bR=70,eyes='half',mouth='line',look=(.8,.5))
            q=t*2.4;c.new_path();el(c,330+150*sin(q),1010+60*cos(q*1.7),16,13,INK,0);[el(c,330+150*sin(q)+e*12,1000+60*cos(q*1.7),12,8,(1,1,1,.9),4) for e in(-1,1)]
        else:
            brote(c,330,G-285,.12+.16*ease(v,.8,1.4),t);cas(c,810,G,t,1.0,flip=-1,lean=.1,L=(-120,-300),R=(170,-255),bR=30,bL=-60,eyes='wide',mouth='grin',look=(.8,.4));x=330
            line(c,[(x+85,1130),(640,1165)],36);line(c,[(x+85,1130),(640,1165)],18,BR);el(c,x,1060,125,None,(.9,1,1,.35),20);brote(c,x,1130,.12+.62*ease(v,.8,1.4),t)
        label(c,f'SEMANA {n+1}',540,290,pop(v,.02,.25),130,WHITE,INK,-.03);label(c,['NADA','NADA (x2)','¡CASI NADA!'][n],320,640,pop(v,.9 if n<2 else 1.3,.25),84,[GREY,GREY,GRN][n],WHITE,.03)
def pajaro(c,x,y,k,t):
    with at(c,x,y,k):
        for e in(-1,1):line(c,[(e*16,30),(e*16,62)],9,ORG)
        el(c,0,0,58,48,hx('4FB8E8'),10);el(c,44,-34,34,None,hx('4FB8E8'),10);poly(c,[(72,-42),(108,-30),(72,-20)],ORG,7);el(c,50,-40,7,None,INK,0);poly(c,[(-50,-5),(-104,-34),(-98,14)],hx('2F86B8'),8);el(c,-6,4,28,20,hx('9ADCF7'),7)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('3C9BE8'),hx('D4F0FF'));el(c,880,560,95,None,YEL);cloud(c,200,560,.7,WHITE,8);floor(c,hx('4FAE5A'),1200);v=t*2.5;q=.5-.5*cos(v*2*pi);rr(c,60,1310,960,90,30,hx('8A5BE0'))
        hh=flexion(c,520,1370,1.2,t,q,eyes='happy',mouth='grin');pajaro(c,600,1370-1.2*(hh+75),1.1,t)
        n=min(20,14+int(v));rr(c,310,400,460,300,30,INK,12);text(c,'FLEXIONES',540,465,66,WHITE);text(c,str(n),540,595,180,GRN);label(c,'6 MESES DESPUÉS',540,260,pop(t,.1),104,RED,WHITE,-.03)
    else:
        u=t-s[1];r=u>2.05;bg(c,hx('FFC45A'),hx('FFEFC9'))
        for i in range(5):rr(c,i*230-60,560+(i*131)%180,205,900,8,[hx('E88F6B'),hx('8FCBC0'),hx('C9A8D8')][i%3],9);[rr(c,i*230-20+a*70,640+(i*131)%180+b*130,44,66,6,hx('FFF3C4'),7) for a in(0,1) for b in(0,1,2)]
        floor(c,hx('B5713F'));tur(c,800,G,t,1.0,flip=-1,L=(-100,-50) if not r else(-150,-190),R=(110,-60) if not r else(150,-190),eyes='half' if not r else 'wide',mouth='line' if not r else 'talk',look=(.8,0));rr(c,735,1130,130,90,14,INK,8);el(c,800,1175,32,None,hx('8FD3F5'),8)
        cas(c,280,G,t,1.0,L=(-110,-60),R=(150,-240+20*sin(t*9)) if not r else(70,-120),bR=50,eyes='happy' if not r else 'wide',mouth='talk' if not r else 'wavy',look=(.8,0),sweat=r)
        if not r:bubble(c,390,480,660,260,(-90,240),'How are you,\nmy friend?',pop(u,.15),92)
        else:bubble(c,650,480,740,260,(120,220),'Entschuldigung,\nwas?',pop(u,2.05),88,YEL)
        if r:label(c,'ERA ALEMÁN',540,250,pop(u,2.3),104,RED,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('46C08A'),hx('E4FAD0'));rays(c,320,1000,WHITE,t,al=.2);floor(c,hx('23805A'));shadow(c,740,G,220);tiesto(c,300,G,1.15,t,'zen');brote(c,300,G-240,.7+.75*ease(t,.2,1.4),t);cas(c,800,G,t,1.05,flip=1,L=(-130,-170),R=(-10,-130),bR=60,eyes='happy',mouth='smile');regadera(c,640,1050,.8,-.35,t)
        label(c,'RIEGA. NO ESCARBES.',540,290,pop(t,.2),90,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FF9F5A'),hx('FFE3A8'));el(c,540,760,150,None,hx('FFF0B0'),0);y0=960;x=560+130*u
        q=min(1,u/1.0)
        kit.guy(c,x,y0-8,t,.72,legs='walk',spd=8,L=(-90,-50),R=(90,-50),shirt=hx('5C6BC0'),tie=False,ex=('gor',),skin=hx('C98A5A'),hair=INK,style='none',eyes='half',mouth='frown',look=(.4,.6))
        floor(c,EARTH,y0);rr(c,-30,y0-24,1140,50,10,LEAF,10);[el(c,(i*271)%1080,1080+(i*163)%370,16+(i%3)*8,14,hx('5C3520'),0) for i in range(16) if abs((i*271)%1080-300)>190]
        a=1190-60*ease(u,.3,2.6);raiz(c,300,a+80,.25,t) if 0 else None
        for e in(-1,0,1):curve(c,(300+e*20,a+90),(300+e*50,a+150),(300+e*90,a+210+20*(e==0)),15,hx('E8C08A'),6)
        el(c,300,a+50,76,64,hx('D9A05A'),12);[(el(c,300+e*28,a+42,17,21,WHITE,7),el(c,300+e*28+5,a+36,7,None,INK,0)) for e in(-1,1)];c.new_path();c.arc(300,a+72,16,1.1*pi,1.9*pi);fs(c,None,7);curve(c,(300,a-14),(285,a-60),(300,a-100),15,LEAF,6);[el(c,300+e*24,a-108,26,15,LEAF,8) for e in(-1,1)]
        bubble(c,730,1095,460,150,(-330,125),'¡Espera, ya casi!',pop(u,.9),62);label(c,'¿Y TÚ?',540,230,pop(u,.05)*(1+.02*sin(t*6)),160,YEL,INK,-.04);label(c,'¿QUÉ VAS A DEJAR?',540,1430,pop(u,1.5),84,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
