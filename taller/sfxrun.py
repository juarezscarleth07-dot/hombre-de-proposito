import sys,os,numpy as np,json,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt
P=sys.argv[1];sys.path.insert(0,os.getcwd());SR=48000;rg=np.random.default_rng(3);M=json.load(open(P+'/meta.json'));v,_=sf.read(P+'/voz_raw.wav')
T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def sw(f0,f1,d,h=1,dec=5):
    t=T(d);f=f0*(f1/f0)**(t/d);p=2*np.pi*np.cumsum(f)/SR;return sum(np.sin(p*k)/k**1.5 for k in range(1,h+1))*np.exp(-dec*t/d)*np.minimum(1,t/.004)
def whoosh(d=.32):
    t=T(d);n=rg.standard_normal(len(t));return (bp(n,400,1800)+.6*bp(n,1500,5000)*t/d)*np.sin(np.pi*t/d)**2*1.4
def ding(f,d=.7):t=T(d);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+3*k)) for k,a in((1,1),(2.76,.5),(5.4,.25)))*np.minimum(1,t/.002)
pop=lambda:sw(330,900,.09,1,3)
def cat(*p):
    L=max(int(a*SR)+len(x) for a,x in p);o=np.zeros(L)
    for a,x in p:i=int(a*SR);o[i:i+len(x)]+=x
    return o
def bell():
    t=T(1.0);return sum(np.sin(2*np.pi*f*t) for f in(1900,2430,3100))/3*(np.sin(2*np.pi*13*t)>-.3)*np.minimum(1,(1-t)*8)
def horn(d=.38):t=T(d);return sum(np.tanh(2*np.sin(2*np.pi*f*t)) for f in(420,525))/2*np.minimum(1,np.minimum(t,d-t)/.015)
def thunder():t=T(1.3);return sosfilt(butter(3,240,'low',fs=SR,output='sos'),rg.standard_normal(len(t)))*np.exp(-3*t)*np.minimum(1,t/.02)*4
def thud():return cat((0,sw(170,45,.28,2,5)),(0,bp(rg.standard_normal(int(.05*SR)),200,1500)*.4))
def rain(d):t=T(d);return bp(rg.standard_normal(len(t)),1500,7000)*np.minimum(1,np.minimum(t,d-t)/.3)
cash=lambda:cat((0,bp(rg.standard_normal(int(.05*SR)),1000,5000)),(.07,ding(2100)),(.15,ding(2650)))
coins=lambda n,st=.12:cat(*[(i*st,ding(2600+400*((i*3)%4),.22)*.7) for i in range(n)])
def zip_(d):t=T(d);return bp(rg.standard_normal(len(t)),900,4000)*(np.sin(2*np.pi*26*t)>0)*np.minimum(1,(d-t)*6)
boing=lambda:sw(180,420,.4,3,3)*(1+.5*np.sin(2*np.pi*22*T(.4)))
wrong=lambda:cat((0,horn(.16)*.8),(.2,horn(.28)*.8))
ok=lambda:cat((0,ding(880,.4)),(.1,ding(1320,.6)))
spark=lambda:cat(*[(i*.06,ding(f,.4)*.6) for i,f in enumerate((1568,1976,2349,3136))])
def whis(ns):return cat(*[(a,(lambda t:np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*6*t)*.3)*np.minimum(1,np.minimum(t,d-t)/.03))(T(d))) for a,f,d in ns])
down=lambda:sw(800,180,.9,2,1.2); up=lambda:sw(300,1100,.45,2,1.5)
creak=lambda:sw(260,330,.22,6,2)
drip=lambda:sw(900,1700,.07,1,3)
def bubbles():return cat(*[(i*.09,sw(400+130*i,800+130*i,.08,1,3)) for i in range(4)])
def growl(d=.7):t=T(d);return np.tanh(3*np.sin(2*np.pi*(75+12*np.sin(2*np.pi*7*t))*t))*bp(rg.standard_normal(len(t)),60,900)*np.sin(np.pi*t/d)
def tictac(n,st=.25):return cat(*[(i*st,sw(1800 if i%2 else 1300,900,.03,1,4)) for i in range(n)])
def snore():t=T(1.0);return bp(rg.standard_normal(len(t)),90,420)*np.sin(np.pi*t)**2*(1+.8*np.sin(2*np.pi*24*t))
def step(n,st=.3):return cat(*[(i*st,sw(210,80,.09,2,4)) for i in range(n)])
def crowd(d=1.2):t=T(d);return bp(rg.standard_normal(len(t)),700,3500)*np.sin(np.pi*t/d)*(1+.4*rg.standard_normal(len(t)))
def slam():return cat((0,sw(120,38,.4,3,5)),(0,bp(rg.standard_normal(int(.12*SR)),150,2500)*np.exp(-30*T(.12))))
def fanf():return cat(*[(a,(ding(f,.5)*.5+sw(f,f,.3,5,3)*.4*np.r_[1.][0]) if 0 else (a and 0 or 0,) ) for a,f in ()]) if 0 else cat((0,sw(523,523,.16,5,2)),(.17,sw(659,659,.16,5,2)),(.34,sw(784,784,.45,5,2)))
neigh=lambda:sw(1100,480,.8,5,2)*(1+.6*np.sin(2*np.pi*14*T(.8)))
S=lambda i,j:M[i-1]['sents'][j][1]-M[i-1]['start']-.06
exec(open(P+'/fx.txt').read())
fx=np.zeros(len(v)+2*SR)
def put(t,x,g):
    i=int(t*SR);x=x/np.max(np.abs(x))*g;x=x[:len(fx)-i];fx[i:i+len(x)]+=x
for i in range(1,len(M)):put(M[i]['start']-.16,whoosh(),.3)
for i,t,x,g in E:put(M[i-1]['start']+t,x,g)
fx=fx[:len(v)]
# voz: limpia, con cuerpo y presencia
sos=butter(2,70,'high',fs=SR,output='sos');y=sosfiltfilt(sos,v)
y+=.22*sosfiltfilt(butter(1,[110,240],'band',fs=SR,output='sos'),y)+.18*sosfiltfilt(butter(1,[2600,5200],'band',fs=SR,output='sos'),y)
sf.write(P+'/voz_eq.wav',y/np.max(np.abs(y))*.8,SR)
subprocess.run(f'ffmpeg -y -v error -i {P}/voz_eq.wav -af acompressor=threshold=0.12:ratio=2.5:attack=8:release=120:makeup=1.6,alimiter=limit=0.85 -ar 48000 -c:a pcm_f32le {P}/voz_c.wav',shell=True,check=True)
y,_=sf.read(P+'/voz_c.wav');n=min(len(y),len(fx));y=y[:n];fx=fx[:n]
env=np.maximum(np.convolve(np.abs(y)[::48],np.ones(120)/120,'same'),0);env=np.interp(np.arange(n),np.arange(len(env))*48,env)
fx*=1-.5*np.clip(env/.08,0,1)
mix=np.stack([y+.55*fx]*2,1);sf.write(P+'/mix.wav',mix,SR,subtype='FLOAT')
