from kit import *
G=1390
def floor(c,col,y=G-40,lw=10):
    c.new_path();c.rectangle(-60,y,W+120,H-y+60);fs(c,col,lw)
def cobro(c,t,n,s,a=.15):
    label(c,f'COBRO #{n}',W/2,235,pop(t,a),92,RED,WHITE,-.04);label(c,s,W/2,385,pop(t,a+.75),86,YEL,INK,.03)
def s1(c,t,s):
    m=t>=s[1]; bg(c,hx('FF8A3D') if m else hx('2BB8C9'),hx('F2572B') if m else hx('7FE0D8'));rays(c,540,900,WHITE,t,al=.13)
    floor(c,hx('C73E1D') if m else hx('1C8FA0'))
    label(c,'EL COSTO OCULTO',540,215,1,104,INK,WHITE,-.03);label(c,'DE QUEJARTE',540,365,1,112,YEL,INK,.02)
    shadow(c,430,G+5,210)
    a=sin(t*13)*18
    guy(c,430,G,t,1.3,L=(-165,-215+a),R=(165,-215-a),bL=-60,bR=60,lean=.03*sin(t*8),hr=.05*sin(t*8),eyes='wide' if m and t<s[2] else 'angry',mouth='talk')
    if m:
        for i in range(26):
            u=t-s[1]-i*.115
            if u>0:
                vx=260+((i*97)%330);x=470+vx*u*1.25*(1 if i%3 else -.7);y=905-(520+(i*61)%300)*u+950*u*u
                if y<1440:coin(c,x,y,44,.95*sin(u*7+i))
    k=pop(t,.35)
    if k>0:
        fl=cl((t-s[1])/.25);q=abs(cos(fl*pi))
        with at(c,840,660+8*sin(t*4),k*max(q,.05),.1*sin(t*3),k):
            poly(c,[(-190,0),(-120,-95),(190,-95),(190,95),(-120,95)],RED if fl>.5 else GRN);el(c,-125,0,17,None,WHITE,8)
            text(c,'CARÍSIMO' if fl>.5 else 'GRATIS',35,0,72,WHITE,maxw=260)
def s2(c,t,s):
    bg(c,hx('4B4E9B'),hx('7C6BC4'))
    for i in range(7):c.new_path();c.rectangle(i*170-20,0,80,H);c.set_source_rgba(1,1,1,.06);c.fill()
    # ventana
    rr(c,90,300,330,380,20,hx('FFB36B'));el(c,255,640-min(t,5)*14,80,None,YEL,8);line(c,[(255,300),(255,680)],12);line(c,[(90,490),(420,490)],12);rr(c,70,672,370,34,10,WHITE)
    # calendario
    k=1+.13*max(0,sin((t-s[2]-.7)*pi/.5)) if s[2]+.7<t<s[2]+1.2 else 1
    with at(c,800,470,k,.03*sin(t*2)):
        rr(c,-150,-160,300,320,20,WHITE);rr(c,-150,-160,300,90,20,RED);text(c,'LUNES',0,-114,66);text(c,'28',0,40,170,INK)
    # cama
    rr(c,130,820,820,560,60,hx('8A4B2A'));floor(c,hx('3C356E'),1410)
    pil=t>s[2]+1.45
    sq=1+.05*sin(t*14) if pil else 1
    with at(c,540,1010,1,0,sq):
        rr(c,-300,-130,600,260,95,WHITE)
        if pil:
            for e in(-1,1):
                el(c,e*225,-30,17,20,INK,0);line(c,[(e*225-26,-72+e*9),(e*225+26,-72-e*9)],10)
            for e in(-1,1):c.new_path();c.arc(e*225,48,20,pi*1.15,pi*1.85);fs(c,None,9)
    ring=s[1]+.2<t
    head(c,540+(5*sin(t*40) if ring and t<s[1]+1.2 else 0),1010,t,'closed' if t<s[1]+.35 else 'angry','o' if t<s[1]+.35 else 'talk',(0,.2),1.25,.04*sin(t*7),brow=None)
    c.new_path();c.move_to(120,1180);c.curve_to(300,1110+8*sin(t*3),780,1110+8*sin(t*3),960,1180);c.line_to(1000,1500);c.line_to(80,1500);c.close_path();fs(c,hx('E8593C'))
    for i in range(4):line(c,[(230+i*205,1215),(215+i*215,1480)],14,hx('F9A03F'))
    # mesita y reloj
    rr(c,-40,1290,190,260,16,hx('B5713F'))
    j=10*sin(t*55) if ring else 0
    with at(c,70+j,1210,1,j*.012):
        for e in(-1,1):el(c,e*48,-74,30,24,YEL,8);line(c,[(e*36,62),(e*54,84)],12)
        el(c,0,0,74,None,RED);el(c,0,0,54,None,WHITE,7);line(c,[(0,0),(0,-36)],8);line(c,[(0,0),(-26,14)],8)
    if ring:
        for i in range(3):
            a=-1.1+i*.45;r=110+14*sin(t*30);line(c,[(70+r*cos(a),1200+r*sin(a)),(70+(r+38)*cos(a),1200+(r+38)*sin(a))],10,YEL)
    for a,b,x,y,q in((s[1]+1.25,s[2],560,745,'¡Uf, otra vez!'),(s[2],s[2]+.75,560,745,'¡Qué sueño!'),(s[2]+.75,s[2]+1.45,560,745,'¡Y es lunes!'),(s[2]+1.45,99,560,745,'¡Y esta almohada!')):
        if a<=t<b:bubble(c,x,y,560,130,(0,125),q,pop(t,a,.25),66)
def city(c,t,sky,build,v=0):
    bg(c,*sky)
    for i in range(9):
        h=300+(i*137)%330;x=(i*150-t*v)%1350-150
        rr(c,x,1010-h,140,h+60,6,build,8)
        for a in range(2):
            for b in range(int(h/85)):rr(c,x+24+a*56,1035-h+b*80,34,42,5,hx('FFE9A8') if (i+a+b)%3 else tuple(v2*.75 for v2 in build),0)
def s3(c,t,s):
    m=t>=s[1]
    if not m:
        city(c,t,(hx('F7C873'),hx('F9E3B4')),hx('C98B6B'));floor(c,hx('5B5F70'),1040)
        for i in range(5):rr(c,i*260-40,1430,140,20,8,hx('FFE9A8'),0)
        car(c,170,1180,hx('8C6BD1'),t,.62);car(c,560,1165,hx('4DA6E0'),t,.62);car(c,930,1180,GRN,t,.62)
        sh=6*sin(t*30)
        def d():head(c,-55,-205,t,'angry','talk',(.8,0),.62,.08*sin(t*9))
        car(c,480+sh*.3,1420,YEL,t,1.35,d)
        limb(c,(318,1240),(165+20*sin(t*16),1010+30*cos(t*16)),30,44,TEAL);el(c,165+20*sin(t*16),1010+30*cos(t*16),38,None,SKIN,9)
        bubble(c,560,700,760,210,(-120,270),'¡Este tráfico\nes INSOPORTABLE!',pop(t,.5),76)
        for a in(.9,1.7,2.2):
            if a<t<a+.5:label(c,'¡PIII!',880 if a!=1.7 else 800,1000,pop(t,a,.2),70,RED,WHITE,.12)
        label(c,'(él también es tráfico)',540,440,pop(t,1.5),62,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('3CB4E7'),hx('BDEBFA'));cloud(c,(180+u*30),330,.9,WHITE);cloud(c,900+u*20,560,.7,WHITE)
        rr(c,500,1180,80,500,10,hx('3A3F4F'))
        with at(c,540,860,1,.05*sin(t*5)):
            rr(c,-190,-400,380,800,70,hx('343A4C'))
            for i,q in enumerate((RED,YEL,GRN)):
                on=i==0;el(c,0,-255+i*0,105,None,RED) if i==0 else None
            el(c,0,250,95,None,hx('2B6B45'));el(c,0,5,105,None,hx('8A6B1E'))
            # gafas de sol
            for e in(-1,1):rr(c,e*68-58,-60,116,80,26,INK,6);line(c,[(e*68-30,-40),(e*68-8,-40)],10,WHITE)
            line(c,[(-20,-40),(20,-40)],14);c.new_path();c.arc(0,40,42,pi*.15,pi*.85);fs(c,None,11)
            for e in(-1,1):limb(c,(e*190,60),(e*300,-60+30*sin(t*5)*e),40*e,30,hx('343A4C'));el(c,e*300,-60+30*sin(t*5)*e,30,None,WHITE,9)
        for i in range(3):
            q=(u*.6+i/3)%1;note(c,790+60*sin(q*6+i),760-q*330,1.5*min(1,(1-q)*4))
        bubble(c,330,300,520,150,(90,130),'¿Alguien dijo algo?',pop(u,.75),62)
def s4(c,t,s):
    bg(c,hx('5C2E7E'),hx('A6397B'));rays(c,540,700,WHITE,t,al=.07);floor(c,hx('3F1D5C'))
    h=170+960*ease(t,.5,1.9)
    it=[('Queja: el despertador','$$'),('Queja: el lunes','$$'),('Queja: la almohada','$'),('Queja: el tráfico','$$$'),('Queja: el clima','$$'),('Queja: el café frío','$')]
    sh=0 if t<s[1] else 9*sin(t*45)*max(0,1-(t-s[1])*1.6)
    with at(c,540+sh,0,1,.012*sin(t*3)):receipt(c,-430,150,860,h,it,56,'FACTURA',('TOTAL','¿¿??'))
    rr(c,60,95,960,90,30,hx('39415A'))
    shadow(c,540,G+70,170)
    lk=(0,-1) if t>s[1]-.1 else (.9,.4)
    guy(c,540,G+60,t,.5,L=(-150,-30) if t<s[1] else (-150,-300),R=(150,-30) if t<s[1] else (150,-300),bL=30 if t<s[1] else -40,bR=-30 if t<s[1] else 40,eyes='half' if t<s[1] else 'wide',mouth='whistle' if t<s[1] else 'o',look=lk,sweat=t>s[1])
def battery(c,x,y,k,v,t):
    with at(c,x,y,k):
        rr(c,-150,-75,300,150,30,WHITE);rr(c,150,-32,30,64,8,INK)
        q=GRN if v>.6 else YEL if v>.3 else RED
        if v>.03:rr(c,-134,-59,268*v,118,18,q,0)
        text(c,f'{int(v*100)}%',0,0,76,INK)
def splash(c,x,y,k,t=0):
    with at(c,x,y,k):
        poly(c,[((78 if i%2 else 118)*cos(i*pi/8),(78 if i%2 else 118)*sin(i*pi/8)) for i in range(16)],hx('8A5228'))
        rr(c,-38,-34,66,72,12,WHITE,8);c.new_path();c.arc(32,2,18,-pi/2,pi/2);fs(c,None,9)
def s5(c,t,s):
    if t<s[2]:
        bg(c,hx('F2B705'),hx('F98E1D'));rays(c,540,900,WHITE,t,al=.13);floor(c,hx('C76A12'))
        v=lerp(1,.62,cl((t-.9)/2.6));shadow(c,540,G+5,200)
        dr=cl((t-1)/2.5)
        guy(c,540,G,t,1.0,L=(-140,-20+30*dr),R=(140,-20+30*dr),hy=30*dr,hr=.1*dr,eyes='half',mouth='talk',look=(0,.5*dr),sweat=t>1.8)
        battery(c,540,590,1.1*pop(t,.9),v,t);cobro(c,t,1,'TU ENERGÍA')
        for i in range(6):
            q=(t*.7+i/6)%1
            if t>1.2:spark(c,540+(i-2.5)*150+30*sin(q*5),1150-q*420,26*(1-q)+4)
    else:
        a2=s[2]+1.0;bg(c,hx('57C1E8'));c.new_path();c.rectangle(0,960,W,H);fs(c,hx('F47C9B'),14)
        c.save();c.new_path();c.rectangle(0,0,W,955);c.clip()
        c.new_path();c.rectangle(0,860,W,200);fs(c,hx('2F8FBD'))
        guy(c,400,960,t,.95,L=(-165,-250),R=(150,-240),bL=-40,bR=40,eyes='wide',mouth='o')
        splash(c,400,690,pop(t,s[2]+.15)*1.05)
        label(c,'VEZ 1: PASÓ',745,300,pop(t,s[2]+.1),82,INK,WHITE,.04);c.restore()
        c.save();c.new_path();c.rectangle(0,967,W,H);c.clip();c.new_path();c.rectangle(0,1530,W,500);fs(c,hx('C94A70'))
        tt=t>a2+.5
        guy(c,860,1660,t,.85,flip=-1,shirt=hx('7A5BD0'),tie=False,style='long',skin=hx('C98A5B'),hair=hx('2A1B22'),eyes='half' if tt else 'open',mouth='line' if tt else 'smile',look=(.8,0),seed=2)
        if t>a2-.1:
            guy(c,300,1660,t,.85,L=(-150,-120),R=(170,-190+20*sin(t*12)),bR=50,eyes='angry',mouth='talk',look=(.8,0))
            k=pop(t,a2+.1);el(c,575,1190,150*k,115*k,WHITE);el(c,480,1300,22*k,None,WHITE,8);splash(c,575,1190,.78*k)
            label(c,'VEZ 2: LA CUENTAS',330,1050,pop(t,a2),66,INK,WHITE,-.03)
        c.restore()
        v=.62-.27*ease(t,s[2]+.3)-.26*ease(t,a2+.4);battery(c,800,960,1.05+.1*max(0,sin((t-a2-.4)*8))*(t<a2+.8 and t>a2+.4),v,t)
def s6(c,t,s):
    bg(c,hx('6FA8C9'),hx('C5DDE3'))
    for x,k in((120,1),(930,1.2)):rr(c,x-25,900,50,400,10,hx('7A4E31'));cloud(c,x,880,1.5*k,hx('4F9A5B'))
    floor(c,hx('6DB36A'),1220);shadow(c,540,G+20,460)
    dk=ease(t,s[1]+1.2,1.6);c.set_source_rgba(.1,.12,.3,.28*dk);c.paint()
    u=max(0,t-s[1]-1.35);dx=560*cl(u/1.3)**1.7
    for bx in(170,910):rr(c,bx-20,1190,40,200,8,hx('4A4F5C'))
    rr(c,90,1010,900,60,16,hx('C9803F'));rr(c,90,1090,900,60,16,hx('C9803F'))
    rr(c,70,1195,940,50,16,hx('D9924F'))
    list_=t<s[1]+1.2
    lk=(.9,0)
    for i,(x,sg,kw) in enumerate(((235,-1,dict(shirt=hx('E86AA0'),style='long',hair=hx('6B2E1F'),skin=hx('F2C6A0'))),(845,1,dict(shirt=hx('F2C230'),style='cap',skin=hx('A9683F'),hair=hx('201418'))))):
        X=x+sg*dx;w='sit' if u<=0 else 'walk'
        guy(c,X,G+(0 if u<=0 else 20),t,.88,flip=-sg if u<=0 else sg,L=(-110,-50),R=(110,-50),tie=False,legs=w,spd=14,eyes='open' if list_ else 'wide',mouth='smile' if t<s[1]+.4 else('line' if list_ else 'wavy'),look=(.8,0) if u<=0 else (.4,0),seed=i+1,**kw)
    guy(c,540,G,t,.98,L=(-150,-160+25*sin(t*10)),R=(150,-160-25*sin(t*10)),bL=-40,bR=40,legs='sit',eyes='half' if u>.8 else 'angry',mouth='talk' if u<.9 else 'frown',look=(0,0))
    k=ease(t,.9,.7)
    if k>0:
        cy=612
        for i in range(24):
            q=(t*1.9+i*.37)%1;x=360+(i*53)%370
            if dk>.2 or i%2:line(c,[(x,cy+70+q*600),(x-8,cy+110+q*600)],9,hx('3C8FD9')) if cy+110+q*600<1300 else None
        cloud(c,540+10*sin(t*2),lerp(300,cy,k),1.35*k+.0,hx('5D6678'))
        if t>s[2]+.4 and (t*2.2)%1<.35:poly(c,[(300,720),(240,830),(285,830),(255,930),(360,800),(310,800),(350,720)],YEL)
    if .9<t<s[1]+1.2:pass
    cobro(c,t,2,'TU GENTE')
def s7(c,t,s):
    bg(c,hx('D94F4F'),hx('8E2C4C'));m=t>=s[1]
    if not m:
        rays(c,540,850,WHITE,t,al=.08);floor(c,hx('5E1B36'));shadow(c,540,G,230)
        # musculo que se desinfla
        d=cl((t-1.5)/1.2);wob=6*sin(t*30)*(0<d<1)
        guy(c,540+wob,G,t,1.2,L=(-190,-330+290*d),R=(190,-330+290*d),bL=90*(1-d)+20*d,bR=-90*(1-d)-20*d,hy=22*d,eyes='open' if d<.4 else 'half',mouth='smile' if d<.4 else 'frown',look=(0,0 if d<.4 else .6))
        with at(c,540,610-60*0,1.05*pop(t,.3)*(1-.45*d),wob*.01):
            poly(c,[(20,-120),(-85,20),(-5,20),(-30,125),(85,-25),(5,-25),(50,-120)],YEL if d<.6 else GREY,12)
        for i in range(8):
            q=(t*1.5+i/8)%1
            if 0<d<1:el(c,540+(80+q*330)*cos(i*.8+3.4),610+(80+q*180)*sin(i*.8),14*(1-q)+4,None,WHITE,6)
        cobro(c,t,3,'TU PODER')
    else:
        u=t-s[1];bg(c,hx('3E4A78'),hx('5C6CA5'));floor(c,hx('2C3459'),1240)
        op=ease(u,1.7,.6)
        # puerta
        gl=.5+.5*op
        if op>0:rays(c,820,950,hx('FFF3B0'),t,18,.2,.22*op)
        rr(c,650,640,340,620,12,hx('FFF3B0') if op>.02 else hx('7A4A2B'),14)
        if op<1:
            ww=340*(1-op*.82);poly(c,[(650,640),(650+ww,640+50*op),(650+ww,1260+50*op),(650,1260)],hx('B5713F'));el(c,650+ww-40*(1-op*.6),960,16*(1-op*.4),16,YEL,7)
        else:poly(c,[(650,640),(711,690),(711,1310),(650,1260)],hx('B5713F'))
        rr(c,690,520,260,90,16,GRN);text(c,'SALIDA',820,565,68)
        for i,(q,x,y,r) in enumerate((('EL JEFE',210,330,-.05),('EL CLIMA',560,270,.03),('LA SUERTE',250,560,.04))):
            k=pop(u,.15+i*.4)
            if k>0:
                with at(c,x,y,k,r):rr(c,-165,-75,330,150,14,CREAM);text(c,q,0,0,64,RED,maxw=290);el(c,0,-75,13,None,RED,6)
        i=int(u/.4)%3;tg=[(-190,-420),(110,-430),(-200,-300)][i] if u<2 else (-190+20*sin(t*14),-400)
        shadow(c,330,G+20,190);guy(c,330,G+10,t,1.02,L=tg if tg[0]<0 else(-140,-40),R=tg if tg[0]>0 else(130,-60),bL=-30,bR=30,eyes='angry',mouth='talk',look=(-.7,-.8) if tg[0]<0 else(.5,-.9))
def s8(c,t,s):
    bg(c,hx('1D8A7A'),hx('5CC4A8'))
    for i in range(6):
        for j in range(8):el(c,90+i*190+(j%2)*90,130+j*150,14,None,hx('2B9C8B'),0)
    floor(c,hx('8A5A3C'),1230)
    if t<s[1]:
        rays(c,540,800,WHITE,t,al=.08)
        shadow(c,540,G+10,200);guy(c,540,G,t,1.15,L=(-120,-60),R=(170,-250),bR=60,eyes='open',mouth='smile',look=(.7,-.2))
        # máscara de queja
        k=pop(t,.35)
        label(c,'¡CUIDADO!',540,280,pop(t,.12)*(1+.03*sin(t*18)),140,RED,WHITE,-.05)
        with at(c,800,870,k,.1*sin(t*6)):
            rr(c,-150,-190,300,380,40,YEL);text(c,'LA QUEJA',0,-120,58,INK);text(c,'"Ya estás',0,-20,52,INK);text(c,'haciendo',0,42,52,INK);text(c,'algo..."',0,104,52,INK)
        return
    u=t-s[1];a=.2*sin(u*6)
    rr(c,720,330,290,250,24,WHITE);text(c,'DISTANCIA',865,385,48,INK);rr(c,755,430,220,110,14,INK,0);text(c,'0.0 km',865,485,62,GRN)
    el(c,240,460,120,None,CREAM);an=u*1.6;line(c,[(240,460),(240+80*sin(an),460-80*cos(an))],10);line(c,[(240,460),(240+50*sin(an/6),460-50*cos(an/6))],14)
    shadow(c,520,G+30,330)
    with at(c,520+a*120,G+20,1.05,a):
        WD=hx('B5713F')
        c.new_path();c.arc(0,-620,620,pi*.5-.5,pi*.5+.5);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(*INK);c.set_line_width(48);c.stroke_preserve();c.set_source_rgba(*WD);c.set_line_width(28);c.stroke()
        for x0,x1 in((-140,-160),(140,165)):line(c,[(x0,-200),(x1,-30)],44);line(c,[(x0,-200),(x1,-30)],24,WD)
        rr(c,-215,-660,60,480,20,WD);rr(c,-190,-225,370,50,18,WD)
        with at(c,-20,-60):
            guy(c,0,0,t,.95,L=(-60,-20),R=(130,-120+20*sin(t*10)),bR=40,legs='none',hr=-a*.5,eyes='angry',mouth='talk',look=(.6,0))
            for e in(0,1):limb(c,(30+e*30,-140),(190+e*30,-20+e*6),-55,36,NAVY);rr(c,160+e*30,-22,90,40,20,hx('3A2A2A'),9)
        rr(c,-140,-330,290,34,14,WD)
    for e in(-1,1):
        for i in range(3):
            r=400+i*36;al=abs(cos(u*6));c.new_path();c.arc(520,900,r,(0 if e>0 else pi)-.16,(0 if e>0 else pi)+.16);fs(c,None,11,(1,1,1,.75*al))
    if u>1.9:label(c,'MUCHO MOVIMIENTO',540,690-0,pop(u,1.0),64,INK,WHITE,-.02) if 0 else None
    label(c,'CERO AVANCE',540,220,pop(u,2.1),104,YEL,INK,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('F47C9B'),hx('FBB9A8'));rays(c,540,850,WHITE,t,al=.15);floor(c,hx('C94A70'));shadow(c,540,G,210)
        n=.13*sin(t*12);guy(c,540,G,t,1.25,L=(-150,-70),R=(150,-70),hr=n,eyes='wide',mouth='tape',look=(n*4,0))
        k=pop(t,.75)
        if k>0:
            with at(c,540,780,k,.0):
                for a in((-190,-190,190,190),(-190,190,190,-190)):line(c,[a[:2],a[2:]],76);line(c,[a[:2],a[2:]],50,RED)
        label(c,'ESTO NO',540,300,pop(t,.75),130,INK,WHITE,-.04)
    elif t<s[2]:
        u=t-s[1];bg(c,hx('43B97F'),hx('B6EBC0'));floor(c,hx('2D8A5C'),1240)
        rr(c,190,330,700,560,20,WHITE,14);text(c,'PROBLEMA',540,400,68,RED)
        k=ease(u,.3,.7);line(c,[(540,450),(540,450+90*k)],14)
        if k>=1:line(c,[(510,512),(540,545),(570,512)],14)
        if u>.8:text(c,'PASO 1',540,610,68*pop(u,.8),NAVY)
        if u>1.2:text(c,'PASO 2',540,695,68*pop(u,1.2),NAVY)
        if u>1.7:
            with at(c,540,800,pop(u,1.7)):line(c,[(-45,0),(-12,34),(55,-40)],40);line(c,[(-45,0),(-12,34),(55,-40)],22,GRN)
        guy(c,240,G+20,t,.92,R=(150,-330+15*sin(t*8)),bR=30,eyes='open',mouth='talk',look=(.6,-.7))
        guy(c,850,G+20,t,.92,flip=-1,R=(130,-230),bR=60,shirt=hx('E86AA0'),tie=False,style='long',hair=hx('6B2E1F'),skin=hx('F2C6A0'),eyes='happy',mouth='smile')
        label(c,'HABLAR PARA RESOLVER',540,215,pop(u,.1),78,GRN,WHITE,-.02)
    else:
        u=t-s[2];bg(c,hx('7A3FA0'),hx('C25BA8'));floor(c,hx('4E2470'),1330)
        poly(c,[(330,1400),(540,900),(750,1400)],None,34);poly(c,[(330,1400),(540,900),(750,1400)],hx('9AA3B2'),14) if 0 else None
        for lw,q in((64,INK),(42,YEL)):el(c,540,880,440,None,None,lw,q)
        for i in range(18):
            a=i*pi/9-u*3;line(c,[(540+400*cos(a),880+400*sin(a)),(540+436*cos(a),880+436*sin(a))],14)
        el(c,540,880,26,None,RED)
        guy(c,540,1268,t,.92,L=(-120+50*sin(t*14),-110),R=(120+50*sin(t*14),-110),legs='walk',spd=14,lean=.12,eyes='wide',mouth='talk',look=(.7,0),sweat=True)
        for i in range(8):
            q=u*1.4-i*.3
            if q>0:coin(c,860+90*q,1210-420*q+640*q*q,38,q*8)
        label(c,'REPETIRLO SIN MOVERTE',540,215,pop(u,.1),78,RED,WHITE,-.02);label(c,'$ $ $',540,360,pop(u,1.7),110,YEL,INK,.03)
def s10(c,t,s):
    bg(c,hx('1B1B4B'),hx('4A2E86'))
    for i in range(40):
        x,y=(i*271)%1080,(i*389)%1250;spark(c,x,y,(8+(i%4)*4)*(1+.35*sin(t*4+i)),hx('FFF1B8'),0)
    el(c,540,2050,1100,720,hx('6A48B0'));shadow(c,540,G+15,200)
    q=t>=s[1]
    guy(c,540,G,t,1.02,L=(-110,-60) if not q else(-210,-230),R=(48,-232) if not q else(210,-230),bL=30,bR=70 if not q else 40,eyes='open' if not q else 'open',mouth='line' if not q else 'o',look=(.6*sin(t*2),-.8) if not q else(0,-.9))
    if not q:
        with at(c,540,500,1.0*pop(t,.3)*(1+.04*sin(t*5)),.09*sin(t*3)):text(c,'?',0,0,520,YEL,16)
    else:
        with at(c,540,470,pop(t,s[1]-.05),-.02):
            rr(c,-440,-210,880,420,50,CREAM,14);text(c,'¿PUEDO HACER',0,-105,116,INK);text(c,'ALGO',0,10,130,RED);text(c,'CON ESTO?',0,122,116,INK)
        for x,w,f,a in((235,'SÍ',GRN,.5),(845,'NO',RED,.68)):
            k=pop(t,s[1]+a)
            if k>0:
                with at(c,x,1130+8*sin(t*5+x),k):rr(c,-14,60,28,260,8,hx('B5713F'));rr(c,-115,-85,230,170,30,f);text(c,w,0,0,120)
def s11(c,t,s):
    bg(c,hx('FFD84D'),hx('FFF0B3'))
    for i in range(8):
        for j in range(9):rr(c,i*145-20,j*145+30,135,135,12,hx('FFE585'),0)
    fx=t>1.75
    rr(c,560,980,560,480,12,hx('4DA6E0'));rr(c,520,930,620,80,20,WHITE);rr(c,600,1060,220,330,10,hx('3B8EC7'),8);rr(c,860,1060,220,330,10,hx('3B8EC7'),8)
    floor(c,hx('D98B3A'),1420)
    # grifo
    for lw,q in((84,INK),(62,GREY)):
        c.new_path();c.move_to(900,925);c.line_to(900,700);c.curve_to(900,560,690,560,690,700);c.line_to(690,740);c.set_source_rgba(*q);c.set_line_width(lw);c.set_line_cap(C.LINE_CAP_BUTT);c.stroke()
    rr(c,640,735,100,34,10,GREY);el(c,900,790,46,None,RED)
    if not fx:
        for i in range(3):
            q=(t*2.2+i/3)%1;y=775+q*150;el(c,690,y,12,20,hx('3C8FD9'),6)
        for i in range(6):
            q=(t*3+i/6)%1;a=-2.6+i*.4;el(c,900+(50+q*170)*cos(a),790+(50+q*170)*sin(a)+q*q*90,11,None,hx('3C8FD9'),5)
    shadow(c,330,G+45,190)
    w=.35*sin(t*13) if not fx else 0
    hx_,hy_=(330,-245+45*w) if not fx else (185,-400)
    guy(c,330,G+40,t,1.15,L=(-140,-50) if not fx else(-170,-380),R=(hx_*.72 if not fx else 175,hy_),bR=20,bL=30 if not fx else -30,eyes='open' if not fx else 'happy',mouth='line' if not fx else 'grin',look=(.8,.3))
    px,py=(330+1.15*hx_*.72,G+40-1.15*150+1.15*hy_) if not fx else(330+1.15*175,G+40-1.15*150+1.15*hy_)
    with at(c,px,py,1.1,1.35+w if not fx else .3):
        rr(c,-20,-190,40,230,14,hx('D5DAE3'));poly(c,[(-52,-265),(-20,-265),(-20,-222),(20,-222),(20,-265),(52,-265),(52,-190),(22,-165),(-22,-165),(-52,-190)],hx('D5DAE3'))
    label(c,'¿SÍ? HAZLO HOY',540,250,pop(t,.12),110,GRN,WHITE,-.03)
    label(c,'¡Listo!',760,480,pop(t,1.8),100,WHITE,INK,.07)
    if fx:
        for i in range(6):spark(c,600+(i*97)%420,560+(i*173)%330,30*abs(sin(t*5+i)))
def s12(c,t,s):
    bg(c,hx('FF9E6B'),hx('FFE0A3'));el(c,790,560,150,None,YEL)
    o=t*110
    for i in range(4):x=(i*460-o*.3)%1840-380;poly(c,[(x-330,1240),(x,650+(i%2)*110),(x+330,1240)],hx('8C6BB8') if i%2 else hx('A580C9'))
    floor(c,hx('5DB36A'),1220);rr(c,-60,1330,1250,90,10,hx('E8C98A'),0)
    for i in range(6):x=(i*230-o*2.4)%1380-150;line(c,[(x,1465),(x+12,1430),(x+24,1465)],9)
    d=1.75;off=t>d;u=max(0,t-d)
    ln=.2*(1-ease(t,d,.4))
    shadow(c,520,G+5,190)
    if not off:
        with at(c,300,G-420,1,.1*sin(t*7)):
            rr(c,-150,-190,300,380,70,hx('7A4E31'));rr(c,-125,-65,250,150,16,CREAM,8);text(c,'LO QUE NO',0,-22,46,INK);text(c,'CONTROLO',0,32,46,INK)
    guy(c,520+u*18,G,t,1.12,legs='walk',spd=6 if not off else 9,lean=ln,L=(-30,-150) if not off else(-120-40*sin(t*9),-70),R=(110,-60) if not off else(120-40*sin(t*9),-70),eyes='half' if not off else 'happy',mouth='wavy' if not off else 'smile',look=(.5,0),sweat=not off)
    if off:
        x=300-520*u;y=G-420+900*min(u,.62)**2*1.0
        with at(c,x,min(y,G-150),1,-u*5):
            rr(c,-150,-190,300,380,70,hx('7A4E31'));rr(c,-125,-65,250,150,16,CREAM,8);text(c,'LO QUE NO',0,-22,46,INK);text(c,'CONTROLO',0,32,46,INK)
        for i in range(3):
            q=(u*.8+i/3)%1;note(c,650+q*220,830-q*250+20*sin(q*9),1.4*min(1,(1-q)*4))
    label(c,'¿NO? SUÉLTALO',540,250,pop(t,.12),112,RED,WHITE,-.03)
def s13(c,t,s):
    e=t>=s[2]
    if t<s[1]:bg(c,hx('59C3EE'),hx('D8F3FB'));cloud(c,220+t*20,420,.8,WHITE,8);cloud(c,860+t*14,330,.9,WHITE,8);floor(c,hx('6B7083'),760)
    if t<s[1]: poly(c,[(440,765),(640,765),(1400,1930),(-320,1930)],hx('565B6E'))
    if t<s[1]:
        for x,y,k,q,i in((235,960,.52,hx('8C6BD1'),1),(845,960,.52,GRN,2),(540,905,.4,RED,3)):front(c,x,y,k,q,t,i)
        front(c,540,1420,1.25,YEL,t,0);label(c,'UN DÍA SIN QUEJAS',540,235,pop(t,.12),88,GRN,WHITE,-.03);return
    if not e:
        u=t-s[1];n=u>1.45
        bg(c,hx('F6E7C8') if not n else hx('CDE8F6'),hx('E9CFA0') if not n else hx('9CCBE6'));rays(c,540,860,WHITE,t,al=.3)
        with at(c,540,880,1.0*pop(u,1.45 if n else 0,.3),.03*sin(t*4)):
            if not n:
                rr(c,-300,-250,600,500,70,hx('343A4C'))
                for i,q in enumerate((RED,hx('8A6B1E'),hx('2B6B45'))):el(c,(i-1)*185,-50,75,None,q)
                text(c,'TRÁFICO',0,130,120)
            else:rr(c,-300,-330,600,660,40,WHITE,14);rr(c,-300,-330,600,170,40,RED,14);text(c,'LUNES',0,-245,130);text(c,'28',0,80,340,INK)
        with at(c,790,1230,pop(u,.75 if not n else 2.15,.25),-.18):rr(c,-240,-75,480,150,20,WHITE,0);rr(c,-240,-75,480,150,20,None,16,RED);text(c,'IGUALITO',0,0,100,RED)
        return
    u=t-s[2];bg(c,YEL,ORG);rays(c,540,900,WHITE,t,18,.4,.35)
    k=lerp(1.7,2.0,ease(u,0,1.3))
    shadow(c,540,G+300,300);guy(c,540,G+330,t,k,L=(-130,20),R=(130,20),eyes='happy',mouth='grin',hr=.05*sin(t*5))
    label(c,'ÉL CAMBIÓ',540,235,pop(u,.35),130,TEAL,WHITE,-.03)
    for i in range(8):a=i*pi/4+.3;spark(c,540+440*cos(a),760+430*sin(a)*.8,40*abs(sin(t*4+i)))
def front(c,x,y,k,col,t,i):
    with at(c,x,y+2*sin(t*22+i),k):
        for e in(-1,1):rr(c,e*215-50,-70,100,120,24,hx('2A2733'))
        c.new_path();c.move_to(-240,-230);c.line_to(-175,-500);c.curve_to(-160,-545,160,-545,175,-500);c.line_to(240,-230);c.close_path();fs(c,col)
        P=[(-195,-235),(-145,-490),(145,-490),(195,-235)];poly(c,P,hx('CDEBFA'),8)
        c.save();c.new_path();[c.line_to(*p) for p in P];c.close_path();c.clip()
        if i==0:head(c,0,-318,t,'happy','whistle',(0,0),.8,.09*sin(t*6))
        else:head(c,0,-318,t,'angry','talk',(0,0),.8,.06*sin(t*13+i),skin=[SKIN,hx('A9683F'),hx('F2C6A0'),hx('C98A5B')][i],style=['tuft','cap','long','flat'][i],hair=hx('2A1B22'),seed=i)
        c.restore();poly(c,P,None,9)
        rr(c,-285,-245,570,215,60,col)
        for e in(-1,1):el(c,e*205,-150,44,None,hx('FFF3B0'))
        rr(c,-110,-170,220,70,20,hx('3A3F4F'));rr(c,-300,-65,600,58,24,hx('D5DAE3'))
        if i==0:
            for j in range(4):
                q=(t*.7+j/4)%1;note(c,(-1 if j%2 else 1)*(300+40*sin(q*7)),-420-q*260,1.5*min(1,(1-q)*4,q*6))
        elif (t*1.5+i*.4)%1<.55:text(c,'#@!&',0,-620,110,RED,9)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('FF7E5F'),hx('FFD27A'));sy=820-60*t;rays(c,760,sy,hx('FFF3B0'),t,18,.12,.3);el(c,760,sy,170,None,YEL)
        u=cl((t-1.5)/1.0);st=[(i*170-60,1500-i*115) for i in range(9)]
        for i in range(8,-1,-1):rr(c,st[i][0],st[i][1],1300,900,14,hx('7A3FA0') if i%2 else hx('8E50B5'))
        p=0 if t<1.45 else (t-1.45)*2.4;n=min(int(p),3);f=min(p-n,1) if p<4 else 1
        i0=1+n;x=lerp(st[i0][0],st[i0+1][0],f if t>=1.45 else 0)+85;y=lerp(st[i0][1],st[i0+1][1],f if t>=1.45 else 0)-70*sin(pi*f)*(t>=1.45)
        go=t>=1.45
        guy(c,x,y,t,.88,legs='walk' if go else 'stand',L=(-150,-160) if go else(-120,0),R=(150,-190) if go else(120,0),bL=-50 if go else 20,bR=50 if go else -20,eyes='open' if go else 'half',mouth='grin' if go else 'frown',look=(.6,-.6) if go else(0,.7))
        label(c,'QUEJARTE',300,230,pop(t,.15),96,GREY,WHITE,-.03);label(c,'MOVERTE',760,370,pop(t,1.45),120,GRN,WHITE,.03)
        if t>.7:
            k=ease(t,.7,.25);line(c,[(90,250),(90+430*k,212)],20,RED)
    else:
        u=t-s[1];bg(c,hx('1FA8A0'),hx('0F5E70'));rays(c,540,900,WHITE,t,al=.12)
        floor(c,hx('0B4757'));shadow(c,370,G+30,230)
        guy(c,370,G+20,t,1.3,L=(-140,-30),R=(70,-150),bR=60,front='L',eyes='open',mouth='smile',look=(0,0),hr=.04*sin(t*4),brow=-6)
        # mano señalando a cámara
        q=1+.07*sin(t*9)
        with at(c,480,1100,1.35*pop(u,.1)*q):rr(c,-62,-58,124,116,44,SKIN);el(c,0,-14,34,38,SKIN);[line(c,[(-34+i*24,32),(-34+i*24,54)],8) for i in range(4)]
        with at(c,820,900,pop(u,.45),.06+.02*sin(t*4)):receipt(c,-205,-330,410,640,[('Cliente:',''),('TÚ',''),('Quejas:','¿?')],50,'FACTURA',('TOTAL','$?'))
        label(c,'¿Y TÚ?',540,270,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
