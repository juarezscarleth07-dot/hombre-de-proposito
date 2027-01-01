# Uso: python3 sonido.py X   lee X/voz.wav, X/meta.json y X/sonido.txt -> X/mezcla.wav
# sonido.txt: A=[(escena_desde, escena_hasta, ambiente, volumen)]  E=[(escena, segundo, efecto, volumen)] ; S(escena, frase)=inicio de la frase. Escenas desde 1.
import numpy as np, soundfile as sf, json, sys, subprocess
from scipy.signal import butter,sosfilt,fftconvolve
K=sys.argv[1]; SR=44100; M=json.load(open(K+'/meta.json')); v,_=sf.read(K+'/voz.wav'); N=len(v); rg=np.random.default_rng(3); TAU=2*np.pi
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
S=lambda e,f=1:M[e-1]['ph'][f-1][1]-M[e-1]['t0']
A=[];E=[]; exec(open(K+'/sonido.txt').read())
amb=np.zeros(N); fx=np.zeros(N)
for a,b,nm,g in A:
  i,j=int(M[a-1]['t0']*SR),min(N,int(M[b-1]['t1']*SR)); x=globals()['a_'+nm](j-i); f=int(min(.8*SR,(j-i)/3)); w=np.ones(j-i); w[:f]=np.linspace(0,1,f); w[-f:]=np.linspace(1,0,f); amb[i:j]+=x*w*g
for e,q,nm,g in E:
  x=globals()[nm](); i=int((M[e-1]['t0']+max(0,q))*SR); x=x[:max(0,N-i)]; fx[i:i+len(x)]+=x*g
# colchon suave, propio
P=[(110,164.8,220,261.6),(87.3,130.8,174.6,261.6),(130.8,164.8,196,261.6),(98,146.8,196,246.9)]; t=np.arange(N)/SR; L=9.; pad=np.zeros(N)
for k in range(int(N/SR/L)+1):
  i,j=int(k*L*SR),min(N,int((k*L+L+3)*SR)); 
  if i>=N: break
  u=np.arange(j-i)/SR; w=np.minimum(1,u/3)*np.clip((L+3-u)/3,0,1)
  for m,f in enumerate(P[k%4]): pad[i:j]+=(np.sin(TAU*f*u)+.5*np.sin(TAU*f*1.004*u)+.18*np.sin(TAU*2*f*u))*w*(.30,.22,.18,.13)[m]
pad=lpf(pad,900)
ir=nz(int(1.3*SR))*np.exp(-tt(1.3)*4.2); ir/=np.sqrt((ir**2).sum()); fx=fx+.22*fftconvolve(fx,ir)[:N]
e=lpf(np.abs(v),3); duck=1-.5*np.clip(e/.09,0,1); fade=np.minimum(1,np.minimum(t/1.,(N/SR-t)/1.8))
sil=np.ones(N)
for a in globals().get('CALLA',[]): i,j=int(M[a-1]['t0']*SR),int(M[a-1]['t1']*SR); sil[i:j]=.12
sil=lpf(sil,2) if (sil<1).any() else sil; sil[:SR]=1
bed=(amb*.050+pad*.055*sil+fx*.16*duck)*fade; sf.write(K+'/_v.wav',v,SR); sf.write(K+'/_b.wav',bed,SR)
subprocess.run(f'ffmpeg -v error -y -i {K}/_v.wav -i {K}/_b.wav -filter_complex "[0]highpass=f=65,equalizer=f=150:t=q:w=1:g=2.5,equalizer=f=3600:t=q:w=1:g=2.5,acompressor=threshold=0.12:ratio=2.6:attack=8:release=120:makeup=1.9,aecho=0.9:0.9:38:0.05[v];[1]volume=1.0[b];[v][b]amix=2:normalize=0,loudnorm=I=-15:TP=-2:LRA=9,aresample=48000,aformat=channel_layouts=stereo" {K}/mezcla.wav',shell=True,check=True); print('mezcla lista')
