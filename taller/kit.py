import cairocffi as C, math, random
from math import sin,cos,pi
W,H=1080,1920; INK=(.09,.07,.13); FONT='Lilita One'
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
WHITE=(1,1,1);RED=hx('E8413C');YEL=hx('FFC928');GRN=hx('3DB865');SKIN=hx('F6B98A');TEAL=hx('1FA8A0');NAVY=hx('2B3A67');ORG=hx('F58A2B');CREAM=hx('FFF5DC');GREY=hx('9AA3B2')
cl=lambda x,a=0,b=1:max(a,min(b,x))
def ease(t,a,d=.4): x=cl((t-a)/d); return 1-(1-x)**3
def pop(t,a,d=.38):
    x=cl((t-a)/d)
    return 0 if x<=0 else (1 if x>=1 else 1+2.4*(x-1)**3+1.4*(x-1)**2)
def lerp(a,b,k): return a+(b-a)*k
def fs(c,f,lw=10,st=INK):
    if f is not None: c.set_source_rgba(*f); c.fill_preserve() if lw else c.fill()
    if lw: c.set_source_rgba(*st); c.set_line_width(lw); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def rr(c,x,y,w,h,r,f=None,lw=10,st=INK):
    r=min(r,w/2,h/2);c.new_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path();fs(c,f,lw,st)
def el(c,x,y,a,b=None,f=None,lw=10,st=INK):
    b=b or a
    if abs(a)<.01 or abs(b)<.01:return
    c.new_path();c.save();c.translate(x,y);c.scale(a,b);c.arc(0,0,1,0,2*pi);c.restore();c.close_path();fs(c,f,lw,st)
def poly(c,p,f=None,lw=10,st=INK,close=True):
    c.new_path();[c.line_to(*q) for q in p]
    if close:c.close_path()
    fs(c,f,lw,st)
def line(c,p,w=10,col=INK): poly(c,p,None,w,col,False)
def curve(c,a,b,d,w,col=INK,out=0):
    for ww,cc in ([(w+out*2,INK)] if out else [])+[(w,col)]:
        c.new_path();c.move_to(*a);c.curve_to(a[0]+(b[0]-a[0])*.66,a[1]+(b[1]-a[1])*.66,d[0]+(b[0]-d[0])*.66,d[1]+(b[1]-d[1])*.66,*d)
        c.set_source_rgba(*cc);c.set_line_width(ww);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def text(c,s,x,y,size,col=WHITE,out=0,font=FONT,al=.5,maxw=None):
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL if font==FONT else C.FONT_WEIGHT_BOLD);c.set_font_size(size)
    w=c.text_extents(s)[4]
    if maxw and w>maxw: size*=maxw/w;c.set_font_size(size);w=maxw
    c.new_path();c.move_to(x-w*al,y+size*.35);c.text_path(s)
    if out:c.set_source_rgba(*INK);c.set_line_width(out*2);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    c.set_source_rgba(*col);c.fill();return w
class at:
    def __init__(s,c,x,y,k=1,r=0,ky=None): s.c=c;s.a=(x,y,k,r,ky if ky is not None else k)
    def __enter__(s):
        c=s.c;x,y,k,r,ky=s.a;c.save();c.translate(x,y);c.rotate(r);c.scale(max(k,.001) if k>=0 else k,max(ky,.001))
    def __exit__(s,*a): s.c.restore()
def bg(c,a,b=None):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*(b or a));c.set_source(g);c.paint()
def rays(c,x,y,col,t,n=14,sp=.15,al=1):
    for i in range(n):
        a=i*2*pi/n+t*sp;c.new_path();c.move_to(x,y);c.line_to(x+2400*cos(a),y+2400*sin(a));c.line_to(x+2400*cos(a+pi/n),y+2400*sin(a+pi/n));c.close_path();c.set_source_rgba(*col,al);c.fill()
def shadow(c,x,y,a): el(c,x,y,a,a*.16,(0,0,0,.22),0)
def limb(c,a,d,bend,w,col,n=(0,0)):
    mx,my=(a[0]+d[0])/2,(a[1]+d[1])/2;dx,dy=d[0]-a[0],d[1]-a[1];L=math.hypot(dx,dy) or 1
    curve(c,a,(mx-dy/L*bend,my+dx/L*bend),d,w,col,9)
def head(c,x,y,t,eyes='half',mouth='frown',look=(0,0),k=1,r=0,skin=SKIN,hair=hx('5A3420'),style='tuft',brow=None,sweat=False,seed=0,glasses=False,beard=False,blush=False,must=False):
    with at(c,x,y,k,r):
        if style=='long': rr(c,-140,-130,280,330,120,hair)
        if style=='melena':[rr(c,e*102-44,-90,88,275,40,hair) for e in(-1,1)]
        el(c,-122,12,28,34,skin);el(c,122,12,28,34,skin)
        c.new_path();c.move_to(-122,-20);c.curve_to(-125,-175,125,-175,122,-20);c.curve_to(128,90,85,135,0,135);c.curve_to(-85,135,-128,90,-122,-20);c.close_path();fs(c,skin)
        if style=='tuft':
            c.new_path();c.move_to(-122,-30);c.curve_to(-140,-150,-70,-178,-10,-165);c.curve_to(-20,-215,40,-240,70,-205);c.curve_to(45,-205,45,-185,55,-160);c.curve_to(120,-140,130,-80,121,-30);c.curve_to(100,-60,95,-90,80,-100);c.curve_to(20,-75,-60,-80,-85,-100);c.curve_to(-100,-80,-105,-55,-122,-30);c.close_path();fs(c,hair)
        elif style in('long','melena'):
            c.new_path();c.move_to(-126,0);c.curve_to(-140,-190,140,-190,126,0);c.curve_to(110,-60,60,-95,-20,-100);c.curve_to(-70,-90,-110,-50,-126,0);c.close_path();fs(c,hair)
        elif style=='curly':
            B=[(-105,-85,42),(-75,-135,46),(-20,-160,50),(42,-155,48),(92,-118,44),(114,-70,34)]
            for a in B:el(c,*a,None,INK,18)
            for a in B:el(c,*a,None,hair,0)
            el(c,0,-115,85,32,hair,0)
        elif style=='flat': rr(c,-118,-172,236,85,34,hair)
        elif style=='cap':
            c.new_path();c.move_to(-126,-50);c.curve_to(-120,-200,120,-200,126,-50);c.close_path();fs(c,RED);rr(c,20,-72,170,34,17,RED)
        if beard:
            c.new_path();c.move_to(-122,10);c.curve_to(-128,95,-85,142,0,142);c.curve_to(85,142,128,95,122,10);c.curve_to(95,60,60,48,0,52);c.curve_to(-60,48,-95,60,-122,10);c.close_path();fs(c,hair)
        if blush:
            for e in(-1,1):el(c,e*82,42,22,14,(1,.35,.35,.45),0)
        bl=((t+seed*1.3)%2.7)<.12 and eyes in('open','half','angry')
        for s in(-1,1):
            ex,ey=s*48,-18
            if eyes in('happy','closed') or bl:
                c.new_path()
                if eyes=='happy':c.arc(ex,ey+12,28,pi*1.08,pi*1.92)
                else:c.arc(ex,ey-10,28,pi*.12,pi*.88)
                fs(c,None,10)
            else:
                R=(38,44) if eyes!='wide' else (45,56)
                el(c,ex,ey,*R,WHITE,8);el(c,ex+look[0]*17,ey+look[1]*20+(4 if eyes=='half' else 0),13 if eyes!='wide' else 9,None,INK,0)
                if eyes in('half','angry'):
                    c.save();c.new_path();c.save();c.translate(ex,ey);c.scale(*R);c.arc(0,0,1,0,2*pi);c.restore();c.clip()
                    q=0 if eyes=='half' else s*14
                    poly(c,[(ex-60,ey-60),(ex+60,ey-60),(ex+60,ey-8-q),(ex-60,ey-8+q)],tuple(v*.88 for v in skin),8);c.restore();el(c,ex,ey,*R,None,8)
            b=brow if brow is not None else {'angry':16,'half':-8,'wide':-14,'happy':-4}.get(eyes,0)
            up={'wide':-22,'happy':-12}.get(eyes,0)
            line(c,[(ex-s*30,ey-54+up+b),(ex+s*32,ey-60+up-b)],15,hair)
        el(c,0,28,25,21,tuple([min(1,skin[0]*1.02),skin[1]*.82,skin[2]*.75]),8)
        c.new_path()
        if mouth=='talk':
            o=10+26*abs(sin(t*11+seed)*cos(t*4.3+seed));el(c,0,88,40,o,hx('7A1F2B'),9)
            if o>20:el(c,0,88+o*.45,22,o*.35,hx('E8707A'),0)
        elif mouth=='frown':c.arc(0,115,38,pi*1.2,pi*1.8);fs(c,None,11)
        elif mouth=='smile':c.arc(0,52,52,pi*.18,pi*.82);fs(c,None,11)
        elif mouth=='grin':c.arc(0,65,54,0,pi);c.close_path();fs(c,WHITE,9)
        elif mouth=='o':el(c,0,92,20+2*sin(t*9),26,hx('7A1F2B'),9)
        elif mouth=='whistle':el(c,14,86,13,14,hx('7A1F2B'),8)
        elif mouth=='wavy':
            c.move_to(-42,90);c.curve_to(-20,65,-12,115,4,90);c.curve_to(18,66,28,112,44,88);fs(c,None,11)
        elif mouth=='tape':
            with at(c,0,88,1,-.06):rr(c,-68,-24,136,48,8,hx('D9DEE8'),8)
        else:line(c,[(-34,90),(34,90)],11)
        if must:
            for e in(-1,1):
                c.new_path();c.move_to(0,48);c.curve_to(e*30,36,e*62,50,e*78,74);c.curve_to(e*50,80,e*20,78,0,64);c.close_path();fs(c,hair,7)
        if glasses:
            for e in(-1,1):rr(c,e*48-50,-66,100,98,40,None,11)
            line(c,[(-4,-22),(4,-22)],11)
        if sweat:
            q=(t*1.3)%1;c.new_path();sx,sy=112,-95+q*50;c.move_to(sx,sy-26);c.curve_to(sx+28,sy+12,sx-28,sy+12,sx,sy-26);fs(c,hx('6EC8F5'),6)
def guy(c,x,y,t,k=1,L=(-150,-40),R=(150,-40),legs='stand',lean=0,shirt=TEAL,pants=NAVY,tie=True,bL=30,bR=-30,hd=None,front='LR',spd=9,hr=0,hy=0,skin=SKIN,flip=1,hand=True,**h):
    """origen: pies. torso 230, cabeza grande"""
    hh=abs(sin(t*spd))*12 if legs=='walk' else 3*sin(t*3)
    with at(c,x,y,k*flip,0,k):
        hip=-150-hh
        if legs in('stand','walk'):
            for s in(-1,1):
                if legs=='walk':
                    p=t*spd+(0 if s>0 else pi);fx,fy=95*cos(p),-max(0,sin(p))*60
                else: fx,fy=s*48,0
                limb(c,(s*34,hip),(fx,fy-22),-14 if legs=='walk' else 0,36,pants);rr(c,fx-36,fy-34,92 if legs=='walk' or s>0 else 84,40,20,hx('3A2A2A'),9)
        elif legs=='sit':
            for s in(-1,1): limb(c,(s*34,-150),(s*42+46,-22),-50,38,pants);rr(c,s*42+14,-34,88,40,20,hx('3A2A2A'),9)
        with at(c,0,hip,1,lean):
            arm=lambda S,H_,b:(limb(c,(S*82,-172),H_,b,34,shirt),el(c,H_[0],H_[1],25,None,skin,9) if hand else 0)
            if 'L' not in front:arm(-1,L,bL)
            if 'R' not in front:arm(1,R,bR)
            c.new_path();c.move_to(-72,-215);c.curve_to(-112,-205,-112,-60,-98,12);c.line_to(98,12);c.curve_to(112,-60,112,-205,72,-215);c.close_path();fs(c,shirt)
            if tie:poly(c,[(-17,-205),(17,-205),(12,-180),(26,-75),(0,-45),(-26,-75),(-12,-180)],YEL,8)
            head(c,0,-318+hy,t,r=hr,skin=skin,**h)
            if 'L' in front:arm(-1,L,bL)
            if 'R' in front:arm(1,R,bR)
def bubble(c,x,y,w,h,tail,s,k=1,size=70,f=WHITE,col=INK,r=0):
    if k<=0:return
    with at(c,x,y,k,r):
        tx,ty=tail;sg=1 if ty>0 else -1
        rr(c,-w/2,-h/2,w,h,50,f)
        p=[(tx*.35-32,sg*(h/2-6)),(tx,ty),(tx*.35+32,sg*(h/2-6))];poly(c,p,f,0);line(c,p,10)
        ls=s.split('\n')
        for i,q in enumerate(ls):text(c,q,0,(i-(len(ls)-1)/2)*size*1.05,size,col,maxw=w-50)
def label(c,s,x,y,k=1,size=80,f=RED,col=WHITE,r=-.04,pad=40):
    if k<=0:return
    with at(c,x,y,k,r):
        c.select_font_face(FONT);c.set_font_size(size);w=min(c.text_extents(s)[4],930)
        rr(c,-w/2-pad+8,-size*.75+12,w+2*pad,size*1.5,24,(0,0,0,.3),0);rr(c,-w/2-pad,-size*.75,w+2*pad,size*1.5,24,f);text(c,s,0,0,size,col,maxw=930)
def coin(c,x,y,r=34,ph=0):
    q=max(.15,abs(cos(ph)));el(c,x,y,r*q,r,YEL,7)
    if q>.5:
        with at(c,x,y,q,0,1):text(c,'$',0,0,r*1.2,hx('B37A00'))
def cloud(c,x,y,k=1,f=hx('7C8798'),lw=10,r=0):
    with at(c,x,y,k,r):
        B=[(-120,20,70),(-50,-35,85),(50,-40,80),(125,15,68),(0,30,80)]
        if lw:
            for a in B:el(c,*a,None,INK,lw*2)
        for a in B:el(c,*a,None,f,0)
def car(c,x,y,col,t,k=1,drv=None,flip=1):
    with at(c,x,y+2*sin(t*22+x),k*flip,0,k):
        c.new_path();c.move_to(-170,-110);c.line_to(-130,-290);c.curve_to(-120,-318,100,-318,120,-290);c.line_to(185,-110);c.close_path();fs(c,col)
        poly(c,[(-142,-120),(-108,-275),(-6,-275),(-6,-120)],hx('CDEBFA'),8);poly(c,[(14,-120),(14,-275),(94,-275),(150,-120)],hx('CDEBFA'),8)
        if drv:
            c.save();c.new_path();c.rectangle(-300,-700,620,582);c.clip();drv();c.restore()
        rr(c,-290,-128,590,118,50,col);rr(c,262,-100,44,38,14,hx('FFE98A'),8);rr(c,-300,-100,36,38,12,RED,8)
        for wx in(-165,170):el(c,wx,-12,60,None,hx('2A2733'));el(c,wx,-12,24,None,hx('D5DAE3'),8)
def receipt(c,x,y,w,h,items,size=46,title='FACTURA',tot=None):
    n=int(w/40);st=w/n
    p=[(x,y),(x+w,y),(x+w,y+h)]+[(x+w-st*(i+.5),y+h+(26 if i%2==0 else 0)) for i in range(n)]+[(x,y+h)]
    poly(c,[(a+14,b+14) for a,b in p],(0,0,0,.25),0);poly(c,p,hx('FFFDF6'),9)
    c.save();c.new_path();c.rectangle(x,y,w,h);c.clip()
    text(c,title,x+w/2,y+h-len(items)*size*1.75-size*3.4-(size*2.2 if tot else 0),size*1.5,INK)
    for i,(a,b) in enumerate(items):
        yy=y+h-(len(items)-i)*size*1.75-size*.8-(size*2.2 if tot else 0);text(c,a,x+34,yy,size,INK,al=0);text(c,b,x+w-34,yy,size,RED,al=1)
    if tot:
        yy=y+h-size*1.5;line(c,[(x+34,yy-size*1.2),(x+w-34,yy-size*1.2)],7);text(c,tot[0],x+34,yy,size*1.35,INK,al=0);text(c,tot[1],x+w-34,yy,size*1.35,RED,al=1)
    c.restore()
def note(c,x,y,k=1,col=INK):
    with at(c,x,y,k):el(c,-14,22,20,15,col,0);line(c,[(3,20),(3,-42),(34,-28)],9,col)
def spark(c,x,y,r,col=YEL,lw=7):
    poly(c,[(x+(r if i%2==0 else r*.32)*cos(i*pi/4-pi/2),y+(r if i%2==0 else r*.32)*sin(i*pi/4-pi/2)) for i in range(8)],col,lw)

def X_(c,x,y,r,k=1,w=70):
    if k>0:
        with at(c,x,y,k):
            for a in((-r,-r,r,r),(-r,r,r,-r)):line(c,[a[:2],a[2:]],w)
            for a in((-r,-r,r,r),(-r,r,r,-r)):line(c,[a[:2],a[2:]],w*.62,RED)
def tick(c,x,y,r,k=1,w=60):
    if k>0:
        with at(c,x,y,k):
            p=[(-r,0),(-r*.25,r*.75),(r*1.2,-r*.9)];line(c,p,w);line(c,p,w*.58,GRN)
def clock(c,x,y,r,a,b,f=WHITE,rim=None):
    el(c,x,y,r,None,rim or f,12)
    if rim:el(c,x,y,r*.82,None,f,8)
    for i in range(12):
        q=i*pi/6;line(c,[(x+r*.66*cos(q),y+r*.66*sin(q)),(x+r*.75*cos(q),y+r*.75*sin(q))],7)
    line(c,[(x,y),(x+r*.4*sin(a),y-r*.4*cos(a))],r*.09+4);line(c,[(x,y),(x+r*.62*sin(b),y-r*.62*cos(b))],r*.06+4);el(c,x,y,r*.07+3,None,RED,5)
def phone(c,x,y,w,h,k=1,r=0,scr=WHITE,fn=None):
    if k<=0:return
    with at(c,x,y,k,r):
        rr(c,-w/2,-h/2,w,h,w*.13,hx('2A2733'),12);m=w*.055;rr(c,-w/2+m,-h/2+m,w-2*m,h-2*m,w*.09,scr,6)
        c.save();c.new_path();c.rectangle(-w/2+m,-h/2+m,w-2*m,h-2*m);c.clip()
        if fn:fn()
        c.restore();rr(c,-w*.14,-h/2+m+10,w*.28,24,12,INK,0)
def dots(c,col,r=14):
    for i in range(7):
        for j in range(13):el(c,60+i*170+(j%2)*85,80+j*150,r,None,col,0)
def stamp(c,s,x,y,k,size=100,r=-.18,col=RED):
    if k<=0:return
    with at(c,x,y,k,r):
        c.select_font_face(FONT);c.set_font_size(size);w=c.text_extents(s)[4]+70
        rr(c,-w/2,-size*.75,w,size*1.5,20,WHITE,0);rr(c,-w/2,-size*.75,w,size*1.5,20,None,16,col);text(c,s,0,0,size,col)
def title(c,a,b,sa=100,sb=108):
    label(c,a,540,215,1,sa,INK,WHITE,-.03);label(c,b,540,365,1,sb,YEL,INK,.02)
