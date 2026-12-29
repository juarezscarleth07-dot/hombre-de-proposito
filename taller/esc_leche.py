from kit import *
from esc import floor,G
KEY=set('pasta palabras octavio mecha impresora semáforo silla leche gritó barco silencio olla presión válvula humano razón volumen propósito aviso dientes puños pausa respira diez caliente guárdalo mañana pata perdón excusas pero trapos juntos riéndose carácter enojas'.split())
SH=hx('6B4FC9');HR=hx('8E95A6');SK=hx('DFA077');HOT=hx('F0705A');MILK=hx('FDFDFF');MS=hx('C9D6EA')
KS=dict(shirt=hx('3DB865'),pants=hx('3A5BB0'),skin=hx('EDB48C'),hair=hx('3B2418'),style='tuft',tie=False)
def oct_(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('4A4038'),skin=SK,hair=HR,style='flat',must=True,tie=False),**h})
def nico(c,x,y,t,k=.62,**h):guy(c,x,y,t,k,**{**KS,**h})
def mixc(a,b,k):return tuple(lerp(p,q,cl(k)) for p,q in zip(a,b))
def steam(c,x,y,e,t,k=1,n=4):
    for i in range(n):
        q=(t*1.7+i/n)%1;el(c,x+e*q*170*k,y-q*60*k+10*sin(i*3+t*5),(12+34*q)*k,None,(1,1,1,1-q*.8),5)
def glass(c,x,y,k=1,r=0,lvl=.75):
    with at(c,x,y,k,r):
        poly(c,[(-62,-190),(62,-190),(48,0),(-48,0)],(.88,.96,1,.75),0)
        if lvl>0:
            a=-190*lvl;w=48+14*lvl;poly(c,[(-w+5,a),(w-5,a),(44,-5),(-44,-5)],MILK,0);line(c,[(-w+5,a),(w-5,a)],6,MS)
        poly(c,[(-62,-190),(62,-190),(48,0),(-48,0)],None,10)
def puddle(c,x,y,k=1):
    if k<=0:return
    with at(c,x,y,k):
        B=[(0,0,210,44),(-150,8,95,28),(160,12,110,30),(60,24,120,30)]
        for a in B:el(c,*a,INK,20)
        for a in B:el(c,*a,MILK,0)
        el(c,-40,-8,70,10,MS,0)
def table(c,x,y,w,col=hx('B5713F')):
    for e in(-1,1):rr(c,x+e*(w/2-60)-22,y+20,44,G-y-10,10,col)
    rr(c,x-w/2,y,w,50,16,col)
def rag(c,x,y,col,k=1,r=0):
    with at(c,x,y,k,r):poly(c,[(-80,-40),(-20,-55),(60,-42),(85,20),(40,50),(-50,42),(-90,15)],col,10);line(c,[(-50,-10),(45,-18)],6,WHITE);line(c,[(-50,14),(45,8)],6,WHITE)
def paste(c,pts,w=70):
    def go(ww,col,dx=0):
        c.new_path();c.move_to(pts[0][0],pts[0][1]+dx);[c.line_to(a,b+dx) for a,b in pts[1:]];c.set_source_rgba(*col);c.set_line_width(ww);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    go(w+20,INK);go(w,WHITE);go(w*.2,hx('4FC3E8'),-w*.2);go(w*.2,RED,w*.22)
def tube(c,x,y,k,r,sq=0):
    with at(c,x,y,k,r):
        rr(c,205,-48,80,96,14,WHITE);c.new_path();c.move_to(-300,-140);c.curve_to(-120,-130+sq*90,0,-130+sq*70,215,-70);c.line_to(215,70);c.curve_to(0,130-sq*70,-120,130-sq*90,-300,140);c.close_path();fs(c,hx('25B5B0'))
        rr(c,-335,-150,56,300,8,hx('F4F7FA'));text(c,'PASTA',-40,0,84*(1-.3*sq),WHITE,8)
def s1(c,t,s):
    m=t>=s[1];bg(c,hx('FF7E9D') if m else hx('34B7E8'),hx('FFD3C2') if m else hx('C6F1FF'));rays(c,540,900,WHITE,t,al=.16);floor(c,hx('B23C62') if m else hx('1A7BA8'))
    if not m:
        q=ease(t,.35,1.9);tube(c,350,800,1.05,.0,q*.9)
        for e in(-1,1):limb(c,(-40,1330) if e>0 else (-40,560),(330,800+e*(140-50*q)),40*e,58,SH);el(c,330,800+e*(140-50*q),50,40,SK)
        n=int(3+95*q);pts=[]
        for i in range(n):
            u=i/97;pts.append((665+min(1,u*4)*170+max(0,u-.25)*(-60)+130*sin(max(0,u-.25)*24)*(u>.25),800+max(0,u-.12)*690))
        paste(c,pts,72)
    else:
        u=t-s[1];pts=[(330+i*9+0*i,1335+22*sin(i*.55)) for i in range(70)];paste(c,pts,60)
        oct_(c,310,G,t,1.1,L=(150,-150+20*sin(t*18)),R=(215,-110+20*sin(t*18+1)),bL=30,bR=30,eyes='angry',mouth='wavy',look=(.8,.4),sweat=True)
        tube(c,740,1080,.8,pi+.05*sin(t*18),.8);paste(c,[(500,1090),(470,1130+8*sin(t*18)),(500,1190),(470,1250)],46)
        for e,(x,y) in enumerate(((620,900),(880,890),(960,1230))):el(c,x,y,20+5*e,None,WHITE,8)
    label(c,'LO QUE DICES ENOJADO',540,210,1,88,INK,WHITE,-.02);label(c,'NO VUELVE ATRÁS',540,365,1,108,YEL,INK,.02)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('F2503B'),hx('FFB26B'));rays(c,250,960,YEL,t,18,.3,.35);head(c,250,960,t,'angry','talk',look=(.6,0),k=1.75,skin=HOT,hair=HR,style='flat',must=True)
        for i,(w,x,y) in enumerate((('¡SIEMPRE!',730,560),('¡NUNCA!',800,800),('¡TÚ!',830,1040),('¡OTRA VEZ!',740,1290))):
            k=pop(t,.1+i*.28,.25)
            if k>0:label(c,w,lerp(330,x,ease(t,.1+i*.28,.35)),lerp(1000,y,ease(t,.1+i*.28,.35))+6*sin(t*20+i),k,88,[WHITE,YEL,hx('8FE3FF'),WHITE][i],INK,.05*(-1)**i)
    elif t<s[2]:
        bg(c,hx('27B59B'),hx('C5F5DE'));rays(c,540,850,WHITE,t,al=.2);floor(c,hx('16705F'));shadow(c,540,G,220);oct_(c,540,G,t,1.25,L=(-120,-20),R=(120,-20),bL=60,bR=-60,eyes='half',mouth='line',look=(.3,0));label(c,'OCTAVIO',540,330,pop(t,s[1]+.05),160,YEL,INK,-.04)
    else:
        u=t-s[2];bg(c,hx('FFC93C'),hx('FFEDB0'));rays(c,540,960,WHITE,t,16,.2,.35);floor(c,hx('C98A1A'))
        if u<2.75:
            j=7*sin(t*45)*(u>1.7);el(c,540+j,1010,350,None,hx('2B2838'),14);el(c,400+j,840,70,40,(1,1,1,.35),0)
            rr(c,465+j,605,150,90,16,hx('4A465C'))
            head(c,540+j,1030,t,'angry','line',k=1.25,skin=mixc(SK,HOT,u/2.5),hair=HR,style='none',must=True)
            if u<1.7:curve(c,(540,610),(600,540),(650,570),20,hx('E8C98A'),7);spark(c,655,565,50+12*sin(t*30),YEL);label(c,'¿MECHA CORTA?',540,290,pop(u,.1),104,INK,WHITE,-.03)
            else:label(c,'SIN MECHA',540,290,pop(u,1.75),130,RED,WHITE,.03);steam(c,680,640,1,t);steam(c,400,640,-1,t)
        else:
            v=u-2.75;k=pop(v,0,.2)
            poly(c,[(540+(560 if i%2==0 else 330)*k*cos(i*pi/11+.1*sin(t*30)),950+(600 if i%2==0 else 360)*k*sin(i*pi/11)) for i in range(22)],ORG,16);poly(c,[(540+(390 if i%2==0 else 240)*k*cos(i*pi/11),950+(420 if i%2==0 else 260)*k*sin(i*pi/11)) for i in range(22)],YEL,12);text(c,'¡BUM!',540,950,230*max(.1,k),WHITE,18)
def s3(c,t,s):
    if t<1.42:
        bg(c,hx('8A6BE8'),hx('DCCFFF'));floor(c,hx('4C35A0'));rr(c,560,1130,440,260,16,hx('B5713F'));j=8*sin(t*40)
        poly(c,[(660,820),(900,820),(890,640),(670,640)],WHITE,10);rr(c,590+j,810,380,320,34,hx('E4E8F0'));rr(c,640+j,850,120,50,10,hx('2F3550'));text(c,'ERROR',700+j,876,34,RED)
        for i in range(7):poly(c,[(640+j+i*40,1010),(680+j+i*40,1010),(672+j+i*40,1130+30*sin(t*12+i)),(648+j+i*40,1130+30*sin(t*12+i))],WHITE,7)
        for i in range(4):q=(t*1.1+i/4)%1;poly(c,[(780+(i-1.5)*220*q,640-300*sin(q*pi)+q*300),(850+(i-1.5)*220*q,650-300*sin(q*pi)+q*300),(820+(i-1.5)*220*q,720-300*sin(q*pi)+q*300)],WHITE,7)
        oct_(c,300,G,t,1.1,L=(-150,-280+30*sin(t*20)),R=(190,-250+30*sin(t*20+2)),eyes='angry',mouth='talk',look=(.9,0),skin=mixc(SK,HOT,.6));label(c,'VS. IMPRESORA',540,290,pop(t,.05),104,INK,WHITE,-.03)
    elif t<s[1]:
        bg(c,hx('4FC0F0'),hx('D9F5FF'));cloud(c,220,520,.7,WHITE,8);floor(c,hx('5B606E'));rr(c,775,900,50,490,10,GREY);rr(c,690,430,220,520,50,hx('2F3550'))
        for i,q in enumerate((RED,hx('6B5A20'),hx('1F5A35'))):el(c,800,525+i*165,66,None,q,10)
        el(c,800,525,96,None,(1,.3,.25,.25),0);oct_(c,330,G,t,1.1,L=(-120,-60),R=(175,-330+20*sin(t*22)),bR=20,eyes='angry',mouth='talk',look=(.8,-.7),skin=mixc(SK,HOT,.8));steam(c,330+140,G-520,1,t,.8);steam(c,330-140,G-520,-1,t,.8);label(c,'VS. SEMÁFORO',540,270,pop(t,1.42,.25),104,INK,WHITE,.03)
    else:
        u=t-s[1];bg(c,hx('FF9A5C'),hx('FFE3C0'));floor(c,hx('A34E22'));B=hx('B5713F')
        for x,yy in((730,G),(960,G)):rr(c,x-20,1150,40,yy-1150,8,B)
        rr(c,700,1110,290,56,14,B);rr(c,930,730,54,400,14,B);rr(c,900,740,60,60,10,B) if 0 else None
        for ex in(790,890):el(c,ex,1138,15,None,WHITE,6);el(c,ex-6,1138,6,None,INK,0)
        hop=abs(sin(t*8))*60;k=1.08;x=380;y=G-hop;shadow(c,x,G,150)
        limb(c,(x-30,y-160),(x-30,y-24),0,38,hx('4A4038'));rr(c,x-66,y-36,92,42,20,hx('3A2A2A'),9)
        oct_(c,x,y,t,k,legs='none',L=(95,30),R=(200,10),bL=40,bR=30,eyes='wide',mouth='talk',sweat=True,skin=mixc(SK,HOT,.5),front='')
        limb(c,(x+35,y-160),(x+190,y-120),-70,38,hx('4A4038'));el(c,x+225,y-135,62,34,SK)
        z=30+9*sin(t*16);el(c,x+282,y-160,z,None,RED);el(c,x+196,y-128,27,None,SK,9)
        for i in range(5):a=-1.4+i*.55;line(c,[(x+282+55*cos(a),y-160+55*sin(a)),(x+282+90*cos(a),y-160+90*sin(a))],10,YEL)
        label(c,'SILLA 1 - OCTAVIO 0',540,290,pop(u,.55),92,YEL,INK,-.03)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('FFD75E'),hx('FFF3C9'));dots(c,hx('FFE48F'));floor(c,hx('5AA9A0'))
        nico(c,330,G-105,t,.95,L=(-90,-60),R=(200,-150),eyes='wide' if t>1.4 else 'open',mouth='o' if t>1.4 else 'smile',look=(.8,.3),legs='none');table(c,470,1130,820)
        q=cl((t-1.3)/.55);a=q*1.75
        if q<1:glass(c,lerp(690,830,q),1130+230*q*q,1.15,a,.75*(1-q*.6))
        else:glass(c,830,1345,1.15,pi/2+.03*sin(t*30)*max(0,2.3-t),0)
        if t>1.6:
            puddle(c,700,1385,ease(t,1.6,.6)*1.15)
            for i in range(8):p=(t-1.7)/.6;el(c,820+(i-3.5)*110*cl(p),1340-260*sin(pi*cl(p))*(.6+.1*(i%4)),16+i%3*5,None,MILK,7) if 0<p<1 else None
        label(c,'UPS',540,320,pop(t,1.7),180,WHITE,INK,-.05)
    else:
        u=t-s[1];j=12*sin(t*50)*(u<2.6);bg(c,hx('20325E'),hx('4C6FA8'))
        for i in range(9):line(c,[((i*140-t*300)%1200-60,120+i*50),((i*140-t*300)%1200-100,240+i*50)],7,(1,1,1,.35))
        poly(c,[(500,560),(1040,560),(980,1440),(560,1440)],(.85,.93,1,.25),0);c.save();poly(c,[(512,840),(1030,840),(980,1440),(560,1440)],MILK,0)
        with at(c,770,850+10*sin(t*4),.62,-.38-.05*sin(t*5)):poly(c,[(-250,-90),(300,-90),(220,90),(-190,90)],RED,16);rr(c,-120,-200,240,110,14,WHITE,14);[rr(c,-90+i*90,-300,50,105,8,ORG,13) for i in range(2)];[el(c,-80+i*80,-145,18,None,hx('4FC3E8'),8) for i in range(3)]
        c.restore();poly(c,[(530,885),(1022,885),(980,1436),(560,1436)],MILK,0)
        for i in range(4):c.new_path();c.arc(590+i*122,890,55,1.1*pi,1.9*pi);fs(c,MILK,9,MS)
        poly(c,[(500,560),(1040,560),(980,1440),(560,1440)],None,16);floor(c,hx('16233F'),1440)
        oct_(c,265+j,1470,t,1.15,L=(-120,-330),R=(140,-330),eyes='wide',mouth='talk',look=(.8,0),skin=HOT);label(c,'¡¡LA LECHEEE!!',540+j,290,pop(u,.2)*(1+.03*sin(t*30)),124,RED,WHITE,-.04)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('6FD6C5'),hx('E4FFF6'));floor(c,hx('2C8F80'),1000,);x=540+300*sin(t*7);puddle(c,540,1230,1.7*(1-ease(t,.2,1.3)))
        limb(c,(x*.4+400,1900),(x,1250),30,90,SH);rag(c,x,1225,hx('FF8A9E'),1.7,.2*sin(t*7))
        for i in range(5):spark(c,170+i*185,1110+(i%2)*260,40*abs(sin(t*5+i))*ease(t,.7,.5)+1,YEL)
        clock(c,540,680,190,0,t*3.8,WHITE,YEL);label(c,'1 MINUTO',540,320,pop(t,.2),130,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('3B3F66'),hx('767BA6'));floor(c,hx('26294A'));poly(c,[(540,430),(660,560),(420,560)],hx('E0A21B'));line(c,[(540,60),(540,430)],10);poly(c,[(420,565),(660,565),(860,1120),(220,1120)],(1,.9,.55,.16),0)
        oct_(c,215,G-60,t,1.0,legs='none',L=(-60,-60),R=(70,-110),eyes='half',mouth='frown',look=(-.6,.5));nico(c,870,G-90,t,.85,legs='none',L=(-70,-80),R=(60,-60),eyes='half',mouth='frown',look=(.7,.7))
        table(c,540,1130,1000,hx('8A4B2A'))
        for x in(330,750):el(c,x,1118,105,24,WHITE,9);[el(c,x-40+i*40,1103,20,15,[GRN,ORG,GRN][i],6) for i in range(3)]
        for x in(300,790):bubble(c,x,680,230,130,(0,95),'...',pop(u,.35),100)
        label(c,'SILENCIO',540,270,pop(u,.3),130,INK,hx('B8C0FF'),0)
def cooker(c,x,y,k,t,p):
    j=p*9*sin(t*47)
    with at(c,x+j,y,k):
        for e in(-1,1):rr(c,e*330-70,-330,140,70,24,INK)
        rr(c,-290,-460,580,460,70,mixc(hx('C9D2DF'),hx('F2674F'),p));h=-470-20*abs(sin(t*30))*p
        c.new_path();c.move_to(-310,h);c.curve_to(-290,h-140,290,h-140,310,h);c.close_path();fs(c,mixc(hx('AEB9C9'),hx('D9432F'),p),12);rr(c,-60,h-165,120,70,20,INK)
        head(c,0,-225,t,'angry','line',k=1.25,skin=mixc(SK,HOT,p),hair=HR,style='none',must=True)
def s6(c,t,s):
    if t<s[1]:
        q=t/1.25;bg(c,mixc(hx('5BC8E8'),hx('F0705A'),q),hx('FFF0D8'));floor(c,hx('2F6E86'));oct_(c,400,G,t,1.15,L=(-105,-20),R=(105,-20),bL=60,bR=-60,eyes='half' if q<.5 else 'angry',mouth='wavy',skin=mixc(SK,HOT,q))
        rr(c,770,560,110,700,55,WHITE,14);h=600*cl(q);rr(c,792,1240-h,66,h+20,33,RED,0);el(c,825,1290,105,None,RED,14);[line(c,[(890,640+i*110),(940,640+i*110)],10) for i in range(6)];label(c,'¿QUÉ LE PASA?',540,300,pop(t,.05,.25),108,INK,WHITE,-.03)
    else:
        u=t-s[1];p=cl(u/1.6);bg(c,hx('FFB347'),hx('FFE8B0'));rays(c,540,1000,RED,t,16,.3,.12+.15*p);floor(c,hx('8E3A1F'))
        rr(c,250,1370,580,50,14,INK)
        for i in range(7):q=40+22*sin(t*16+i*2);poly(c,[(290+i*74,1370),(325+i*74,1370-q*1.6),(360+i*74,1370)],hx('4FC3E8'),7)
        for e in(-1,1):steam(c,540+e*340,870,e,t,1.2,5)
        cooker(c,540,1320,1.0,t,p);a=lerp(-2.2,.9,p)+.08*sin(t*40);el(c,870,560,120,None,WHITE,14);c.new_path();c.arc(870,560,88,-.7,.6);c.set_source_rgba(*RED);c.set_line_width(26);c.stroke();line(c,[(870,560),(870+80*cos(a-.9),560+80*sin(a-.9))],14);el(c,870,560,16,None,INK,0)
        label(c,'SIN VÁLVULA',540,280,pop(u,1.7),124,RED,WHITE,-.03)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('F58AB0'),hx('FFE0EA'));rays(c,540,900,WHITE,t,al=.25);k=1+.06*sin(t*12)
        with at(c,540,920,k*pop(t,0,.3)):
            c.new_path();c.move_to(0,340);c.curve_to(-520,20,-330,-360,0,-130);c.curve_to(330,-360,520,20,0,340);c.close_path();fs(c,RED,16)
            for e in(-1,1):el(c,e*100,-10,52,58,WHITE,10);el(c,e*88,2,18,None,INK,0);line(c,[(e*170,-110),(e*50,-62)],22)
            c.new_path();c.arc(0,150,50,1.15*pi,1.85*pi);fs(c,None,14)
        label(c,'ES HUMANO',540,330,pop(t,.35),130,INK,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('3657C9'),hx('A9C0FF'));floor(c,hx('1E2F78'));j=6*sin(t*40)
        oct_(c,250,G,t,1.0,L=(-110,-40),R=(150,-235),bR=30,eyes='angry',mouth='talk',look=(.9,0),skin=HOT)
        with at(c,470+j,935,1,-.08):poly(c,[(-90,-40),(-90,40),(260,150),(260,-150)],YEL,13);el(c,260,0,48,152,hx('D98A1A'),12);rr(c,-130,-50,50,100,14,INK)
        for i in range(3):q=(t*1.8+i/3)%1;c.new_path();c.arc(700,910,80+q*230,-.6,.5);fs(c,None,16,(1,1,1,1-q))
        for i,(w,v,col) in enumerate((('VOLUMEN',ease(u,.3,.9),RED),('RAZÓN',.04,GRN))):
            y=360+i*170;rr(c,90,y-65,900,130,30,INK);text(c,w,130,y,74,WHITE,al=0,maxw=330);rr(c,490,y-34,470,68,20,WHITE,8);rr(c,496,y-28,max(20,458*v),56,16,col,0)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('FFC46B'),hx('FFF0CF'));el(c,820,480,120,None,WHITE,0);x=lerp(300,560,t/1.8);y=1090+20*sin(t*4)
        c.new_path();c.move_to(-40,1000);c.curve_to(300,1150,600,1330,800,1130);c.curve_to(960,960,760,760,620,880);c.curve_to(760,560,1140,700,1140,1100);c.line_to(1140,1960);c.line_to(-40,1960);c.close_path();fs(c,RED,16)
        for i in range(4):curve(c,(-40,1130+i*110),(350,1290+i*100),(900,1230+i*110),12,hx('FF8E78'))
        text(c,'ENOJO',800,1370,130,WHITE,10)
        with at(c,x-120,y+90,1,.16):
            el(c,0,0,270,30,YEL,12);oct_(c,0,-8,t,.85,L=(-190,-200),R=(190,-220),eyes='open',mouth='grin',lean=-.08)
        label(c,'CON PROPÓSITO',540,270,pop(t,.7),112,INK,YEL,-.03)
    else:
        u=t-s[1];bl=(t*3)%1<.5;bg(c,hx('FF6B57') if bl and u>.5 else hx('F2938A'),hx('FFE0D0'));floor(c,hx('8E2F3A'));oct_(c,540,1480,t,1.45,L=(-125+4*sin(t*40),-10),R=(125+4*sin(t*40),-10),bL=60,bR=-60,eyes='angry',mouth='line',skin=mixc(SK,HOT,.6),must=True)
        hx_,hy=540,1480-1.45*468
        if u>1.3:rr(c,hx_-72,hy+100,144,70,20,WHITE,10);line(c,[(hx_-70,hy+135),(hx_+70,hy+135)],7);[line(c,[(hx_-36+i*36,hy+102),(hx_-36+i*36,hy+168)],7) for i in range(3)]
        if u>2.4:
            for e in(-1,1):X=540+e*1.45*125;Y=1480-1.45*160;el(c,X,Y,62+4*sin(t*20),56,mixc(SK,HOT,.6),12);[line(c,[(X-26+i*26,Y-46),(X-26+i*26,Y-10)],8) for i in range(3)]
        k=pop(u,1.35)
        if k>0:line(c,[(760,870),(hx_+90,hy+130)],14);label(c,'DIENTES',865,830,k,74,YEL,INK,.04)
        k=pop(u,2.5)
        if k>0:label(c,'PUÑOS',165,1080,k,74,YEL,INK,-.05)
        label(c,'1. NOTA EL AVISO',540,265,pop(u,.1),104,GRN,WHITE,-.03)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('3DB8D9'),hx('CDF4FF'));rays(c,620,820,WHITE,t,al=.2);floor(c,hx('1D6E86'));p=8*(t>.7);el(c,680,850+22,300,None,hx('9E241F'),14);el(c,680,850+p,300,None,RED,14)
        for e in(-1,1):rr(c,680+e*80-42,730+p,84,240,16,WHITE,12)
        oct_(c,250,G,t,1.05,L=(-100,-40),R=(lerp(120,205,ease(t,.3,.4)),-300),bR=30,eyes='open',mouth='line',look=(.9,-.3));label(c,'2. HAZ UNA PAUSA',540,300,pop(t,.1),104,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('8DD4F5'),hx('EAFBFF'));cloud(c,900-u*30,560,.7,WHITE,8);floor(c,hx('6CC45C'),1240);rr(c,-20,1310,1120,110,0,hx('D9C49A'),10)
        for i in range(4):
            x=(i*420-u*330)%1680-300;q=[hx('FFB0A0'),hx('FFE08A'),hx('B8A8F0'),hx('9FE0C0')][i];rr(c,x,980,260,270,8,q);poly(c,[(x-30,985),(x+130,830),(x+290,985)],hx('B5503F'));rr(c,x+100,1110,70,140,8,hx('8A4B2A'),8);rr(c,x+30,1040,50,50,6,WHITE,8)
        oct_(c,500,1400,t,.95,legs='walk',spd=8,L=(-100-40*sin(t*8),-60),R=(100-40*sin(t*8),-60),eyes='closed' if (u%1.6)<.8 else 'open',mouth='whistle',look=(.6,0))
        n=min(10,1+int(u/.27));q=(u/.27)%1 if n<10 else 1;el(c,540,480,185,None,YEL,16);text(c,str(n),540,480,240*(1.25-.25*min(1,q*2)),INK)
        for i in range(3):p=(t*.9+i/3)%1;el(c,610+p*150,905-p*50,10+22*p,None,(1,1,1,1-p),6)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('FF8A4A'),hx('FFD9A0'));rays(c,540,900,YEL,t,16,.3,.3)
        for i in range(7):q=130+60*sin(t*13+i*2);x=230+i*105;poly(c,[(x-80,1330),(x-40,1160-q),(x,1230-q),(x+30,1080-q),(x+90,1330)],[ORG,RED][i%2],11)
        def scr():
            rr(c,-190,-280,340,110,30,hx('E4E8F0'),6);text(c,'¿Ya vienes?',-20,-225,50,INK);rr(c,-160,-130,360,200,30,hx('FFC2B5'),6);text(c,'¡¡Y ADEMÁS',20,-70,54,INK);text(c,'TÚ SIEMPRE...!!',20,10,48,INK);rr(c,-130,180,260,110,40,RED,9);text(c,'ENVIAR',0,235,62,WHITE)
        phone(c,540,880,500,840,1,.03*sin(t*30),CREAM,scr);y=1290-30*sin(t*8);limb(c,(900,1700),(690,y+30),30,80,SH);el(c,680,y+20,60,None,SK);limb(c,(670,y),(600,y-90),0,34,SK)
        X_(c,540,880,230,pop(t,1.55),84);label(c,'3. NADA EN CALIENTE',540,265,pop(t,.1),96,GRN,WHITE,-.03)
    else:
        u=t-s[1];d=u>1.65;bg(c,*((hx('FFE07A'),hx('FFF6D5')) if d else (hx('2B2F66'),hx('6468A8'))))
        if d:rays(c,840,540,WHITE,t,al=.5);el(c,840,540,105,None,ORG)
        else:el(c,840,540,85,None,hx('FFF1B8'));[spark(c,(i*271)%1000+40,(i*173)%700+420,10,WHITE,0) for i in range(9)]
        floor(c,hx('C98A3A') if d else hx('1C1F48'));rr(c,520,960,480,430,16,hx('8A4B2A'));o=0 if .95<u<1.65 else 90
        rr(c,560,1190,400,150,12,hx('B5713F'));el(c,760,1265,18,None,YEL)
        if o:rr(c,560,1020,400,60,8,hx('3A1F14'));
        q=cl((u-.45)/.4);PY=lerp(850,1080,q*q) if not d else lerp(1080,860,ease(u,1.65,.35))
        if o:
            c.save();c.new_path();c.rectangle(0,0,1080,1062);c.clip();rr(c,650,PY-120,220,270,8,WHITE,10);[line(c,[(680,PY-75+i*42),(840,PY-75+i*42)],8,RED if not d else GREY) for i in range(5)];c.restore()
        rr(c,545,1050 if o else 1010,430,120 if o else 150,12,hx('C9824A'));el(c,760,1110 if o else 1085,18,None,YEL)
        oct_(c,280,G,t,1.05,L=(-100,-40),R=(210,-250 if o else -180),bR=30,eyes='open' if d else 'angry',mouth='o' if d else 'line',look=(.9,.2),skin=SK if d else mixc(SK,HOT,.5));label(c,'LÉELO MAÑANA' if d else 'GUÁRDALO',540,290,pop(u,1.65 if d else .75),112,WHITE if d else YEL,INK,-.03)
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('B06BE0'),hx('EED2FF'));rays(c,540,900,WHITE,t,al=.15);floor(c,hx('5E2E8A'));x=520+20*sin(t*9)
        oct_(c,x,G-20,t,1.15,L=(-190,-210+40*sin(t*9)),R=(190,-210-40*sin(t*9)),lean=.08*sin(t*9),eyes='wide',mouth='wavy',look=(.3,.9),sweat=True)
        bx=x+55;poly(c,[(bx-95,1215),(bx+115,1215),(bx+90,1400),(bx-70,1400)],hx('4FC3E8'),13);el(c,bx+10,1215,105,26,hx('8FE0F5'),12);limb(c,(x+42,1190),(x+55,1214),0,40,hx('4A4038'))
        for i in range(4):q=(t*1.6+i/4)%1;el(c,bx+(i-1.5)*150*q,1200-150*sin(q*pi),13,17,hx('8FE0F5'),6)
        label(c,'4. PIDE PERDÓN',540,290,pop(t,.1),112,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FFB07A'),hx('FFEBD0'));floor(c,hx('B5683A'));oct_(c,250,G+20,t,1.0,legs='sit',L=(-90,-40),R=(150,-150),eyes='open',mouth='talk' if u<1 else 'line',look=(.8,.1),brow=-14);nico(c,570,G,t,.78,L=(-90,-50),R=(90,-50),eyes='open',mouth='line' if u<1 else 'smile',look=(-.8,-.2))
        bubble(c,400,590,620,200,(-130,175),'Perdón. Grité.',pop(u,.05),88)
        q=cl((u-1.9)/.55)
        if u>1.3 and q<1:label(c,'PERO...',lerp(860,865,q),lerp(860,1210,q*q),pop(u,1.35)*(1-.45*q),84,RED,WHITE,.1+q)
        poly(c,[(760,1130),(980,1130),(955,1400),(785,1400)],GREY,13);[line(c,[(815+i*55,1165),(822+i*48,1370)],9) for i in range(3)]
        with at(c,762,1125,1,-1.0*(1-ease(u,2.5,.25)) if u>.9 else 0):rr(c,-15,-30,250,40,14,hx('6E7788'))
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('5D6BE0'),hx('C9D0FF'));floor(c,hx('2F3A94'));f=t>1.35;q=cl((t-1.6)/1.3)
        oct_(c,215,G,t,.95,L=(-90,-50),R=(110,-140),eyes='wide' if f else 'open',mouth='o' if f else 'smile',look=(.9,.2 if q<.7 else .8));nico(c,900,G,t,.78,L=(-150,-190),R=(90,-60),eyes='wide' if f else 'open',mouth='o' if f else 'smile',look=(-.8,.2 if q<.7 else .8))
        a=-q*pi/2;x=745-60*q;y=1200+160*q*q;glass(c,x,y,1.0,a if f else 0,.8*(1-q))
        for i in range(7):
            p=cl(q*1.15-i*.07);el(c,x-60-(40+45*i)*p,lerp(1060,1370,p*p)-120*sin(pi*p),13+i%3*8,None,MILK,7) if p>0 and p<1 else None
        puddle(c,600,1395,1.1*ease(t,2.55,.5));label(c,'OTRA VEZ LA LECHE',540,290,pop(t,1.4),98,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('4CCFA8'),hx('DBFFF0'));rays(c,540,850,WHITE,t,al=.22);floor(c,hx('1F7F63'));puddle(c,540,1440,1.2);g=u>1.05;b=1+.07*sin(min(u/1.05,1)*pi)
        oct_(c,540,G,t,1.15*b,L=(-190,-300) if g else (-70,-110),R=(190,-300) if g else (70,-110),bL=30 if g else 60,bR=-30 if g else -60,eyes='happy' if g else 'closed',mouth='grin' if g else 'o')
        if g:[rag(c,540+e*1.15*190,G-1.15*475,[hx('FF8A9E'),hx('FFD24A')][e>0],1.15*pop(u,1.05),.15*sin(t*8+e)) for e in(-1,1)];label(c,'¡DOS TRAPOS!',540,290,pop(u,1.15),120,INK,WHITE,-.03)
        else:
            for i in range(5):q=(u*1.3+i/5)%1;a=i*1.26;r=330*(1-q)+60;line(c,[(540+r*cos(a),950+r*.7*sin(a)),(540+(r+80)*cos(a),950+(r+80)*.7*sin(a))],12,(1,1,1,.9))
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('FFCB6B'),hx('FFF2D0'));floor(c,hx('5AA9A0'),1080);puddle(c,540,1330,1.5*(1-.55*t/1.7));a=60*sin(t*9)
        oct_(c,230,1400,t,1.0,legs='sit',lean=.18,L=(60,40),R=(180+a,60),bL=30,bR=30,eyes='open',mouth='smile',look=(.7,.8));nico(c,860,1400,t,.85,legs='sit',flip=-1,lean=.18,L=(60,40),R=(170-a,60),eyes='open',mouth='smile',look=(.7,.8))
        rag(c,425+a,1340,hx('FF8A9E'),.9);rag(c,690+a*.85,1345,hx('FFD24A'),.8);label(c,'EN EQUIPO',540,330,pop(t,.15),140,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('FF9EB8'),hx('FFEAD6'));rays(c,540,950,WHITE,t,16,.2,.35);floor(c,hx('C2577A'));j=14*abs(sin(t*10))
        for x,y,k,kid in((350,G-j,1.15,0),(780,G-14+j,.92,1)):
            (nico if kid else oct_)(c,x,y,t,k,L=(-120,-60) if not kid else (-150,-120),R=(150,-120) if not kid else (120,-60),eyes='happy',mouth='grin',hr=.08*sin(t*10+kid));
            hy=y-k*468
            with at(c,x,hy,k,.08*sin(t*10+kid)):rr(c,-46,52,92,22,11,MILK,6)
        for i in range(5):q=(t*.9+i/5)%1;text(c,'JA',130+i*205,640-q*230,60+q*50,WHITE,9)
def s14(c,t,s):
    m=3.0
    if t<m:
        bg(c,hx('4FC8F0'),hx('FFF0C0'));el(c,820,520,120,None,YEL);rays(c,820,520,WHITE,t,16,.15,.25);floor(c,hx('F2D08F'),1180);poly(c,[(150,1210),(330,1330),(780,1330),(740,1390),(300,1390),(110,1240)],RED,13)
        with at(c,400,1330,1,-.42):oct_(c,0,60,t,.95,legs='none',L=(-120,-250),R=(150,-60),bL=-60,eyes='happy',mouth='grin')
        for e in(0,1):limb(c,(440,1290+e*20),(800,1300+e*24),-60,40,hx('4A4038'));rr(c,790,1245+e*24,50,90,20,hx('3A2A2A'),9)
        label(c,'TODO BIEN: FÁCIL',540,280,pop(t,.7),104,WHITE,INK,-.03)
    elif t<s[1]:
        u=t-m;bg(c,hx('3A4A9E'),hx('A5B4F0'));floor(c,hx('232D66'));puddle(c,540,1425,1.6)
        for i in range(7):
            q=(u*.75+i*.29)%1;x=[110,970,250,850,60,1010,180][i];glass(c,x,430+q*980,.75,t*3+i*1.7,.4);[el(c,x+30*sin(i+j*2),350+q*980-j*50,12,16,MILK,6) for j in range(3)]
        oct_(c,540,G,t,1.2,L=(-60,-120),R=(60,-120),bL=60,bR=-60,eyes='closed',mouth='smile');label(c,'AQUÍ SE VE',540,280,pop(u,.15),140,YEL,INK,.03)
    else:
        u=t-s[1];bg(c,hx('F2503B'),hx('FFC07A'));rays(c,540,950,WHITE,t,al=.15);r=.35*sin(t*3);glass(c,540-r*120,1120,2.3,r,.7);
        with at(c,540-r*120,1120,2.3,r):
            for e in(-1,1):el(c,e*22,-95,13,16,WHITE,4);el(c,e*22+r*14,-93,5,None,INK,0)
            c.new_path();c.arc(0,-55,9,0,2*pi);fs(c,hx('7A1F2B'),3)
        label(c,'¿Y TÚ?',540,300,pop(u,.05)*(1+.02*sin(t*6)),190,YEL,INK,-.04);label(c,'¿GRITAS?',290,1225,pop(u,.7),92,INK,WHITE,-.05);label(c,'¿RESPIRAS?',745,1420,pop(u,1.2),92,WHITE,INK,.04)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
