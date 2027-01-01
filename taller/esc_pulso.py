from kit import *
import kit
from esc import floor,G
KEY=set('pulso bolsa patatas sudando fulgencio nueve migas fuerza ganarle mañana noche negro disciplina albornoz guitarra trastero mando zapatillas caminar alto sofá pasos débil contrario campo cansas truco casa pelear menos primero lejos olla armario segundo vista salón puerta tercero cuesta día fuerte silla escalera pereza ganó vecinos hoy cinco tú quitar'.split())
SK=hx('DB9C6C');HR=hx('4A2413');GI=hx('FBF7EE');ROB=hx('F58AB0');ROD=hx('D85C8A');WOOD=hx('A5653A');SOF=hx('2F9C8C');BAG=hx('FFC928');BAD=hx('E8413C')
_poly=kit.poly;_head=kit.head;MODE=['gi']
def _ropa(c,p,f=None,lw=10,st=INK,close=True):
    if f is YEL and len(p)==7 and p[0]==(-17,-205):
        r=MODE[0]=='rob'
        _poly(c,[(-46,-216),(46,-216),(0,-110)],SK,8)
        if r:
            for e in(-1,1):_poly(c,[(e*40,-220),(e*78,-205),(e*14,-62),(-e*6,-88)],ROD,9)
            rr(c,-106,-62,212,32,14,ROD,9);line(c,[(20,-40),(44,48)],28);line(c,[(20,-40),(44,48)],12,ROD);line(c,[(4,-40),(-10,34)],28);line(c,[(4,-40),(-10,34)],12,ROD);el(c,10,-46,20,17,ROD,8)
        else:
            for e in(1,-1):line(c,[(e*52,-214),(-e*26,-56)],26);line(c,[(e*52,-214),(-e*26,-56)],11,hx('DDD3C0'))
            rr(c,-106,-64,212,40,10,hx('2A2733'),8);_poly(c,[(0,-44),(44,30),(70,18),(22,-50)],hx('2A2733'),8);_poly(c,[(0,-44),(-34,34),(-60,24),(-20,-50)],hx('2A2733'),8);rr(c,-20,-66,40,44,10,hx('3D394A'),8);line(c,[(40,4),(60,-4)],7,YEL)
        return
    _poly(c,p,f,lw,st,close)
def fhead(c,x,y,t,k=1,r=0,**q):
    q={**dict(skin=SK),**q,'style':'none','hair':HR}
    with at(c,x,y,k,r):
        B=[(-165,-30,62),(-180,-115,68),(-140,-205,72),(-62,-262,74),(32,-272,76),(118,-228,74),(176,-140,70),(168,-40,62)]
        for a in B:el(c,*a,None,INK,22)
        for a in B:el(c,*a,None,HR,0)
        el(c,0,-110,170,150,HR,0)
        for a,b in((-120,-200),(-40,-240),(60,-235),(130,-160),(-150,-110)):c.new_path();c.arc(a,b,20,.9*pi,1.9*pi);fs(c,None,7,hx('7A4526'))
    _head(c,x,y,t,k=k,r=r,**q)
    with at(c,x,y,k,r):
        c.new_path();c.move_to(-128,-50);c.curve_to(-130,-190,130,-190,128,-50);c.curve_to(95,-108,-95,-108,-128,-50);c.close_path();fs(c,HR,0)
        c.new_path();c.move_to(-132,-62);c.curve_to(-90,-112,90,-112,132,-62);c.line_to(128,-100);c.curve_to(85,-150,-85,-150,-128,-100);c.close_path();fs(c,RED,9)
        for e in(-1,1):
            c.new_path();c.move_to(0,46);c.curve_to(e*30,36,e*66,48,e*70,80);c.line_to(e*72,128);c.curve_to(e*60,138,e*50,134,e*48,122);c.line_to(e*46,86);c.curve_to(e*40,68,e*20,64,0,64);c.close_path();fs(c,HR,7)
def ful(c,x,y,t,k=1,rob=False,**h):
    kit.poly=_ropa;kit.head=fhead;MODE[0]='rob' if rob else 'gi'
    try:guy(c,x,y,t,k,**{**dict(shirt=ROB if rob else GI,pants=hx('8FC7E8') if rob else hx('EFE7D6'),skin=SK,hair=HR),**h})
    finally:kit.poly=_poly;kit.head=_head
def chip(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):c.new_path();c.move_to(-34,-6);c.curve_to(-20,-40,30,-34,36,-2);c.curve_to(30,30,-26,34,-34,-6);c.close_path();fs(c,hx('FFDF7A'),7);line(c,[(-12,-6),(12,4)],5,hx('E0A63A'))
def bolsa(c,x,y,k,t,cara='chulo',L=(-215,-150),R=(215,-150),legs=True,gafas=False,bL=30,bR=-30,r=0,look=(0,.2),arms=True,ky=None):
    with at(c,x,y,k,r,ky):
        if legs:
            for e in(-1,1):line(c,[(e*60,-70),(e*66,-14)],30);line(c,[(e*60,-70),(e*66,-14)],13,BAD);rr(c,e*70-44,-28,88,36,18,RED,9)
        b=-70+4*sin(t*4)
        Z=lambda yy,s:[(-150+i*25,yy+(12 if i%2 else 0)) for i in range(13)][::s]
        def arm(S,P,bd):limb(c,(S*138,b-210),P,bd,20,BAD);el(c,P[0],P[1],34,None,WHITE,10)
        c.new_path();[c.line_to(*q) for q in Z(b-460,1)];c.curve_to(185,b-320,185,b-120,150,b);[c.line_to(*q) for q in Z(b,-1)];c.curve_to(-185,b-120,-185,b-320,-150,b-460);c.close_path();fs(c,BAG,13)
        for yy in(b-428,b-24):line(c,[(-148,yy),(148,yy)],7)
        c.new_path();c.move_to(-166,b-170);c.line_to(166,b-170);c.line_to(160,b-62);c.line_to(-160,b-62);c.close_path();fs(c,BAD,9);text(c,'PATATAS',0,b-116,70,WHITE,5,maxw=285)
        for e in(-1,1):
            ex,ey=e*52,b-325
            if gafas:continue
            if cara in('zzz','feliz'):
                c.new_path();c.arc(ex,ey+(10 if cara=='feliz' else -8),26,*((1.08*pi,1.92*pi) if cara=='feliz' else (.1*pi,.9*pi)));fs(c,None,10)
            else:
                el(c,ex,ey,36,42,WHITE,8);el(c,ex+look[0]*15,ey+look[1]*16,12,None,INK,0)
                if cara in('chulo','mal'):
                    c.save();c.new_path();c.save();c.translate(ex,ey);c.scale(36,42);c.arc(0,0,1,0,2*pi);c.restore();c.clip();q=0 if cara=='chulo' else e*14;_poly(c,[(ex-50,ey-60),(ex+50,ey-60),(ex+50,ey-6-q),(ex-50,ey-6+q)],hx('EDB51E'),8);c.restore();el(c,ex,ey,36,42,None,8)
                line(c,[(ex-28,ey-58-(12 if e>0 and cara=='chulo' else 0)),(ex+28,ey-58-(12 if e>0 and cara=='chulo' else 0))],11)
        if gafas:
            line(c,[(-95,b-345),(95,b-345)],14)
            for e in(-1,1):rr(c,e*52-44,b-355,88,62,24,INK,8);line(c,[(e*52-18,b-310),(e*52+4,b-340)],7,WHITE)
        c.new_path()
        if cara in('chulo','feliz'):c.arc(16,b-262,42,.08*pi,.8*pi)
        elif cara=='o':el(c,0,b-230,20,26,hx('7A1F2B'),8);c.new_path()
        elif cara=='zzz':el(c,0,b-235,16,16,hx('7A1F2B'),8);c.new_path()
        else:c.arc(0,b-200,38,1.18*pi,1.82*pi)
        fs(c,None,11)
        if arms:arm(-1,L,bL);arm(1,R,bR)
def guitarra(c,x,y,k=1,r=0,cara=False):
    with at(c,x,y,k,r):
        rr(c,-20,-470,40,330,8,hx('5A3420'),10);rr(c,-36,-560,72,100,16,hx('7A4526'),10)
        for i in range(3):
            for e in(-1,1):el(c,e*48,-540+i*30,11,None,CREAM,6)
        for i in range(5):line(c,[(-18,-440+i*55),(18,-440+i*55)],5,GREY)
        for lw in(1,0):
            el(c,0,-130,100,92,None if lw else ORG,24 if lw else 0);el(c,0,30,138,118,None if lw else ORG,24 if lw else 0)
        el(c,0,-50,42,None,hx('4A2413'),9);rr(c,-52,50,104,26,8,hx('5A3420'),8)
        for i in(-1,0,1):line(c,[(i*10,-460),(i*10,55)],3.5,CREAM)
def zapa(c,x,y,k=1,r=0,col=RED,cara=False):
    for d in(0,1):
        with at(c,x+d*70*abs(k),y+d*22*abs(k),k,r,abs(k)):
            c.new_path();c.move_to(-90,0);c.line_to(-90,-95);c.curve_to(-60,-80,-40,-80,-20,-100);c.curve_to(20,-50,70,-55,95,-20);c.line_to(95,0);c.close_path();fs(c,col,10);rr(c,-98,-10,200,28,12,WHITE,9)
            for i in range(3):line(c,[(-8+i*22,-82+i*13),(-26+i*22,-58+i*13)],8,WHITE)
def mando(c,x,y,k=1,r=0):
    with at(c,x,y,k,r):
        rr(c,-58,-180,116,360,34,hx('343044'),11);el(c,0,-130,22,None,RED,7)
        for i in range(4):
            for j in range(3):el(c,-30+j*30,-70+i*38,11,None,[GREY,YEL,GRN,hx('5CC8E8')][i],0)
        rr(c,-30,90,60,60,20,GREY,7)
def sofa(c,x,y,k=1,col=SOF,frente=False):
    d=tuple(v*.8 for v in col)
    with at(c,x,y,k):
        if not frente:rr(c,-330,-430,660,360,80,col,13);line(c,[(0,-410),(0,-180)],8,d)
        else:
            rr(c,-330,-190,660,130,50,col,13);rr(c,-330,-90,660,80,24,d,12)
            for e in(-1,1):rr(c,e*360-62,-290,124,280,58,col,13);rr(c,e*330-20,-16,40,40,8,WOOD,9)
def olla(c,x,y,k=1,t=0,tela=True):
    with at(c,x,y,k):
        for e in(-1,1):el(c,e*175,-120,36,26,None,14)
        rr(c,-165,-190,330,190,34,hx('8E9AAE'),13);rr(c,-180,-222,360,46,20,hx('B5C0D0'),11);el(c,0,-238,28,20,INK,0);line(c,[(-120,-140),(-120,-60)],14,hx('C9D2DE'))
        if tela:
            for a in(0,.5,1):line(c,[(165,-190),(165+130*cos(-a*1.3),-190+130*sin(-a*1.3)-10)],5,WHITE)
            for q in(50,90):c.new_path();c.arc(165,-195,q,-1.35,0);fs(c,None,4,WHITE)
def sudor(c,x,y,n,t,w=300,h=300,k=1):
    for i in range(n):
        q=(t*1.1+i*.37)%1;a=x+w*(((i*.618)%1)-.5)*(1+.5*q);b=y+h*q*q-60*q
        c.new_path();c.move_to(a,b-26*k);c.curve_to(a+28*k,b+12*k,a-28*k,b+12*k,a,b-26*k);fs(c,hx('6EC8F5'),6)
def noche(c,a=hx('141A4A'),b=hx('3A4590'),lx=880,ly=470):
    bg(c,a,b);el(c,lx,ly,85,None,hx('FFF1B8'));el(c,lx+34,ly-22,70,None,a,0)
    for i in range(12):spark(c,(i*271+90)%1080,420+(i*173)%430,9+(i%3)*4,WHITE,0)
def duelo(c,t,q,cara='chulo',bR=(195,-120),extra=None,fe='angry',fm='line',gafas=False):
    """q=0 recto, 1 perdido"""
    j=6*sin(t*38);hxx,hy=615-95*q+j,930+150*q*q+j*.5
    ful(c,215,1590,t,1.45,L=(-80,-30),R=(40,-120),bR=0,front='L',bL=30,eyes=fe,mouth=fm,look=(.9,.2),sweat=True,skin=hx('E58668'),hr=-.05-.08*q,seed=1.1,hand=True)
    bolsa(c,870,1345,1.2,t,cara,L=(-150,-200),R=bR,legs=False,arms=False,look=(-.8,.3),gafas=gafas)
    x,y=870+1.2*bR[0],1345+1.2*bR[1];limb(c,(1030,1010),(x,y),30,24,BAD);el(c,x,y,40,None,WHITE,11)
    rr(c,30,1205,1020,70,18,WOOD,13);rr(c,110,1275,70,300,10,hx('7A4526'),11);rr(c,900,1275,70,300,10,hx('7A4526'),11)
    line(c,[(735,1040),(745,1185),(hxx+14,hy+10)],44);line(c,[(735,1040),(745,1185),(hxx+14,hy+10)],26,BAD)
    line(c,[(325,1085),(465,1185),(hxx-10,hy+20)],78);line(c,[(325,1085),(465,1185),(hxx-10,hy+20)],58,GI)
    el(c,hxx+22,hy-6,50,46,WHITE,11);el(c,hxx-10,hy,54,50,hx('E58668'),12);[line(c,[(hxx-34+i*22,hy-30),(hxx-30+i*22,hy+6)],6) for i in range(3)]
def s1(c,t,s):
    if t<1.25:
        bg(c,hx('D92E4A'),hx('FF9A5A'));rays(c,560,930,YEL,t*2,16,.2,.35);floor(c,hx('7E1730'),1330)
        duelo(c,t,.18+.1*sin(t*6));sudor(c,255,800,6,t,420,260)
        for i in range(4):spark(c,600+130*cos(i*1.6+t*3),900+110*sin(i*1.6+t*3),38,YEL)
        label(c,'VAS PERDIENDO',540,250,1+.03*sin(t*24),124,YEL,INK,-.03)
    elif t<2.4:
        u=t-1.25;bg(c,hx('FF7A3D'),hx('FFC95C'));rays(c,540,1000,WHITE,t*2,18,.2,.3)
        j=7*sin(t*42)
        with at(c,540+j,2090,1):ful(c,0,0,t,2.35,L=(-95,-20),R=(95,-20),eyes='angry' if u<.6 else 'closed',mouth='wavy',skin=hx('E87458'),look=(.9,.1),hr=.04*sin(t*20))
        sudor(c,540,760,14,t,820,620,1.5);label(c,'¡GRRRR!',540,270,pop(u+.15,0,.3)*(1+.04*sin(t*30)),170,RED,WHITE,-.04)
    elif t<s[1]:
        u=t-2.4;bg(c,hx('5A3FC0'),hx('B79CF5'));rays(c,560,930,WHITE,t,16,.2,.18);floor(c,hx('33207E'),1330)
        duelo(c,t,.35+.35*ease(u,0,1.1),'zzz' if u>.55 else 'chulo',(60,-225),None,'wide','wavy')
        for i in range(3):
            q=(u*.8+i/3)%1
            if u>.5:text(c,'z',900+q*80,640-q*230,60+q*60,WHITE,8)
        sudor(c,255,800,8,t,420,260);label(c,'TÚ 0 - PATATAS 1',540,250,pop(u+.15,0,.3),104,INK,YEL,-.02)
    else:
        u=t-s[1];bg(c,hx('1FA8C9'),hx('B8F2F5'));rays(c,540,900,WHITE,t,14,.2,.3);floor(c,hx('F2D08F'),1330)
        bolsa(c,600,1480,1.75,t,'chulo',L=(-235,-330),R=(190,-170),gafas=True,bL=40)
        x,y=600-1.75*235,1480-1.75*330
        line(c,[(x+20,y-70),(x+70,y-190)],16);line(c,[(x+20,y-70),(x+70,y-190)],7,RED);_poly(c,[(x-70,y-90),(x+70,y-90),(x+45,y+80),(x-45,y+80)],hx('FFB04A'),12);el(c,x-62,y-95,38,None,YEL,9);el(c,x,y+40,50,40,WHITE,11)
        if u>1.15:
            k=pop(u,1.15);el(c,250,1010+0,0);el(c,900,560,0)
            with at(c,845,690,k,.12):rr(c,-120,-90,240,180,20,WHITE,12);text(c,'0',0,-22,110,RED);text(c,'GOTAS',0,54,52,INK)
        label(c,'NI SUDA',540,260,pop(u+.15,0,.3),160,RED,WHITE,-.03)
def s2(c,t,s):
    if t<s[1]:
        m=min(9,int(t*3.1));bg(c,hx('F2743B') if t>1.7 else hx('3FA8D8'),hx('FFD08A') if t>1.7 else hx('CDEFFB'));floor(c,hx('8E3A1E') if t>1.7 else hx('22688E'))
        j=(3+5*t)*sin(t*40)*.5
        ful(c,330+j,G,t,1.15,L=(70,-130),R=(95,-60),bL=-30,eyes='wide' if t>1.7 else 'angry',mouth='wavy',look=(1,0),sweat=True,hr=.05*sin(t*22))
        rr(c,620,1180,380,40,12,WOOD,12);rr(c,650,1220,44,180,8,hx('7A4526'),10);rr(c,930,1220,44,180,8,hx('7A4526'),10)
        bolsa(c,810,1200,.85,t,'chulo',L=(-200,-250),R=(200+20*sin(t*10),-400),bR=30,look=(-.9,0))
        label(c,f'MINUTO {m}',690,560,1,110,INK,YEL,.03) if t>.1 else None
        label(c,'AGUANTA...',540,250,1,130,RED if t>1.7 else GRN,WHITE,-.03)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F5B82E'),hx('FFEFB0'));rays(c,540,800,WHITE,t*2,al=.35);floor(c,hx('B0761A'))
        ful(c,540,1500,t,1.4,L=(-130,-420),R=(130,-420),bL=-60,bR=60,eyes='closed',mouth='o',hy=14,hr=.05*sin(t*14))
        with at(c,540,610,1.05,pi+.06*sin(t*16)):bolsa(c,0,230,.95,t,'o',legs=False,arms=False)
        for e in(-1,1):el(c,540+e*182,700,42,None,SK,11)
        for i in range(16):q=(t*1.4+i*.23)%1;chip(c,540+((i*61)%360-180)*(1+q*1.2),860+q*620,.55+.3*(i%3)/2,i+t*4)
        label(c,'HASTA LAS MIGAS',540,215,pop(u,.1),100,RED,WHITE,-.03)
    else:
        u=t-s[2];bg(c,hx('2E8F6B'),hx('B5EBCB'));rays(c,540,900,WHITE,t,al=.2);floor(c,hx('1B5A43'))
        q=cl((u-1.0)/.5);bolsa(c,730+40*q,1400,1.05,t,'o',r=.75*q*q,look=(-.8,0),L=(-215,-260),R=(215,-290))
        ful(c,260,G,t,1.1,L=(-95,-20),R=(190,-215+10*sin(t*6)),bR=40,eyes='happy' if u>1 else 'half',mouth='smile',look=(1,0))
        x,y=260+1.1*190,G-1.1*365+11*sin(t*6)
        with at(c,x,y,1,.9+.15*sin(t*9)):
            c.new_path();c.move_to(0,0);c.curve_to(-70,-90,-50,-190,10,-240);c.curve_to(60,-170,60,-80,0,0);c.close_path();fs(c,WHITE,10);line(c,[(0,30),(6,-200)],8)
        label(c,'SIN HACER FUERZA',540,250,pop(u,.1),98,YEL,INK,-.03);label(c,'LUEGO TE LO DIGO',540,395,pop(u,1.1),76,INK,WHITE,.02)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('FFB65C'),hx('FFF0C8'));el(c,540,760,300,None,hx('FF8A4A'),0);rays(c,540,760,WHITE,t,18,.12,.3);floor(c,hx('C98A4B'))
        for e in(-1,1):rr(c,540+e*480-30,420,60,960,8,WOOD,11)
        h=cl((t-1.3)/.16);br=t>1.46
        for e in(-1,1):rr(c,700+e*190-60,1130,120,260,12,GREY,12)
        if not br:rr(c,530,1085,340,54,8,hx('D9A05C'),11);text(c,'PEREZA',700,1113,48,INK)
        else:
            for e in(-1,1):
                with at(c,700+e*130,1120+20,1,e*.5):rr(c,-85,-27,170,54,6,hx('D9A05C'),11);text(c,['PER','EZA'][e>0],0,0,48,INK)
            for i in range(6 if t<2 else 0):q=cl((t-1.46)*1.6);spark(c,700+260*q*cos(i*1.05+3.3),1060-260*q*abs(sin(i*1.05+.5)),34*(1-q)+.1,YEL)
        up=ease(t,.5,.5)
        ry=lerp(lerp(-150,-420,up),-70,h)
        ful(c,360,G,t,1.15,L=(-130,-130),R=(lerp(120,lerp(160,285,h),up),ry if not br else -205),bL=-40,bR=30,eyes='angry',mouth='talk' if br else 'line',look=(.8,.3))
        label(c,'POR LA MAÑANA',540,240,pop(t,.1),108,YEL,INK,-.03)
        if br:label(c,'¡KIAAA!',770,800,pop(t,1.5),110,RED,WHITE,.05)
        if t>2.1:stamp(c,'CINTURÓN NEGRO',540,440,pop(t,2.1),84,.04,INK)
    else:
        u=t-s[1];noche(c,hx('1B1548'),hx('5A4A9C'));floor(c,hx('2A2060'))
        ful(c,520,G,t,1.3,rob=True,L=(-150,-130),R=(140,-170+40*abs(sin(t*6))),bR=50,eyes='half',mouth='talk',look=(.2,.6),hr=.06*sin(t*2))
        x,y=520-1.3*150,G-1.3*280;bolsa(c,x-30,y+190,.62,t,'feliz',legs=False,L=(-190,-300),R=(190,-330))
        el(c,x+60,y+20,34,None,SK,11);chip(c,520+1.3*140,G-1.3*(320-40*abs(0))-14+0*t,1)
        for e in(-1,1):
            fx=520+e*62+10;rr(c,fx-62,G-44,136,56,28,hx('FFD9E8'),10);el(c,fx+44,G-50,24,None,ROD,8)
        label(c,'POR LA NOCHE',540,240,pop(u,.1),112,INK,ROB,-.03)
def caja(c,x,y,w,h,s='',col=hx('D9A05C'),r=0):
    with at(c,x,y,1,r):
        rr(c,-w/2,-h,w,h,8,col,12);rr(c,-w*.09,-h,w*.18,h*.35,0,hx('F2D9A8'),7)
        if s:text(c,s,0,-h*.3,min(h*.34,60),INK,maxw=w-30)
def bici(c,x,y,k,r,t):
    with at(c,x,y,k,r):
        el(c,90,-70,80,None,hx('5CC8E8'),15);el(c,90,-70,22,None,INK,0)
        for p in(((-130,0),(-40,-150),(90,-70)),((-40,-150),(-60,-250)),((90,-70),(110,-280),(170,-290))):line(c,p,34);line(c,p,15,RED)
        rr(c,-120,-280,120,36,18,INK,0);rr(c,-180,-14,380,26,10,INK,0)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('6B5A8E'),hx('B8A5D0'));floor(c,hx('3D3158'));zo=t>2.5
        j=8*sin(t*18) if zo else 0
        with at(c,540 if not zo else 420,G if not zo else 1620,1 if not zo else 1.35):
            with at(c,-540,-G,1):
                caja(c,820,1390,330,250,'CABLES');caja(c,560,1390,250,210,'¿¿??',hx('C98A5B'))
                guitarra(c,690+j,1120,.95,.32+.03*sin(t*9))
                bici(c,820,1150,1.0,.12,t);caja(c,560,1190,230,170,'NAVIDAD',hx('8FD06A'),-.08)
                _poly(c,[(930,1140),(1010,1140),(975,700),(955,700)],hx('5CC8E8'),11);caja(c,800,880,0.1,0.1) if 0 else None
                el(c,545,985,70,None,hx('F47C4A'),11);line(c,[(478,985),(612,985)],7)
        if not zo:ful(c,240,G,t,1.1,L=(-130,-330),R=(150,-200+20*sin(t*10)),bL=-50,bR=40,eyes='wide',mouth='o',look=(.9,-.1));label(c,'EL TRASTERO',540,250,pop(t,.1),124,INK,YEL,-.03)
        else:bubble(c,330,560,480,180,(190,150),'¡Aquí abajo!',pop(t,2.6),78);label(c,'SEPULTADA',540,250,pop(t,2.55),130,RED,WHITE,-.03)
    else:
        u=t-s[1];noche(c,hx('2A1F5C'),hx('7A58B0'),200,430)
        c.new_path();c.move_to(330,1960);c.line_to(360,1330);c.curve_to(300,1150,330,1040,400,1010);c.line_to(700,1010);c.curve_to(780,1060,770,1200,720,1330);c.line_to(750,1960);c.close_path();fs(c,SK,14)
        _poly(c,[(280,1960),(310,1500),(770,1500),(800,1960)],ROB,14);line(c,[(312,1530),(768,1530)],20,ROD)
        mando(c,540,930+6*sin(t*6),1.5)
        for i in range(4):rr(c,400+(i%2)*6,1010+i*72,230,66,33,SK,11)
        c.new_path();c.move_to(720,1290);c.curve_to(790,1200,780,1060,690,1000);c.curve_to(630,980,610,1030,650,1080);c.curve_to(690,1130,670,1180,640,1240);c.close_path();fs(c,SK,11)
        k=pop(u,.9)
        if k>0:
            with at(c,540,700,k):_poly(c,[(-230,0),(0,-190),(230,0)],RED,14);rr(c,110,-190,54,110,6,hx('B5713F'),10);rr(c,-120,-52,240,80,12,CREAM,10);text(c,'MI CASA',0,-12,54,INK)
            for i in range(3):q=(t*.6+i/3)%1;el(c,677+q*40,500-q*120,16+20*q,None,(1,1,1,1-q),0)
        label(c,'EL MANDO',540,250,pop(u,.1),130,YEL,INK,-.03)
def s5(c,t,s):
    if t<s[1]:
        if t<2.1:
            bg(c,hx('5CC46C'),hx('D8F7C0'));rays(c,540,900,WHITE,t,al=.25);floor(c,hx('2F7E42'))
            ful(c,400,G,t,1.2,legs='walk',spd=7,L=(-130,-190),R=(140,-200),bR=40,eyes='happy',mouth='grin',look=(.5,0));bubble(c,760,560,420,200,(-150,160),'¡A caminar!',pop(t,.2),76)
            for i in range(2):X_(c,385+i*110,1470,0.1,0)
            label(c,'¡HOY SÍ!',540,260,pop(t,.1),150,YEL,INK,-.03)
        else:
            u=t-2.1;bg(c,hx('4FA3E8'),hx('E0F4FF'));cloud(c,200,760,.8,WHITE,8);cloud(c,880,980,.6,WHITE,8);floor(c,hx('5A7E3E'))
            rr(c,560,620,400,770,14,WOOD,14);line(c,[(760,640),(760,1380)],10);[el(c,760+e*36,1020,16,None,YEL,8) for e in(-1,1)]
            c.new_path();c.move_to(540,640);c.curve_to(600,540,920,540,980,640);[c.curve_to(980-i*73-10,690,980-i*73-60,690,980-i*73-73,640) for i in range(6)];c.close_path();fs(c,WHITE,11)
            zapa(c,720,565,.95);line(c,[(900,570),(900,400)],14);_poly(c,[(900,400),(1000,430),(900,465)],RED,9)
            cloud(c,620,700,.5,WHITE,8)
            ful(c,270,G,t,.72,L=(-45,-330),R=(45,-330),bL=-50,bR=50,eyes='wide',mouth='o',look=(.6,-1),hr=-.15)
            x,y=270,G-.72*478
            for e in(-1,1):
                with at(c,x+e*30+8,y-12,1,.5):rr(c,-22,-78,44,82,12,INK,6)
            label(c,'DEMASIADO ALTO',540,250,pop(u,.05),100,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('F2A03D'),hx('FFE3AE'));floor(c,hx('A8621E'),1300);dots(c,hx('F8B860'),12) if 0 else None
        sofa(c,690,1350,.98);sofa(c,690,1350,.98,frente=True)
        for e in(-1,1):
            el(c,680+e*95,1030,48,56,WHITE,10);el(c,680+e*95-18,1040,15,None,INK,0);a=.2*sin(t*8);limb(c,(680+e*400,1180),(680+e*330-120*(e<0),820+50*sin(t*8+e)),30*e,40,SOF);el(c,680+e*330-120*(e<0),820+50*sin(t*8+e),34,None,SOF,11)
        c.new_path();c.arc(680,1085,60,0,pi);c.close_path();fs(c,hx('7A1F2B'),11)
        for i in range(2):rr(c,250+i*140,1420+(i%2)*-36,96,44,22,hx('7A4210'),0)
        ful(c,135,1490,t,.78,L=(-60,-20),R=(95,-20),eyes='half',mouth='wavy',look=(1,0))
        bubble(c,640,590,330,150,(40,170),'¡Ven!',pop(u,.3),92);label(c,'2 PASOS',540,270,pop(u,.1),140,INK,YEL,-.03)
def s6(c,t,s):
    if t<s[1]:
        bg(c,hx('3C7FE0'),hx('BBD8FF'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('1F4A94'));ful(c,540,1440,t,1.35,L=(-165,-290),R=(165,-290),bL=-70,bR=70,eyes='open',mouth='frown',look=(0,-.2));label(c,'¿DÉBIL?',540,240,1,140,WHITE,INK,-.03);label(c,'¡NO!',840,560,pop(t,.85,.25),170,RED,WHITE,.08)
    else:
        u=t-s[1];bg(c,hx('3A3F7E'),hx('7C86C8'))
        for i in range(60):el(c,(i%12)*98+(i//12%2)*48-10,520+(i//12)*78-10*abs(sin(t*8+i)),30,None,[BAG,BAD,BAG,ORG,BAG][i%5],7)
        c.new_path();c.rectangle(-60,900,1200,1100);fs(c,hx('4DB85A'),12)
        for i in range(4):c.new_path();c.rectangle(-60,960+i*200,1200,100);c.set_source_rgba(1,1,1,.13);c.fill()
        line(c,[(-20,1180),(1100,1180)],10,WHITE)
        for i in range(5):bolsa(c,420+i*145,1100+(i%2)*40,.5,t+i,'mal',L=(-190,-130-60*sin(t*8+i)),R=(190,-130+60*sin(t*8+i)),look=(-.8,.2))
        mando(c,420,1310,.8,.1*sin(t*9));sofa(c,820,1470,.55);sofa(c,820,1470,.55,frente=True);[(el(c,820+e*45,1310,24,28,WHITE,7),el(c,820+e*45-9,1314,8,None,INK,0)) for e in(-1,1)]
        ful(c,175,1480,t,.95,L=(-95,-20),R=(110,-20),eyes='wide',mouth='o',look=(1,-.2),sweat=True);el(c,330,1452,44,None,WHITE,10);el(c,330,1452,16,None,INK,0)
        label(c,'CAMPO CONTRARIO',540,215,pop(u,.1),96,RED,WHITE,-.02);k=pop(u,.9)
        if k>0:
            with at(c,540,400,k):rr(c,-380,-65,760,130,18,INK,10);text(c,'PATATAS 9 - TÚ 0',0,2,86,YEL,maxw=700)
def bat(c,x,y,k,p,col):
    with at(c,x,y,k):
        rr(c,-60,-140,120,30,10,GREY,9);rr(c,-100,-115,200,330,30,WHITE,13);h=290*p;rr(c,-80,195-h,160,h,16,col,0)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('5A6378'),hx('A9B2C4'));floor(c,hx('3A4152'));ful(c,430,1420,t,1.3,rob=True,L=(-105,40),R=(105,40),bL=10,bR=-10,eyes='half',mouth='frown',hy=40,hr=.22+.03*sin(t*4),look=(0,.8),lean=.1);bat(c,880,930,1.1,.07 if (t*3)%1<.6 else .01,RED);label(c,'TÚ: 2 %',540,250,pop(t,.05),150,RED,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('2FB86A'),hx('D0F7B5'));rays(c,480,900,YEL,t*4,16,.2,.4);floor(c,hx('1B7A44'));h=90*abs(sin(t*9))
        bolsa(c,430,1400-h,1.35,t,'feliz',L=(-220,-170),R=(220,-170))
        a=t*18;c.new_path();c.move_to(430-297,1170-h);c.curve_to(430-330,1170+620*sin(a),430+330,1170+620*sin(a),430+297,1170-h);fs(c,None,14);el(c,0,0,0)
        bat(c,915,930,1.0,1,GRN);label(c,'ELLA: 100 %',540,250,pop(u,.05),134,YEL,INK,-.03)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('E8503C'),hx('FFB98A'));rays(c,540,850,WHITE,t,al=.18);floor(c,hx('8E2A22'))
        q=ease(t,1.15,.4);ful(c,540,1440,t,1.3,L=(lerp(-120,-190,q),lerp(-270,-10,q)+20*sin(t*15)*(1-q)),R=(lerp(120,190,q),lerp(-270,-10,q)-20*sin(t*15)*(1-q)),bL=40,bR=-40,eyes='angry' if q<.5 else 'open',mouth='line' if q<.5 else 'smile')
        for e in(-1,1):
            x=540+1.3*e*lerp(120,190,q);y=1440-1.3*(150-lerp(-270,-10,q))+1.3*20*sin(t*15)*(1-q)*(-e);y+=q*170
            el(c,x,y,82,78,hx('C9202E'),13);el(c,x-e*58,y+20,32,40,hx('C9202E'),10);rr(c,x-50,y+62,100,46,10,WHITE,10)
        label(c,'EL TRUCO',540,240,pop(t,.05),150,YEL,INK,-.03);label(c,'NO PELEES MÁS',540,420,pop(t,1.15),88,INK,WHITE,.02)
    else:
        u=t-s[1];bg(c,hx('57B8EA'),hx('D9F4FF'));cloud(c,180,520,.6,WHITE,8);floor(c,hx('5FB85A'))
        _poly(c,[(70,760),(540,440),(1010,760)],RED,14);rr(c,110,760,860,620,8,CREAM,14)
        c.new_path();c.rectangle(117,767,420,300);fs(c,hx('FFD9A0'),0);c.new_path();c.rectangle(543,767,420,300);fs(c,hx('BFE3F5'),0);c.new_path();c.rectangle(117,1075,420,300);fs(c,hx('D9C8F5'),0);c.new_path();c.rectangle(543,1075,420,300);fs(c,hx('CDEFC0'),0)
        line(c,[(540,760),(540,1380)],14);line(c,[(110,1070),(970,1070)],14)
        q=ease(u,.5,.7);q2=ease(u,1.2,.6)
        sofa(c,310,1365,.42);sofa(c,310,1365,.42,frente=True);rr(c,640,880,230,190,8,WOOD,11)
        bolsa(c,lerp(310,755,q),lerp(1290,875,q)-150*sin(q*pi),.33,t,'mal' if q>.5 else 'chulo')
        guitarra(c,lerp(300,450,q2),lerp(1000,1310,q2)-90*sin(q2*pi),.42,.15)
        zapa(c,lerp(760,720,q2),1350,.6)
        gx,gy=(lerp(310,755,q),lerp(1130,715,q)-150*sin(q*pi)) if u<1.2 else (lerp(300,450,q2),lerp(780,1090,q2)-90*sin(q2*pi))
        limb(c,(1130,gy+300),(gx+70,gy-20),40,70,GI);el(c,gx+40,gy-10,62,54,SK,12);line(c,[(gx+10,gy+10),(gx-10,gy+54)],36);line(c,[(gx+10,gy+10),(gx-10,gy+54)],20,SK)
        label(c,'PREPARA TU CASA',540,270,pop(u,.1),102,GRN,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('FFAE5C'),hx('FFEBC2'));el(c,760,720,110,None,YEL);floor(c,hx('7CBF5A'),880);_poly(c,[(-100,1960),(700,1960),(800,880),(740,880)],hx('5B606E'),12)
        for i in range(5):q=((i/5)+t*.25)%1;yy=lerp(1900,890,1-(1-q)**2);zz=(yy-880)/1080;rr(c,lerp(769,300,zz)-16*zz,yy,32*zz+2,90*zz+3,4,WHITE,0)
        q=ease(t,.3,1.9);bolsa(c,lerp(640,772,q),lerp(1420,960,q)-20*abs(sin(t*10)),lerp(1.05,.3,q),t,'mal',L=(-215,-300+60*sin(t*10)),R=(215,-90))
        k=lerp(1.05,.3,q);x,y=lerp(640,772,q)+215*k,lerp(1420,960,q);rr(c,x-60*k,y-90*k,150*k,120*k,14*k,hx('8C5BD6'),9)
        ful(c,230,1480,t,1.0,L=(-95,-20),R=(140,-330+50*sin(t*10)),bR=50,eyes='happy',mouth='grin',look=(1,-.3));label(c,'1. PONLO LEJOS',540,250,pop(t,.05),112,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('3E6FA8'),hx('A9CDEB'));floor(c,hx('27476E'))
        rr(c,330,470,690,920,14,WOOD,14);rr(c,365,505,620,300,8,hx('6B3F22'),11);rr(c,365,840,300,520,8,hx('C07F4A'),11);rr(c,685,840,300,520,8,hx('C07F4A'),11);[el(c,675+e*36,1090,16,None,YEL,8) for e in(-1,1)]
        r=40*abs(sin(t*2.2)) if u>1.3 else 0;c.save();c.new_path();c.rectangle(365,505,620,300);c.clip();bolsa(c,690,1010-r-30,.95,t,'mal',legs=False,arms=False,look=(-.7,.4));c.restore()
        olla(c,660,802,1.1,t);rr(c,365,798,620,16,0,hx('7A4526'),9)
        ful(c,190,G,t,.85,L=(-40,-20),R=(95,-330),bR=50,eyes='open',mouth='smile',look=(.9,-.8));label(c,'DETRÁS DE LA OLLA',540,250,pop(u,.1),92,INK,YEL,-.03)
        if u>1.6:bubble(c,330,460-20,1,1,(0,1),'',0)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('5B2E91'),hx('C07FE0'));floor(c,hx('34195A'))
        for e in(-1,1):_poly(c,[(540+e*250-60,-20),(540+e*250+60,-20),(540+e*230+230,1340),(540+e*230-230,1340)],(1,.95,.6,.3),0)
        for e in(-1,1):rr(c,540+e*230-180,1180,360,220,14,WHITE,13);_poly(c,[(540+e*230-180,1180),(540+e*230+180,1180),(540+e*230+150,1150),(540+e*230-150,1150)],YEL,11)
        guitarra(c,310,1020+10*sin(t*5),1.05,.05*sin(t*4));zapa(c,745,1120-26*abs(sin(t*5)),1.25)
        for i in range(8):spark(c,140+(i*277)%820,470+(i*139)%560,32*abs(sin(t*4+i)),YEL)
        label(c,'2. A LA VISTA',540,250,pop(t,.05),124,GRN,WHITE,-.03)
    else:
        u=t-s[1];m=u>1.75
        if not m:
            bg(c,hx('FFC76B'),hx('FFEFCB'));floor(c,hx('B87333'),1290);rr(c,90,470,330,300,12,hx('8FD3F5'),14);line(c,[(255,470),(255,770)],9);sofa(c,640,1330,.95);sofa(c,640,1330,.95,frente=True)
            guitarra(c,330,1290,1.25,-.12+.04*sin(t*7));el(c,0,0,0);label(c,'EN EL SALÓN',540,260,pop(u,.1),120,INK,YEL,-.03)
            for i in range(3):q=(t*.6+i/3)%1;note(c,430+q*200,760-q*260,1.5*min(1,(1-q)*4,q*6),hx('8A3E12'))
            ful(c,770,1420,t,.95,legs='none',L=(-170,-170),R=(95,-40),eyes='happy',mouth='smile',look=(-.9,0)) if 0 else None
        else:
            v=u-1.75;bg(c,hx('5CC8B8'),hx('D5F7EE'));floor(c,hx('2A8073'),1330);rr(c,330,470,460,870,10,hx('C0453A'),15);rr(c,385,540,350,300,10,hx('A93428'),9);rr(c,385,890,350,380,10,hx('A93428'),9);el(c,725,920,26,None,YEL,10)
            rr(c,250,1330,640,80,20,hx('E0A64A'),12);zapa(c,520,1350-50*abs(sin(t*7)),1.5)
            for e in(-1,1):text(c,'!',560+e*320,1130+10*sin(t*9),170,RED,10)
            label(c,'JUNTO A LA PUERTA',540,270,pop(v,.05),92,INK,YEL,-.03)
def s11(c,t,s):
    if t<s[1]:
        if t<2.35:
            bg(c,hx('4FB8F0'),hx('E0F6FF'));el(c,850,560,120,None,YEL);rays(c,850,560,YEL,t,14,.2,.25);floor(c,hx('5FB85A'))
            ful(c,400,G,t,1.15,L=(-60,-130),R=(120,-150),eyes='open',mouth='talk',look=(.7,.4));rr(c,530,880,360,470,14,WHITE,13);rr(c,640,850,140,60,14,GREY,10)
            for i,q in enumerate(('LEJOS','A LA VISTA','DE DÍA')):
                yy=990+i*125;rr(c,560,yy-28,56,56,8,None,9);text(c,q,640,yy,52,INK,al=0,maxw=230);tick(c,588,yy-4,20,pop(t,.5+i*.5),24)
            label(c,'3. EL MÁS DIFÍCIL',540,250,pop(t,.05),102,GRN,WHITE,-.03)
        else:
            u=t-2.35;bg(c,hx('FFC22E'),hx('FFF2B8'));rays(c,540,850,WHITE,t*2,18,.18,.45);floor(c,hx('D08A1E'));f=14*sin(t*8)
            ful(c,540,1440,t,1.35,L=(-185,-330+f),R=(185,-330+f),bL=-95,bR=95,eyes='happy',mouth='grin');[el(c,540+e*205,1440-1.35*345,56+f*.8,48+f*.6,GI,11) for e in(-1,1)]
            label(c,'DE DÍA ERES FUERTE',540,250,pop(u,.05),90,RED,WHITE,-.03)
    else:
        u=t-s[1];noche(c,hx('10163F'),hx('3D4A96'),200,480);floor(c,hx('1B2358'));q=ease(u,0,1.3);rr(c,620,500,370,890,10,(0,0,0,.35),0);_poly(c,[(620,500),(990,500),(990,1390),(620,1390)],hx('FFE3A0'),14)
        ful(c,lerp(820,470,q),G+20,t,1.25,rob=True,legs='stand',L=(-120,10),R=(120,-10) if u<1.3 else (70,-330),bR=40,eyes='half',mouth='o' if u>1.3 else 'line',look=(-.3,.5),hr=.08*sin(t*4),flip=1)
        for e in(-1,1):fx=lerp(820,470,q)+e*60+8+8*sin(t*9)*(1-q)*e;rr(c,fx-62,G-24,136,56,28,hx('FFD9E8'),10);el(c,fx+44,G-30,24,None,ROD,8)
        label(c,'EL DE LA NOCHE',540,250,pop(u,.1),110,INK,ROB,-.03)
def escalera(c,x,y,h,k=1):
    for e in(-1,1):line(c,[(x+e*95,y),(x+e*62,y-h)],34);line(c,[(x+e*95,y),(x+e*62,y-h)],16,hx('E0A64A'))
    n=int(h/105)
    for i in range(1,n+1):w=lerp(90,64,i/n);yy=y-i*h/(n+.6);line(c,[(x-w,yy),(x+w,yy)],30);line(c,[(x-w,yy),(x+w,yy)],13,hx('E0A64A'))
def s12(c,t,s):
    noche(c,hx('1A2A5E'),hx('5A78B8'),170,470);floor(c,hx('22365F'))
    def mueble(tt,ca='chulo'):
        rr(c,560,620,460,770,14,WOOD,14);line(c,[(790,650),(790,1380)],10);[el(c,790+e*36,1000,16,None,YEL,8) for e in(-1,1)]
        bolsa(c,880,650,.62,tt,ca,look=(-.8,.6),L=(-200,-280),R=(195,-160));olla(c,700,618,.62,tt)
    def silla(x,y):
        rr(c,x-90,y-170,180,30,10,RED,11);[line(c,[(x+e*75,y-140),(x+e*82,y)],24) for e in(-1,1)];[line(c,[(x+e*75,y-140),(x+e*82,y)],9,RED) for e in(-1,1)]
    if t<s[1]:
        if t<1.75:
            bolsa(c,830,660,.62,t,'feliz') if 0 else None
            ful(c,470,1440,t,1.35,rob=True,L=(-110,-20),R=(90,-120),eyes='open',mouth='o',look=(.8,-.5));k=pop(t,.5)
            if k>0:el(c,690,720,18,None,WHITE,9);el(c,735,670,28,None,WHITE,9);cloud(c,830,540,.95*k,WHITE,10);chip(c,790,530,1.1*k,.3);chip(c,860,560,1.1*k,1.2);chip(c,840,490,1*k,2)
            label(c,'ANOCHE...',540,240,pop(t,.05),130,YEL,INK,-.03)
        else:
            mueble(t);i=0 if t<2.3 else 1 if t<2.95 else 2
            if i==0:silla(330,G);ful(c,330,G-165,t,.85,rob=True,L=(-120,-200),R=(130,-230),eyes='wide',mouth='line',look=(.8,-.9),sweat=True)
            elif i==1:escalera(c,360,G,760);ful(c,360,G-330,t,.85,rob=True,L=(-70,-200+30*sin(t*12)),R=(70,-200-30*sin(t*12)),eyes='wide',mouth='wavy',look=(.8,-.9),sweat=True)
            else:escalera(c,360,G,760);ful(c,360,G-420,t,.85,rob=True,L=(-70,-170),R=(200,-190+14*sin(t*16)),eyes='angry',mouth='wavy',look=(1,.2),sweat=True)
            label(c,['SILLA...','ESCALERA...','¡Y LA OLLA!'][i],540,245,pop(t,[1.72,2.27,2.92][i],.25),120,[YEL,ORG,RED][i],WHITE if i else INK,-.03)
    else:
        u=t-s[1]
        if u<1.15:
            mueble(t,'mal');escalera(c,360,G,760);ful(c,360,G-330,t,.88,rob=True,L=(-70,-150),R=(70,-330),bR=50,eyes='closed',mouth='o',hr=.1,hy=8);label(c,'UF... QUÉ PEREZA',540,245,pop(u,.05),100,INK,ROB,-.03)
        else:
            v=u-1.15;bg(c,hx('FF8A3D'),hx('FFE08A'));rays(c,540,850,WHITE,t*3,18,.18,.35);floor(c,hx('B84A1E'));_poly(c,[(330,1230),(750,1230),(800,1400),(280,1400)],YEL,13);text(c,'1',540,1318,130,INK)
            ful(c,540,1240,t,1.0,rob=True,L=(-165,-350),R=(165,-350),bL=-60,bR=60,eyes='half',mouth='smile')
            bolsa(c,930,1400,.5,t,'mal');[rr(c,(i*167)%1060+20*sin(t*4+i),(i*97+v*560)%1500,26,38,5,[RED,hx('5CC8E8'),GRN,hx('B79CF0'),WHITE][i%5],5) for i in range(26)]
            label(c,'¡GANÓ POR PEREZA!',540,250,pop(v,.02,.3),98,RED,WHITE,-.03)
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('4A2E9C'),hx('A98AF0'));rays(c,540,950,YEL,t*2,14,.2,.2);floor(c,hx('2C1A66'));j=5*sin(t*30)
        ful(c,500,1440,t,1.3,rob=True,legs='stand',L=(-95,-120),R=(95,-90),eyes='closed',mouth='talk',hr=.1*sin(t*8))
        guitarra(c,470+j*.3,1200,.95,1.15);el(c,500-1.3*30,1440-1.3*200+34*sin(t*18),38,None,SK,11);el(c,500+1.3*225,1440-1.3*250,38,None,SK,11);limb(c,(606,1040),(790,1108),40,40,ROB);el(c,792,1108,36,None,SK,11);limb(c,(400,1040),(450,1180+30*sin(t*18)),60,40,ROB);el(c,452,1184+30*sin(t*18),36,None,SK,11)
        for i in range(7):q=(t*.8+i/7)%1;a=i*2.4;note(c,500+(200+380*q)*cos(a),800-360*q*abs(sin(a))-60,1.8*min(1,(1-q)*4,q*6),[YEL,RED,WHITE][i%3])
        label(c,'¡CLOOONG!',540,250,pop(t,.1)*(1+.03*sin(t*28)),140,ORG,WHITE,-.04)
    else:
        u=t-s[1];bg(c,hx('F0C25C'),hx('FFF0C8'));floor(c,hx('A06A24'));rr(c,40,440,1000,950,10,hx('8A4B2A'),15);rr(c,90,490,900,900,6,hx('D8E8F5'),11);floor(c,hx('A06A24'),1380)
        guy(c,250,1440,t,1.05,L=(-95,-20),R=(140,-130),shirt=hx('6CC45C'),pants=hx('4A4F6E'),skin=hx('F2C6A0'),hair=hx('C8CCD6'),style='melena',glasses=True,tie=False,eyes='half',mouth='wavy',look=(.3,.3))
        guy(c,850,1440,t,1.05,L=(-140,-130),R=(95,-20),shirt=hx('E0703A'),pants=hx('3A3F4F'),skin=hx('8C5230'),hair=hx('1F1A24'),style='flat',beard=True,tie=False,eyes='half',mouth='frown',look=(-.3,.3),bL=-30,bR=30)
        for x in(250,850):
            c.new_path();c.arc(x,1440-1.05*478,158,pi*1.05,pi*1.95);fs(c,None,30);c.new_path();c.arc(x,1440-1.05*478,158,pi*1.05,pi*1.95);fs(c,None,13,hx('5CC8E8'))
            for e in(-1,1):rr(c,x+e*148-34,935-40,68,112,28,hx('5CC8E8'),11)
        q=pop(u,.15)
        for i,(a,b) in enumerate(((470,1440),(620,1440),(545,1200))):bolsa(c,a,b,.5*max(.01,q),t+i,'feliz',L=(-190,-330),R=(190,-330))
        label(c,'¡POR FAVOR!',540,260,pop(u,.3),130,RED,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('35B58A'),hx('CFF5DD'));floor(c,hx('1E7A5A'),1250);n=int(cl((t-1.0)/2.3)*5);q=cl((t-1.0)/2.3)
        for i in range(5):
            x=180+i*175;k=1 if i<n else .8;el(c,x,1385,70*k,40*k,YEL if i<n else hx('2F9C74'),9);text(c,str(i+1),x,1385,62,INK if i<n else hx('1E7A5A'))
        if t<1.0:ful(c,300,1330,t,1.1,L=(-95,-20),R=(150,-230),eyes='open',mouth='talk',look=(.9,0));bolsa(c,720,1330,.85,t,'chulo',look=(-.8,0))
        else:
            x=lerp(160,760,q);ful(c,x,1330,t,1.05,legs='walk',spd=11,L=(100,-120),R=(190,-130),eyes='happy',mouth='smile',look=(.8,0));bolsa(c,x+205,1230,.55,t,'mal',legs=False,L=(-190,-330+40*sin(t*12)),R=(190,-330-40*sin(t*12)));el(c,x+120,1060+0,0);el(c,x+150,1175,34,None,SK,11)
        label(c,'UNA SOLA COSA' if t<1.9 else '5 PASOS MÁS LEJOS',540,260,1 if t>.3 and t<1.9 else pop(t,.05 if t<1.9 else 1.9),112 if t<1.9 else 98,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('D92E4A'),hx('FF9A5A'));rays(c,540,930,YEL,t,16,.2,.3);floor(c,hx('7E1730'),1330)
        ful(c,270,1590,t,1.45,L=(-80,-30),R=(190,-300+14*sin(t*6)),bR=60,eyes='open',mouth='smile',look=(.3,0),hr=.03*sin(t*4))
        rr(c,620,760,0.1,0.1,1) if 0 else None
        rr(c,700,880,300,420,30,hx('8A4B2A'),13);rr(c,735,915,230,260,20,hx('B5713F'),9);text(c,'?',850,1045,210,YEL,11)
        rr(c,30,1205,1020,70,18,WOOD,13);rr(c,110,1275,70,300,10,hx('7A4526'),11);rr(c,900,1275,70,300,10,hx('7A4526'),11)
        label(c,'¿Y TÚ?',540,250,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04);label(c,'¿QUÉ VAS A QUITAR?',540,1410,pop(u,.8),88,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
