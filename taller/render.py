import sys,json,subprocess,os,numpy as np,cv2,re
from kit import *
import importlib
P=sys.argv.pop(1);esc=importlib.import_module('esc_'+P);M=json.load(open(P+'/meta.json'));FPS=30
KEY=esc.KEY
SUB=[]
for m in M:
    for q,a,b in m['sents']:
        ws=q.split();ch=[];cur=''
        for w in ws:
            if cur and (len(cur)+len(w)>24 or (cur[-1] in ',.:?' and len(cur)>11)):ch.append(cur);cur=w
            else:cur=(cur+' '+w).strip()
        if len(cur)<7 and ch and len(ch[-1])+len(cur)<30:ch[-1]+=' '+cur
        else:ch.append(cur)
        L=[len(x)+(3 if x[-1] in ',.:' else 0) for x in ch];p=a
        for x,l in zip(ch,L):
            e=p+(b-a)*l/sum(L);SUB.append((p-.04,e-.04 if x is not ch[-1] else b+.12,x));p=e
def sub(c,T):
    for a,b,x in SUB:
        if a<=T<b:
            c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);sz=66;c.set_font_size(sz);ws=x.split();sp=c.text_extents('a a')[4]-c.text_extents('aa')[4]
            w=[c.text_extents(q)[4] for q in ws];tot=sum(w)+sp*(len(ws)-1);k=min(1,900/tot)*(.9+.1*ease(T,a,.12))
            with at(c,540,1600,k):
                rr(c,-tot/2-38,-62,tot+76,124,28,(.05,.04,.09,.88),0);X=-tot/2
                for q,ww in zip(ws,w):text(c,q,X,2,sz,YEL if re.sub(r'[^\wáéíóúñ]','',q.lower()) in KEY else WHITE,font='Poppins',al=0);X+=ww+sp
def frame(i,n):
    m=M[i];T=n/FPS;t=T-m['start'];d=m['end']-m['start'];s=[q[1]-m['start']-.06 for q in m['sents']]
    if len(s)==1 and i>8:pass
    S=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(S)
    z=1+.035*t/d+(.10*(1-ease(t,0,.22)) if i else 0)
    c.translate(540,960);c.scale(z,z);c.translate(-540,-960);esc.SC[i](c,t,s);c.identity_matrix();sub(c,T);S.flush()
    return cv2.cvtColor(np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
def rng(i):
    import math;return math.ceil(M[i]['start']*FPS-1e-6),math.ceil(M[i]['end']*FPS-1e-6)
if __name__=='__main__':
    if sys.argv[1]=='s':
        fr=[]
        for a in sys.argv[2:]:
            i,t=a.split(':');fr.append(cv2.resize(frame(int(i)-1,round((M[int(i)-1]['start']+float(t))*FPS)),(432,768),interpolation=cv2.INTER_AREA))
        r=5;fr+=[fr[0]*0]*((-len(fr))%r);o=np.vstack([np.hstack(fr[j:j+r]) for j in range(0,len(fr),r)]);cv2.imwrite(P+'/sheet.jpg',o[...,::-1])
    else:
        for i in map(int,sys.argv[1:]):
            f=f'{P}/sc{i:02d}.mp4';p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {f}.tmp.mp4'.split(),stdin=subprocess.PIPE)
            for n in range(*rng(i-1)):p.stdin.write(frame(i-1,n).tobytes())
            p.stdin.close();assert p.wait()==0;os.rename(f+'.tmp.mp4',f);print(f,flush=True)
