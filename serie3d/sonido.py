# Uso: python3 sonido.py capNN -> capNN/mezcla.wav. Los sonidos y la musica de cada capitulo van en capNN/sonido.py
# Uso: python3 sonido.py X   lee X/voz.wav, X/meta.json y X/sonido.txt -> X/mezcla.wav
# sonido.txt: A=[(escena_desde, escena_hasta, ambiente, volumen)]  E=[(escena, segundo, efecto, volumen)] ; S(escena, frase)=inicio de la frase. Escenas desde 1.
import numpy as np, soundfile as sf, json, sys, subprocess
from scipy.signal import butter,sosfilt,fftconvolve
K=sys.argv[1]; SR=44100; M0=json.load(open(K+'/meta.json')); N=int(M0['T']*SR); v=np.zeros(N); rg=np.random.default_rng(3); TAU=2*np.pi
tt=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lpf(x,a): return sosfilt(butter(2,a,'low',fs=SR,output='sos'),x)
nz=lambda n:rg.normal(size=n)
def env(t,d,a=.02,r=.2): return np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def slow(n,f,lo=.3): k=int(n/SR*f)+4; return lo+(1-lo)*np.interp(np.arange(n)*f/SR,np.arange(k),rg.random(k))
def sweep(a,b,d,k=3): t=tt(d); return np.sin(TAU*np.cumsum(a*(b/a)**(t/d))/SR)*np.exp(-t*k)
# ambientes: funcion(n)
def a_viento(n): return bp(nz(n),180,700)*slow(n,.5,.15)*1.3
def a_noche(n):
  t=np.arange(n)/SR; x=np.zeros(n)
  for f,r,p in((4100,2.1,0),(4550,1.7,.4),(3800,1.3,.8)): x+=np.sin(TAU*f*t)*(np.sin(TAU*28*t)>0)*((t*r+p)%1<.38)*.22
  return lpf(x,6000)*slow(n,.4,.4)+a_viento(n)*.35
def a_cueva(n):
  t=np.arange(n)/SR; x=(np.sin(TAU*55*t)+.6*np.sin(TAU*82.6*t+np.sin(t*.7)))*.45*slow(n,.3,.5)+lpf(nz(n),220)*1.1
  for q in np.arange(1,n/SR-1,2.7): i=int((q+rg.random())*SR); d=sweep(1500,700,.09,30); x[i:i+len(d)]+=d[:max(0,n-i)]*.5; j=i+int(.23*SR); x[j:j+len(d)]+=d[:max(0,n-j)]*.16 if j<n else 0
  return x
def a_gente(n):
  x=np.zeros(n)
  for i in range(7): x+=bp(nz(n),260+i*90,420+i*130)*np.maximum(0,slow(n,4+i*.7,-.6))
  return x*.8
def a_fuego(n):
  x=lpf(nz(n),420)*slow(n,7,.4)*1.4; 
  for _ in range(int(n/SR*9)): i=rg.integers(0,max(1,n-900)); x[i:i+600]+=nz(600)*np.exp(-np.arange(600)/90)*rg.random()*2
  return x
def a_lluvia(n): return bp(nz(n),900,7000)*.75+lpf(nz(n),300)*.6
def a_alba(n):
  x=a_viento(n)*.35
  for q in np.arange(.4,n/SR-.6,.9):
    f=rg.uniform(2300,3800); c=np.concatenate([sweep(f*rg.uniform(.85,1),f*rg.uniform(1,1.3),.07,6),np.zeros(1800)]*int(rg.integers(2,5))); i=int((q+rg.random()*.6)*SR); c=c[:max(0,n-i)]; x[i:i+len(c)]+=c*rg.uniform(.15,.45)
  return x
def a_mar(n): return bp(nz(n),120,1500)*(.35+.65*np.sin(np.arange(n)/SR*TAU*.13)**2)*1.2
def a_nada(n): return np.zeros(n)
# efectos
def rugido(): 
  t=tt(1.7); f=95+45*np.sin(np.pi*t/1.7); p=np.cumsum(f)/SR; x=np.sign(np.sin(TAU*p))*.5+nz(len(t))*.9; return lpf(x*(.6+.4*np.sin(TAU*31*t)),900)*np.sin(np.pi*np.minimum(1,t/1.7))**.8*1.6
def grunido(): t=tt(1.1); return lpf(np.sign(np.sin(TAU*62*t+3*np.sin(TAU*3*t)))*.7+nz(len(t))*.5,420)*(.5+.5*np.sin(TAU*24*t))*np.sin(np.pi*t/1.1)*1.3
def piedra(): t=tt(1.6); return lpf(nz(len(t)),330)*slow(len(t),18,.2)*env(t,1.6,.1,.3)*2.6
def golpe(): t=tt(.9); return sweep(95,32,.9,5)*1.5+lpf(nz(len(t)),500)*np.exp(-t*18)*1.6
def impacto(): t=tt(2.6); return sweep(70,28,2.6,1.6)*1.4+lpf(nz(len(t)),240)*np.exp(-t*5)*1.4
def soplo(): t=tt(.7); return bp(nz(len(t)),300,2400)*np.sin(np.pi*t/.7)**2*.9
def subida(): t=tt(1.8); return bp(nz(len(t)),400,5000)*(t/1.8)**3*1.1+np.sin(TAU*np.cumsum(120+500*(t/1.8)**2)/SR)*(t/1.8)**2*.25
def brillo():
  x=np.zeros(int(2.2*SR))
  for i,f in enumerate((523,659,784,1047,1319,1568)): t=tt(1.5); y=(np.sin(TAU*f*t)+.3*np.sin(TAU*2.01*f*t))*np.exp(-t*2.6)*np.minimum(1,t*60)*.22; k=int(i*.08*SR); x[k:k+len(y)]+=y
  return x
def campana(): t=tt(2.4); return sum(a*np.sin(TAU*220*m*t)*np.exp(-t*k) for m,a,k in((1,.6,1.5),(2.0,.35,2.2),(2.76,.3,3),(5.4,.12,6)))*np.minimum(1,t*200)
def coro(): t=tt(4.); return sum(np.sin(TAU*f*t+1.5*np.sin(TAU*4.8*t+i))*.16 for i,f in enumerate((261.6,329.6,392,523.3,659.3)))*np.sin(np.pi*t/4)**.7
def pasos(n=5,v=.33): x=np.zeros(int((n*v+.3)*SR)); [x.__setitem__(slice(int(i*v*SR),int(i*v*SR)+4000),x[int(i*v*SR):int(i*v*SR)+4000]+lpf(nz(4000),700)*np.exp(-np.arange(4000)/600)*1.3) for i in range(n)]; return x
def carrera(): return pasos(11,.17)
def pluma(): t=tt(1.3); return bp(nz(len(t)),2200,6500)*np.abs(np.sin(TAU*5*t))**2*env(t,1.3)*.45
def sello(): t=tt(.4); return golpe()[:len(t)]*.8+bp(nz(len(t)),500,2500)*np.exp(-t*40)
def papel(): t=tt(.5); return bp(nz(len(t)),1500,8000)*slow(len(t),40,0)*env(t,.5,.05,.2)*.6
def puerta(): t=tt(.8); return np.sign(np.sin(TAU*np.cumsum(140+70*np.sin(t*9))/SR))*.12*env(t,.8)+np.pad(golpe()[:int(.3*SR)],(int(.5*SR),0))[:len(t)]*.8
def trueno(): t=tt(3.2); return lpf(nz(len(t)),170)*np.exp(-t*1.2)*slow(len(t),9,.2)*4
def corazon(): b=sweep(75,40,.18,12); x=np.zeros(int(1.2*SR)); x[:len(b)]+=b*1.6; k=int(.26*SR); x[k:k+len(b)]+=b*1.1; return x
def toque(): return sweep(520,780,.10,16)*.7
def tic(): return sweep(2100,1700,.03,60)*.6
def cadena(): x=np.zeros(int(.8*SR)); [x.__setitem__(slice(k,k+3500),x[k:k+3500]+sum(np.sin(TAU*f*np.arange(3500)/SR) for f in(2900,4300,5700))*np.exp(-np.arange(3500)/500)*.22) for k in (rg.random(12)*.65*SR).astype(int)]; return x
def ola(): t=tt(2.4); return bp(nz(len(t)),200,3000)*np.sin(np.pi*t/2.4)**2*1.3
def oveja(): t=tt(.7); f=420+25*np.sin(TAU*11*t); return bp(np.sign(np.sin(TAU*np.cumsum(f)/SR)),400,2200)*np.sin(np.pi*t/.7)*.5
def trompeta(): x=np.zeros(int(1.6*SR)); [x.__setitem__(slice(int(q*SR),int(q*SR)+int(d*SR)),lpf(np.sign(np.sin(TAU*f*tt(d)))*.45*env(tt(d),d,.03,.1),2400)) for q,f,d in((0,294,.25),(.28,294,.2),(.5,440,.9))]; return x

from scipy.signal import resample_poly
for f,t in M0['V']:
  x,sr=sf.read(K+'/'+f); x=resample_poly(x,SR,sr) if sr!=SR else x; i=int(t*SR); v[i:i+len(x)]+=x[:N-i]
v=v/np.abs(v).max()*.9; Z=M0['S']; S=lambda e,p=0:Z[e]['P'][p]
amb=np.zeros(N); fx=np.zeros(N)
def A(a,b,nm,g):
  i,j=int(Z[a]['t0']*SR),min(N,int((Z[b]['t0']+Z[b]['d'])*SR)); x=globals()['a_'+nm](j-i); f=int(min(.5*SR,(j-i)/3)); w=np.ones(j-i); w[:f]=np.linspace(0,1,f); w[-f:]=np.linspace(1,0,f); amb[i:j]+=x*w*g
def E(e,q,x,g): i=int((Z[e]['t0']+max(0,q))*SR); x=x[:max(0,N-i)]; fx[i:i+len(x)]+=x*g
def chisp(d=.5): t=tt(d); return bp(nz(len(t)),1500,9000)*(rg.random(len(t))>.93)*env(t,d)*3
def risa():
  x=np.zeros(int(2.0*SR))
  for k in range(5):
    for q in range(6): f=rg.uniform(190,420); y=bp(np.sign(np.sin(TAU*f*tt(.1)))*.5+nz(int(.1*SR))*.2,300,2400)*np.hanning(int(.1*SR)); i=int((.1*rg.random()+q*.19+k*.07)*SR); x[i:i+len(y)]+=y[:max(0,len(x)-i)]*.5
  return x
def apagon(): t=tt(1.6); return np.sin(TAU*np.cumsum(420*np.exp(-t*2.2)+30)/SR)*np.exp(-t*1.4)*.9+lpf(nz(len(t)),300)*np.exp(-t*4)
def encend(): t=tt(2.2); return np.sin(TAU*np.cumsum(60+900*(t/2.2)**2)/SR)*(t/2.2)**2*.5+bp(nz(len(t)),500,7000)*(t/2.2)**3*.7
ir=nz(int(1.4*SR))*np.exp(-tt(1.4)*4); ir/=np.sqrt((ir**2).sum())
mu=np.zeros(N)
# SIN MUSICA (lo pidio el usuario el 1-1-2027: tapaba la voz). Lo que entra por P_ no suena, salvo susto, braam, sube y reloj, que son efectos. No volver a activarla si el no lo pide.
class Ef(np.ndarray): pass
def efecto(f): return lambda *a,**k: np.asarray(f(*a,**k)).view(Ef)
coro=lambda: np.zeros(SR)  # acorde cantado: cuenta como musica
T0=lambda e,q=0: Z[e]['t0']+q
def P_(t0,x,g):
  if not isinstance(x,Ef): return
  i=int(t0*SR); x=np.asarray(x)[:max(0,N-i)]
  if i>=0 and len(x): fx[i:i+len(x)]+=x*g
hz=lambda m:440*2**((m-69)/12)
def caja(m,d=1.6): u=tt(d); f=hz(m)*(1+.0025*np.sin(TAU*4.5*u)); return (np.sin(TAU*f*u)+.45*np.sin(TAU*f*3.01*u)*np.exp(-u*6)+.2*np.sin(TAU*f*5.4*u)*np.exp(-u*12))*np.exp(-u*3.2)
def saw(f,u,n=9): return sum(np.sin(TAU*f*k*u+k)/k for k in range(1,n+1) if f*k<9000)
def stac(m,d=.26): u=tt(d); return lpf(saw(hz(m),u)+saw(hz(m)*1.006,u),2300)*np.minimum(1,u/.008)*np.exp(-u*11)
def cuer(ms,d,a=1.0,r=.6,trem=0,slide=0,cut=1900):
  u=tt(d); x=0
  for m in ms:
    for q in(.996,1.004): f=hz(m)*q*2**(slide*(u/d)**2/12); ph=TAU*np.cumsum(f)/SR; x=x+sum(np.sin(k*ph+k*q)/k for k in range(1,8))
  w=np.minimum(1,u/a)*np.minimum(1,(d-u)/r)
  if trem: w=w*(.55+.45*np.sin(TAU*trem*u))
  return lpf(x/len(ms),cut)*w
def braam(m=26,d=2.4): u=tt(d); return np.tanh(2.2*lpf(saw(hz(m),u,16)+saw(hz(m)*1.01,u,16)+.7*saw(hz(m+12)*.995,u,10),1500*1.0))*np.minimum(1,u/.03)*np.exp(-u*1.5)
def susto(d=1.5):
  u=tt(d); x=0
  for m in(86,87,89,92,93): f=hz(m)*(1+.012*np.sin(TAU*9*u+m))*(1-.05*u); x=x+saw(f.mean(),u,5)*.5+np.sign(np.sin(TAU*np.cumsum(f)/SR))*.3
  return (bp(x,500,7000)*.5+bp(nz(len(u)),800,8000)*np.exp(-u*9))*np.exp(-u*2.8)+np.pad(sweep(110,30,.7,5),(0,max(0,len(u)-int(.7*SR))))[:len(u)]*1.6
def sube(d): u=tt(d); q=u/d; return (bp(nz(len(u)),700,6500)*q**3*.8+np.sin(TAU*np.cumsum(180*2**(q*2.4))/SR)*q**2*.45)
def reloj(): u=tt(.08); return bp(nz(len(u)),1800,6000)*np.exp(-u*70)*1.6

susto,braam,sube,reloj=map(efecto,(susto,braam,sube,reloj))
exec(open(K+'/sonido.py').read())
t=np.arange(N)/SR; fx=fx+.25*fftconvolve(fx,ir)[:N]; fade=np.minimum(1,np.minimum(t/.1,(N/SR-t)/.5))

e=lpf(np.abs(v),3); duck=1-.68*np.clip(e/.09,0,1); fade=np.minimum(1,np.minimum(t/.1,(N/SR-t)/.5))
bed=(amb*.03+fx*.12*duck)*fade; sf.write(K+'/_v.wav',v,SR); sf.write(K+'/_b2.wav',bed,SR); r=lambda x:20*np.log10(np.sqrt((x**2).mean())); print('voz',r(v),'fx',r(fx*.12*duck),'pico',np.abs(bed).max())
subprocess.run('ffmpeg -v error -y -i _v.wav -i _b2.wav -filter_complex "[0]highpass=f=65,equalizer=f=150:t=q:w=1:g=2.5,equalizer=f=3600:t=q:w=1:g=2.5,acompressor=threshold=0.12:ratio=2.8:attack=7:release=110:makeup=2,aecho=0.9:0.9:34:0.04[v];[v][1]amix=2:normalize=0,acompressor=threshold=0.2:ratio=3:attack=4:release=90:makeup=1.6,loudnorm=I=-14:TP=-1.5:LRA=7,volume=1.8dB,alimiter=limit=0.84:level=false,aresample=48000,aformat=channel_layouts=stereo" mezcla.wav',shell=True,check=True,cwd=K); print('ok')
