from kit import *
from esc import floor,G
KEY=set('palabra billete acepta lorenzo promete prometas diccionario cena quedar bien rota rotas torre cae todo papá ven propósito menos entera una día hora calendario escríbelo papel colador avisa tiempo tarde excusa jueves primera fila árbol vale cumples pendiente promesa minutos'.split())
HR=hx('D9A03F');SH=hx('A8324A');SK=hx('F2BE98')
LK=dict(skin=SK,hair=HR,style='melena',must=True)
MM=dict(skin=hx('D99A6C'),hair=hx('4A2A22'),style='melena',shirt=hx('2F9C95'),tie=False)
def lor(c,x,y,t,k=1,**h):guy(c,x,y,t,k,**{**dict(shirt=SH,pants=hx('39456B'),tie=False),**LK,**h})
def nina(c,x,y,t,k=.7,tree=False,**h):
    with at(c,x,y,k):
        if tree:
            for a,b,r in((-150,-470,95),(150,-470,95),(-110,-590,100),(110,-590,100),(0,-650,110)):el(c,a,b,r,None,INK,20)
            for a,b,r in((-150,-470,95),(150,-470,95),(-110,-590,100),(110,-590,100),(0,-650,110)):el(c,a,b,r,None,GRN,0)
            for a,b in((-160,-540),(165,-500),(-60,-690),(90,-660)):el(c,a,b,22,None,RED,7)
        guy(c,0,0,t,1,**{**dict(shirt=hx('8A5A33') if tree else hx('F28FB4'),pants=hx('8A5A33') if tree else hx('6B4FA0'),tie=False,skin=SK,hair=HR,style='melena',seed=2),**h})
        if tree:
            for i in(-1,1):line(c,[(i*30,-330),(i*22,-190)],7,hx('5E3A1E'))
        else:
            for e in(-1,1):poly(c,[(60,-625),(60+e*62,-662),(60+e*62,-590)],RED,8)
            el(c,60,-625,17,None,RED,8)
def billete(c,x,y,t,k=1,r=0,ok=True,sad=False):
    with at(c,x,y,k,r):
        rr(c,-420,-215,840,430,26,hx('8FD3A0') if ok else hx('B9BFB4'),14);rr(c,-385,-180,770,360,18,None,8,hx('3B7A50'))
        el(c,0,0,165,165,hx('D6F2D5'),10);c.save();c.new_path();c.arc(0,0,158,0,2*pi);c.clip();rr(c,-110,115,220,160,50,SH);head(c,0,5,t,'half' if sad else 'open','frown' if sad else 'smile',k=.88,**LK);c.restore()
        for e in(-1,1):
            text(c,'1',e*285,-90,110,hx('2C6640'));text(c,'PROMESA',e*275,40,42,hx('2C6640'));[line(c,[(e*283-75,100+i*24),(e*283+75,100+i*24)],6,hx('3B7A50')) for i in(0,1)]
def web(c,x,y,k,a=0):
    with at(c,x,y,k,a):
        for i in range(4):q=i*pi/6;line(c,[(0,0),(150*cos(q),150*sin(q))],5,WHITE)
        for r in(50,95,135):poly(c,[(r*cos(i*pi/6),r*sin(i*pi/6)) for i in range(4)],None,5,WHITE,False)
def heart(c,x,y,k,col=RED):
    if k<=0:return
    with at(c,x,y,k):c.new_path();c.move_to(0,50);c.curve_to(-95,-15,-50,-75,0,-28);c.curve_to(50,-75,95,-15,0,50);c.close_path();fs(c,col,9)
def paper(c,x,y,s,k=1,r=0,col=YEL,w=210,h=130,sz=48):
    if k<=0:return
    with at(c,x,y,k,r):rr(c,-w/2,-h/2,w,h,8,col,9);text(c,s,0,0,sz,INK,maxw=w-30)
def s1(c,t,s):
    if t<s[1]:
        bg(c,hx('2AA58B'),hx('B8F0D0'));rays(c,540,930,WHITE,t,al=.2);k=pop(t,-.25,.4);billete(c,540,960+12*sin(t*3),t,1.1*k,-.06+.03*sin(t*2.5))
        for i in range(6):spark(c,(120,960,190,930,540,300)[i],(620,640,1330,1290,1380,1300)[i],44*abs(sin(t*5+i)))
        label(c,'TU PALABRA',540,250,1,130,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('F2894B'),hx('FFD9A0'))
        for i in range(6):poly(c,[(i*180,430),(i*180+180,430),(i*180+180,560),(i*180+90,610),(i*180,560)],[RED,WHITE][i%2],10)
        guy(c,790,1330,t,1.0,shirt=WHITE,pants=NAVY,tie=False,L=(-190,-250),R=(120,-60),bL=-20,skin=hx('9A6240'),hair=INK,style='flat',beard=True,eyes='half',mouth='frown',look=(-.8,.2),hr=.09*sin(t*11))
        lor(c,270,1330,t,1.0,R=(130,-215),bR=40,eyes='wide',mouth='wavy',look=(.8,0),sweat=True)
        rr(c,-30,1180,1140,420,10,hx('B5713F'),14);[line(c,[(i*180,1200),(i*180,1600)],7,hx('7E4A25')) for i in range(1,6)]
        for i in range(7):el(c,640+i*62,1160,38,None,[RED,ORG,GRN][i%3],8)
        billete(c,430,985,t,.36,.12*sin(t*3),ok=False,sad=True)
        X_(c,430,985,95,pop(u,.9),50);label(c,'¡NO ACEPTADO!',540,270,pop(u,.95),112,RED,WHITE,-.04)
def s2(c,t,s):
    if t<s[1]:
        bg(c,hx('F2B632'),hx('FFEFB0'));rays(c,540,850,WHITE,t,al=.25);floor(c,hx('B97A1C'));shadow(c,540,G,220);lor(c,540,G,t,1.25,L=(60,-150),R=(165,-300+20*sin(t*13)),bL=60,bR=50,eyes='open',mouth='grin');label(c,'LORENZO',540,330,pop(t,.12),150,SH,WHITE,-.04)
    else:
        u=t-s[1];bg(c,hx('5B7BE8'),hx('C6D4FF'));dots(c,hx('6E8BEE'));floor(c,hx('33479C'))
        q=cl(u/2.2);sk=tuple(lerp(a,b,q) for a,b in zip(SK,hx('9A7BE0')));lor(c,540+7*sin(t*45)*q,G,t,1.0,skin=sk,L=(-165,-190),R=(165,-190),eyes='wide',mouth='talk',look=(0,-.3),sweat=q>.4)
        B=(('¡Prometido!',255,860,WHITE,(110,90)),('¡Seguro!',830,820,YEL,(-110,100)),('¡Mi palabra!',270,650,hx('9AF0C0'),(130,130)),('¡Eso está hecho!',760,590,WHITE,(-90,140)),('¡Sin falta!',310,450,YEL,(130,120)),('¡Confía en mí!',750,390,hx('FFB5C8'),(-120,130)))
        for i,(q_,x,y,f,tl) in enumerate(B):bubble(c,x,y,400,125,tl,q_,pop(u,.05+i*.3,.25),60,f,r=.03*sin(t*6+i))
        label(c,'RESPIRA, HOMBRE',540,215,pop(u,1.75),96,RED,WHITE,-.02)
def s3(c,t,s):
    if t<s[1]:
        bg(c,hx('F3E2BF'));c.new_path();c.rectangle(100,560,360,300);fs(c,hx('5CC3B0'),0);[rr(c,100+i*62,820,58,110+(i*47)%90,26,hx('5CC3B0'),0) for i in range(6)]
        floor(c,hx('A9714A'));rr(c,640,480,400,300,14,hx('C9935A'));line(c,[(840,480),(840,780)],9);[el(c,840+e*35,640,13,None,YEL,6) for e in(-1,1)]
        rr(c,620,1000,500,400,10,hx('C9935A'));rr(c,600,960,540,56,10,WHITE);rr(c,690,1080,240,240,14,GREY);el(c,810,1200,70,None,INK,6)
        line(c,[(440,G),(560,650)],22,hx('8A4B2A'));rr(c,470,560,190,80,34,hx('5CC3B0'));web(c,470,640,1.2,.5);web(c,650,1010,1.0,.2)
        lor(c,250,G+20,t,.95,L=(-120,-60),R=(110,-240),bR=40,eyes='happy',mouth='talk')
        label(c,'SÁBADO Nº 84',540,290,pop(t,.35),112,YEL,INK,-.03)
    elif t<s[2]:
        bg(c,hx('6A8FB5'),hx('CFE2EE'));floor(c,hx('3F5C7A'));u=t-s[1]
        guy(c,520,G+20,t,1.15,legs='sit',shirt=hx('8C6BC8'),tie=False,L=(-70,-110),R=(70,-110),bL=50,bR=-50,skin=SK,hair=WHITE,style='none',eyes='half',mouth='line',look=(.7,.4))
        c.new_path();c.move_to(405,870);c.curve_to(400,1200,470,1390,520,1440);c.curve_to(580,1390,640,1200,637,870);c.curve_to(600,960,440,960,405,870);c.close_path();fs(c,WHITE)
        rr(c,760,1130,60,260,10,hx('8A4B2A'));rr(c,680,1090,300,50,14,hx('8A4B2A'));phone(c,830,960,150,250,1,0,hx('BDF4FF'));web(c,680,1095,.9,-.1);web(c,905,1000,-.6)
        label(c,'"MAÑANA"',540,290,pop(u,.05,.25),130,RED,WHITE,-.04)
    else:
        u=t-s[2];bg(c,hx('F27C8F'),hx('FFD3C8'));floor(c,hx('A83C58'))
        rr(c,130,820,820,420,90,hx('4A64B8'),14);lor(c,520,1310,t,1.05,legs='none',shirt=hx('BFE3FF'),L=(-160,-60),R=(125,-300),bR=70,eyes='happy',mouth='talk')
        rr(c,90,1080,900,300,70,hx('5F7BD0'),14);line(c,[(540,1100),(540,1360)],9);limb(c,(560,1100),(800,1080),-20,70,hx('BFE3FF'));el(c,850,1075,60,40,WHITE);
        x,y=520+1.05*125,1310-1.05*450;phone(c,x+4,y-18,60,110)
        label(c,'EN PIJAMA',540,1290,pop(u,.75),84,INK,YEL,-.03);bubble(c,540,360,820,180,(80,230),'¡Llego en 5 minutos!',pop(u,.05,.25),84)
def s4(c,t,s):
    if t<s[1]:
        bg(c,hx('7A4FC0'),hx('D9BFF5'));rays(c,540,900,WHITE,t,al=.13);k=pop(t,-.1)
        with at(c,540,890,k,.015*sin(t*3)):
            rr(c,-480,-420,960,860,26,hx('5A2A3C'),14);rr(c,-450,-395,445,810,16,CREAM);rr(c,5,-395,445,810,16,CREAM);line(c,[(0,-395),(0,415)],9)
            text(c,'LORENZO',-228,-310,78,SH);text(c,'ESPAÑOL',228,-310,78,hx('2F9C95'))
            for i,(a,b) in enumerate((('Ahora voy','Nunca'),('Mañana','Quién sabe'),('5 minutos','2 horas'),('Casi estoy','Ni ha salido'))):
                y=-170+i*150;line(c,[(-420,y+70),(-35,y+70)],5,GREY);line(c,[(35,y+70),(420,y+70)],5,GREY);text(c,a,-228,y,68,INK,maxw=390)
                q=pop(t,.45+i*.38,.25)
                if q>0:
                    with at(c,228,y,q):text(c,b,0,0,68,RED,maxw=390)
        label(c,'DICCIONARIO',540,280,pop(t,.1),118,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('F6B35C'),hx('FFE9BE'));floor(c,hx('A8622B'),1300);line(c,[(540,0),(540,470)],12);poly(c,[(400,560),(680,560),(620,460),(460,460)],RED)
        guy(c,850,1340,t,.95,**MM,L=(-90,-170),R=(60,-160),bL=40,bR=-60,eyes='half',mouth='smile',look=(-.6,.3))
        nina(c,540,1330,t,.78,L=(-90,-190),R=(90,-190),eyes='half',mouth='line',look=(-.9,-.2))
        rr(c,140,900,230,420,30,hx('8A4B2A'));rr(c,175,940,160,200,20,hx('B5713F'));web(c,150,910,1.1,.1)
        rr(c,40,1180,1000,70,20,WHITE,13);poly(c,[(60,1250),(1020,1250),(990,1400),(90,1400)],hx('E8593C'),12)
        for i,x in enumerate((250,560,850)):
            el(c,x,1180,115,30,WHITE,9)
            if i:el(c,x,1160,66,30,hx('E8A33C'),8);[curve(c,(x-20+j*30,1110-20*abs(sin(t*2))),(x+j*30,1080),(x-20+j*30,1040),8,(1,1,1,.8)) for j in(0,1)]
            else:text(c,'?',x,1150,70,WHITE,8)
        bubble(c,270,640,440,150,(-190,135),'¡Ahora voooy!',pop(u,.25),66,r=.02*sin(t*14));label(c,'DÍA 1.204',540,250,pop(u,1.5),110,INK,YEL,-.03)
def s5(c,t,s):
    if t<s[1]:
        bg(c,hx('8FD0F0'),hx('EAF9FF'));[cloud(c,x,y,.9,WHITE,8) for x,y in((180,520),(900,620),(220,1250),(880,1300))];floor(c,WHITE,1370)
        for e in(-1,1):
            c.new_path();c.move_to(540+e*70,960);c.curve_to(540+e*250,640+20*sin(t*9),540+e*400,800,540+e*330,930);c.curve_to(540+e*340,1030,540+e*200,1090,540+e*70,1080);c.close_path();fs(c,WHITE,12)
        lor(c,540,G,t,1.1,L=(20,-140),R=(-20,-130),bL=60,bR=-60,eyes='happy',mouth='smile');el(c,540,640+8*sin(t*4),120,30,None,34);el(c,540,640+8*sin(t*4),120,30,None,16,YEL)
        label(c,'BUENA GENTE',540,300,pop(t,.1),112,WHITE,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('3FB07A'),hx('C8F5CF'));floor(c,hx('1F6B47'));dr=u>2.55
        c.new_path();c.arc(540,790,330,pi,2*pi);c.close_path();fs(c,CREAM,14)
        for i,cc in enumerate((RED,ORG,YEL,GRN)):c.new_path();c.arc(540,790,270,pi+i*pi/4,pi+(i+1)*pi/4);c.arc_negative(540,790,185,pi+(i+1)*pi/4,pi+i*pi/4);c.close_path();fs(c,cc,8)
        v=ease(u,.2,1.0)*.93-(.88*ease(u,2.55,.4) if dr else 0);a=pi+pi*v+.03*sin(t*30);line(c,[(540,790),(540+235*cos(a),790+235*sin(a))],24);el(c,540,790,36,None,INK)
        lor(c,540,G+20,t,.8,L=(-150,-280) if not dr else(-120,-40),R=(150,-280) if not dr else(120,-40),eyes='happy' if not dr else 'wide',mouth='grin' if not dr else 'wavy',look=(0,-.6),sweat=dr)
        for i in range(6):
            q=(u*.7+i/6)%1
            if not dr:heart(c,130+(i%2)*780+30*sin(q*8),1300-q*420,.9*min(1,(1-q)*4,q*6))
        label(c,'QUEDAR BIEN',540,300,pop(u,.05),116,YEL,INK,-.03)
def s6(c,t,s):
    BL=[(0,0,300),(0,1,300),(0,2,300),(0,3,300),(0,4,300),(0,5,300),(0,6,300)];cols=[hx('E8A33C'),hx('5CC3B0'),hx('F27C8F'),hx('8C9BF0'),hx('E8A33C'),hx('5CC3B0'),hx('F27C8F')]
    m=t>=s[1];u=t-s[1];bg(c,hx('4E6E9E') if m else hx('F7C95A'),hx('B9CDE6') if m else hx('FFF0C0'));floor(c,hx('2C4468') if m else hx('B8842A'))
    f=max(0,u-1.45) if m else 0;w=.02*sin(t*(3 if not m else 9))*(1 if not m else 1.8);X=660
    n=0 if m else sum(t>s[0]+a for a in(1.1,2.2))
    for i in range(7):
        for j in(-1,0,1):
            gone=(i,j) in ((2,-1),(4,-1),(3,1),(1,-1))[:n if not m else 3]
            if (i,j)==(1,-1) and m and u>.75:gone=True
            if gone:continue
            y=G-85-i*95;x=X+j*118+(G-y)*w
            sp=((i*7+j*13)%9-4)*90;xx=x+sp*f;yy=min(1370-(i*5+j*3)%4*22,y-((i*3+j)%4)*120*f+1500*f*f);r=((i+j*2)%5-2)*2.2*min(f,.55)
            with at(c,xx,yy,1,r):rr(c,-57,-45,114,90,12,cols[(i+j)%7],9)
    if f<=0:text(c,'CONFIANZA',X+w*700,630,84,WHITE,9)
    if not m:
        pull=(t*.9)%1;lor(c,260,G,t,.95,L=(-110,-60),R=(190-60*pull,-230),bR=30,eyes='closed' if n else 'open',mouth='whistle' if n else 'smile',look=(.8,0))
        bx,by=260+.95*(190-60*pull)+30,G-.95*380;rr(c,bx-30,by-40,100,80,12,cols[1],9)
        for i in range(n):paper(c,130+i*210,1440,'',.6,.1,cols[i+2],114,90)
        label(c,f'PROMESAS ROTAS: {n+1}',540,270,pop(t,.1),96,RED,WHITE,-.03)
    else:
        lor(c,230,G,t,.95,L=(-110,-60) if f<=0 else(-150,-330),R=(170-90*cl(u-.4),-160) if f<=0 else(150,-330),bR=30,eyes='wide' if u>1.2 else 'open',mouth='o' if u>1.2 else 'line',look=(.8,0),sweat=u>1)
        if f<=0:rr(c,230+.95*(170-90*cl(u-.4))+18,G-.95*310-20,44,38,8,cols[0],8)
        if f>.1:
            for i in range(5):cloud(c,400+i*130,1370-(i%2)*30,.5*min(1,f*3),hx('D9D2C4'),8)
        label(c,'¡CATAPLÁN!',540,290,pop(f,.12,.25),150,YEL,INK,-.05)
def s7(c,t,s):
    if t<s[1]:
        bg(c,hx('7C6BB8'),hx('E0C8E8'));rr(c,640,460,320,380,20,hx('2E3A78'),14);el(c,860,570,45,None,hx('FFF1B8'),0);line(c,[(800,460),(800,840)],10);floor(c,hx('4B3E7C'))
        lor(c,310,G,t,1.1,eyes='open',mouth='line',look=(.7,.8),hr=.1);nina(c,790,G,t,.72,L=(-30,-60),R=(30,-60),bL=-30,bR=30,eyes='half',mouth='line',look=(-.7,-.7))
    elif t<s[2]:
        u=t-s[1];bg(c,hx('F5A96B'),hx('FFE3C4'));el(c,540,900,430,None,(1,1,1,.35),0)
        nina(c,540,1700,t,1.55,L=(-110,-60),R=(125,-270),bR=40,eyes='half',mouth='talk',look=(0,-.3),hr=.07*sin(t*7));floor(c,hx('B5713F'),1440)
        label(c,'NO ME LO PROMETAS',540,300,pop(u,.05),92,INK,WHITE,-.02)
    else:
        u=t-s[2];bg(c,hx('E8687F'),hx('FFC9C0'));el(c,540,900,430,None,(1,1,1,.3),0)
        nina(c,540,1700,t,1.55,L=(-110,-60),R=(110,-60),eyes='open',mouth='smile',look=(0,-.2));floor(c,hx('8E2C46'),1440)
        with at(c,540,1320,pop(u,-.1,.3),-.05):rr(c,-270,-120,540,230,16,YEL,12);text(c,'TEATRO DEL COLE',0,-50,58,INK);text(c,'JUEVES 6:00',0,40,84,RED)
        label(c,'SOLO VEN',540,300,pop(u,.02,.25),150,YEL,INK,-.04)
def s8(c,t,s):
    if t<s[1]:
        bg(c,hx('3D7CA8'),hx('BFE3F2'));floor(c,hx('23506E'));rr(c,470,480,500,860,60,hx('C9935A'),14);rr(c,510,520,420,780,40,hx('DDF6FF'),9)
        c.save();c.new_path();c.rectangle(512,522,416,776);c.clip();rays(c,720,850,YEL,t,14,.3,.45);lor(c,720,1370,t,1.0,L=(-88,-20),R=(88,-20),bL=70,bR=-70,eyes='open',mouth='smile',brow=6);c.restore()
        line(c,[(560,600),(640,540)],12,WHITE)
        lor(c,230,G+30,t,1.0,L=(-60,-60),R=(60,-260),bR=60,eyes='open',mouth='line',look=(.9,0));label(c,'CON PROPÓSITO',540,300,pop(t,.7),110,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('F58E5A'),hx('FFE0B8'));floor(c,hx('A84E2A'));poly(c,[(540,480),(1100,480),(1100,1350),(540,1350)],hx('8ED9A8'),0);line(c,[(540,430),(540,1350)],14)
        for i in range(10):
            q=max(0,u-.5-i*.1);y=min(1330-(i%3)*26,560+(i*53)%160+1500*q*q);x=80+(i*97)%380
            if y<1270:el(c,x,y,42,54,CREAM,9)
            else:
                el(c,x,y+10,58,18,WHITE,6);el(c,x,y,24,16,YEL,6)
                for e in(-1,1):poly(c,[(x+e*20,y+12),(x+e*62,y+4),(x+e*54,y-34),(x+e*40,y-16),(x+e*28,y-36)],CREAM,7)
        k=pop(u,1.6)
        if k>0:
            el(c,810,960,190,None,(1,1,.8,.5),0)
            with at(c,810,980,k*1.0,.05*sin(t*4)):el(c,0,0,120,155,YEL,14);el(c,-40,-55,24,40,WHITE,0);[el(c,e*35,-5,10,None,INK,0) for e in(-1,1)];c.new_path();c.arc(0,20,30,.15*pi,.85*pi);fs(c,None,9)
            poly(c,[(620,1090),(1000,1090),(930,1220),(690,1220)],hx('B5713F'),12);[line(c,[(640+i*60,1100),(690+i*50,1210)],7,hx('7E4A25')) for i in range(6)]
            for i in range(4):spark(c,(610,1010,640,990)[i],(800,780,1010,1040)[i],36*abs(sin(t*6+i)),WHITE)
        text(c,'10 ROTAS',275,1430,84,WHITE,9);text(c,'1 ENTERA',805,1430,84,WHITE,9) if k>0 else None
        label(c,'1. PROMETE MENOS',540,280,pop(u,.05),100,GRN,WHITE,-.03)
def cal(c,x,y,w,h,ttl,k=1,r=0):
    with at(c,x,y,k,r):
        rr(c,-w/2,-h/2,w,h,20,WHITE,13);rr(c,-w/2,-h/2,w,130,20,RED,13);text(c,ttl,0,-h/2+66,80,WHITE)
        for i in range(5):line(c,[(-w*.38+i*w*.19,-h/2-34),(-w*.38+i*w*.19,-h/2+22)],18,GREY)
def s9(c,t,s):
    if t<s[1]:
        bg(c,hx('4FA3D9'),hx('D5EFFF'));dots(c,hx('60AFE0'));cal(c,540,830,780,720,'JUEVES',pop(t,-.1),-.02)
        clock(c,540,855,195,pi*1.0,2*pi*ease(t,.6,.8),CREAM,YEL)
        if t>.95:text(c,'6:00',540,1115,100,RED)
        label(c,'2. DÍA Y HORA',540,275,pop(t,.05),116,GRN,WHITE,-.03);lor(c,170,G+75,t,.6,R=(130,-260),bR=30,eyes='open',mouth='smile',look=(.6,-.7))
    else:
        u=t-s[1];bg(c,hx('F0C24A'),hx('FFF0BE'));cal(c,540,760,860,640,'LA SEMANA',1,0)
        for i,d in enumerate(('LUN','MAR','MIÉ','JUE','VIE','SÁB','DOM')):
            x,y=250+(i%4)*195,680+(i//4)*200;rr(c,x-85,y-80,170,160,14,hx('EAF3FF'),8);text(c,d,x,y,66,INK)
        rr(c,835-85,880-80,170,160,14,WHITE,8);text(c,'?',835,880,120,RED)
        floor(c,hx('B98A22'));mx=300+240*(1+sin(u*3.2))*.9;my=760+110*sin(u*4.5)
        lor(c,540,G+60,t,.62,L=(-110,-50),R=(120,-200),eyes='wide',mouth='o',look=((mx-540)/300,-.9))
        line(c,[(mx+60,my+70),(mx+130,my+180)],44);line(c,[(mx+60,my+70),(mx+130,my+180)],24,hx('8A4B2A'));el(c,mx,my,100,None,(.8,.95,1,.35),20)
        label(c,'"ALGÚN DÍA": NO EXISTE',540,275,pop(u,.75),78,RED,WHITE,-.02)
def s10(c,t,s):
    if t<s[1]:
        bg(c,hx('B5713F'),hx('D9A066'));[line(c,[(0,500+i*230),(1080,480+i*230)],8,hx('8F552B')) for i in range(6)]
        with at(c,520,900,1,-.06):
            rr(c,-330,-400,660,860,18,CREAM,13);[line(c,[(-290,-230+i*110),(290,-230+i*110)],5,hx('9CC3E8')) for i in range(6)]
            c.save();c.new_path();c.rectangle(-300,-400,600*cl((t-.2)/.7),420);c.clip();text(c,'Jueves, 6:00',0,-270,92,NAVY);c.restore()
            c.save();c.new_path();c.rectangle(-300,-200,600*cl((t-.95)/.6),300);c.clip();text(c,'¡Teatro!',0,-110,110,RED);c.restore()
        a=cl((t-.2)/.7);b=cl((t-.95)/.6);x=(230+570*a) if t<.93 else(260+470*b);y=(655 if t<.93 else 800)+12*sin(t*40)
        limb(c,(1150,1400),(x+110,y+150),-60,90,SH);line(c,[(x,y),(x+170,y+150)],52);line(c,[(x+18,y+16),(x+170,y+150)],32,YEL);el(c,x+110,y+130,70,58,SK,11)
        label(c,'3. ESCRÍBELO',540,275,pop(t,.05),116,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('E86A9A'),hx('FFD0DF'));floor(c,hx('9C2E5C'));lor(c,540,G,t,1.15,L=(-160,-110),R=(160,-110),eyes='open',mouth='wavy',look=(sin(t*4),-.8))
        for i,q in enumerate(('LLAMAR','JUEVES','PINTAR','PAN')):
            v=(u*.75+i*.25)%1;x=540+(-1)**i*(60+v*330);y=520+v*v*820
            paper(c,x,y,q,.95,(-1)**i*v*1.2,[YEL,WHITE,hx('9AF0C0'),hx('BDE4FF')][i])
        c.new_path();c.move_to(340,790);c.curve_to(350,520,730,520,740,790);c.close_path();fs(c,GREY,13);rr(c,310,765,460,46,20,hx('C3CAD6'),11)
        for i in range(12):el(c,420+(i%4)*80+(i//4%2)*0,640+(i//4)*42,11,None,INK,0)
        label(c,'TU MEMORIA',540,290,pop(u,.05,.25),124,INK,YEL,-.03)
def sheep(c,x,y,k,t,i):
    with at(c,x,y-abs(sin(t*5+i))*10,k):
        for a in(-50,-15,25,55):line(c,[(a,30),(a+6*sin(t*10+a),90)],16)
        cloud(c,0,0,.75,WHITE,10);el(c,-105,-25,36,46,INK,0);[el(c,-118+e*24,-38,10,None,WHITE,0) for e in(0,1)];[el(c,-118+e*24,-38,4,None,INK,0) for e in(0,1)]
def s11(c,t,s):
    if t<s[1]:
        bg(c,hx('7FCBEF'),hx('DFF6E0'));c.new_path();c.arc(200,1500,560,pi,2*pi);fs(c,hx('6CC45C'));c.new_path();c.arc(900,1540,520,pi,2*pi);fs(c,hx('55B04C'));rr(c,-30,1230,1140,900,0,hx('5B606E'))
        def drv():head(c,-55,-205,t,'open','talk',k=.55,look=(.8,0),**LK)
        car(c,300,1340,hx('E8A33C'),t,.95,drv)
        for i in range(5):sheep(c,700+(i%3)*150,1160+(i%2)*120+(i//3)*60,.95,t,i)
        bubble(c,430,680,740,240,(-130,280),'Voy tarde: llego\na las 6 y media',pop(t,1.5),82)
        label(c,'4. AVISA',540,275,pop(t,.05),130,GRN,WHITE,-.03)
    else:
        u=t-s[1];bg(c,hx('1F2550'),hx('55609C'));el(c,170,470,75,None,hx('FFF1B8'));[spark(c,(i*271)%1080,(i*97)%600+350,8,WHITE,0) for i in range(12)];floor(c,hx('141838'))
        rr(c,560,560,460,800,16,hx('8A4B2A'),14);rr(c,600,600,380,760,8,hx('FFDf9A'),9);guy(c,790,1360,t,1.0,**MM,L=(30,-120),R=(-30,-110),bL=60,bR=-60,eyes='half',mouth='frown',look=(-.8,0))
        lor(c,270,G,t,1.05,R=(130,-150),L=(-150,-230),bL=-30,eyes='wide',mouth='talk' if u<1.9 else 'wavy',look=(.8,0),sweat=True)
        x,y=270+1.05*130,G-1.05*300
        for i in(-1,0,1):curve(c,(x,y+30),(x+i*20,y-70),(x+i*60+30,y-20+8*sin(t*3)),12,GRN,5);el(c,x+i*60+34,y-8,20,26,hx('B07A8A'),7)
        if u<1.9:bubble(c,380,600,560,150,(-60,140),'Es que... unas ovejas',pop(u,.1),60)
        label(c,'EXCUSA Nº 312',540,290,pop(u,1.85),116,RED,WHITE,-.04)
def s12(c,t,s):
    if t<s[1]:
        bg(c,hx('2F9C95'),hx('BFF0E2'));floor(c,hx('1B645F'));lor(c,300,G,t,1.05,L=(-110,-50),R=(170,-270+10*sin(t*6)),bR=30,eyes='open',mouth='smile',look=(.7,-.4))
        k=pop(t,.5)
        if k>0:
            with at(c,720,860,k,.04):rr(c,-270,-300,540,600,16,CREAM,13);text(c,'PROMESAS',0,-215,82,INK);line(c,[(-200,-160),(200,-160)],8);text(c,'1. Jueves',0,-70,84,RED);text(c,'a las 6',0,20,84,RED);text(c,'(y ya está)',0,150,56,GREY)
        rr(c,680,1200,240,200,20,GREY,12)
        for i in range(5):el(c,710+i*45,1195-(i%2)*24,38,30,WHITE,8)
        label(c,'UNA SOLA',540,290,pop(t,.75),130,YEL,INK,-.03)
    else:
        u=t-s[1];bg(c,hx('4A1F3A'),hx('8E3A55'))
        for r in(0,1,2):
            y=1000+r*190;[rr(c,i*215-90+(r%2)*0,y-(0 if r<2 else 0),195,230,50,[hx('8E2436'),hx('B02C40'),hx('D13A4C')][r],11) for i in range(6)]
        lor(c,540,1560,t,1.1,legs='none',L=(-60,-120),R=(75,-150),bL=50,bR=-60,eyes='open',mouth='grin',look=(sin(t*2.5)*.7,-.5))
        poly(c,[(480,1270),(610,1270),(590,1430),(500,1430)],WHITE,11);[line(c,[(515+i*28,1280),(518+i*22,1425)],12,RED) for i in range(3)];[el(c,490+i*28,1258-(i%2)*18,24,None,CREAM,7) for i in range(5)]
        clock(c,850,640,150,pi*2*(5+50/60)/12,pi*2*50/60,WHITE,YEL);label(c,'5:50',850,850,pop(u,.3),96,INK,YEL,0)
        guy(c,190,960,t,.55,shirt=hx('5F7BD0'),tie=False,skin=hx('9A6240'),hair=GREY,style='cap',must=True,L=(40,-150),R=(130+30*sin(t*7),-110),eyes='wide',mouth='line',look=(.8,.3));x=190+.55*(130+30*sin(t*7));line(c,[(x-20,770),(x+40,950)],14,hx('C9935A'));poly(c,[(x+20,940),(x+70,930),(x+95,990),(x+15,1000)],YEL,8)
        rr(c,-20,1000,430,40,0,hx('8E2436'),0) if 0 else None
        label(c,'¡PRIMERA FILA!',540,300,pop(u,1.9),116,GRN,WHITE,-.03)
def curtain(c,o,col=hx('C4283A')):
    for e in(-1,1):
        for i in range(5):
            w=108*(1-o*.72);x=(i*w if e<0 else 1080-(i+1)*w);rr(c,x-6,300,w+12,1130,30,col if i%2 else hx('DB3A4B'),9)
    rr(c,-20,250,1120,110,20,hx('8E1A2B'),12);[el(c,60+i*120,362,60,44,YEL,9) for i in range(9)]
def s13(c,t,s):
    if t<s[1]:
        bg(c,hx('8E1A2B'),hx('5A1020'));curtain(c,0)
        k=ease(t,.05,.35);el(c,540,1010,250*k,300*k,INK,0)
        if k>.3:head(c,540,1010,t,'wide' if t<.75 else 'happy','o' if t<.75 else 'grin',look=(-.6,.5),k=1.35*k,skin=SK,hair=HR,style='melena',seed=2)
        for e in(-1,1):el(c,540+e*215*k,1210,40,None,SK,10)
    else:
        u=t-s[1];bg(c,hx('5CB8E8'),hx('D3F1FF'));el(c,800,560,85,None,YEL);cloud(c,330,600,.7,WHITE,8);line(c,[(800,360),(800,475)],7)
        rr(c,-30,1230,1140,900,0,hx('C98B4E'),12);c.new_path();c.move_to(480,300);c.line_to(200,1330);c.line_to(880,1330);c.line_to(600,300);c.close_path();c.set_source_rgba(1,1,.8,.35);c.fill()
        el(c,540,1330,330,60,(1,1,.7,.6),0);nina(c,540,1330,t,1.0,tree=True,L=(-150,-90),R=(170+30*sin(t*12),-300),bR=40,eyes='happy',mouth='grin')
        curtain(c,ease(u,-.1,.6))
        rr(c,110,1370,240,300,90,SH,12);el(c,230,1310,125,130,HR,12);limb(c,(330,1450),(400+25*sin(t*12),1200),30,44,SH);el(c,402+25*sin(t*12),1190,34,None,SK,9)
        for i in range(3):heart(c,(215,865,240)[i],(1050-(u*160+i*140)%420),.0 if u<1.2 else .8)
        label(c,'ÁRBOL Nº 1',540,215,pop(u,2.2),110,GRN,WHITE,-.03)
def s14(c,t,s):
    if t<s[1]:
        bg(c,hx('F2B632'),hx('FFF2BC'));rays(c,540,930,WHITE,t,18,.4,.45);billete(c,540,920,t,1.12,-.05+.02*sin(t*3))
        for i in range(6):spark(c,(110,970,180,930,540,330)[i],(600,620,1290,1260,1350,1310)[i],50*abs(sin(t*5+i)),WHITE)
        stamp(c,'CUMPLIDA',560,1150,pop(t,.95,.25),120,-.14,hx('1F8A4A'));label(c,'AHORA SÍ VALE',540,290,pop(t,.2),118,INK,YEL,-.03)
    else:
        u=t-s[1];bg(c,hx('3A4FB8'),hx('A9B8FF'));rays(c,540,900,WHITE,t,al=.12);k=pop(u,.05)
        with at(c,540,930,k,-.03+.015*sin(t*3)):
            poly(c,[(-330,-330),(330,-330),(330,230),(240,330),(-330,330)],YEL,14);poly(c,[(330,230),(240,230),(240,330)],hx('D99E12'),10);el(c,0,-325,34,None,RED,10)
            text(c,'PROMETÍ...',0,-200,100,INK);[line(c,[(-260,-60+i*110),(260 if i<2 else 150,-60+i*110)],9,hx('B8860B')) for i in range(3)]
            if (t*2)%1<.55:line(c,[(-250,-150),(-250,-75)],12,RED)
        label(c,'¿Y TÚ?',540,300,pop(u,.05)*(1+.02*sin(t*6)),190,RED,WHITE,-.04);label(c,'¿QUÉ TIENES PENDIENTE?',540,1380,pop(u,.9),80,WHITE,INK,.02)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
