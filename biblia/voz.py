# Uso: python3 voz.py CARPETA [ritmo=0.85]   lee CARPETA/guion.txt -> CARPETA/voz.wav y meta.json
import sherpa_onnx as s, numpy as np, soundfile as sf, json, glob, os, sys
K=sys.argv[1]; SP=float(sys.argv[2]) if len(sys.argv)>2 else .85
D=glob.glob(os.environ.get('DL','/home/claude/dl')+'/sherpa-onnx-supertonic-3*/')[0]
T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',D+'voice.bin'),num_threads=os.cpu_count())))
L=[[p.strip() for p in l.split('|')] for l in open(K+'/guion.txt') if l.strip()]
SR=44100; out=[np.zeros(int(.35*SR))]; n=len(out[0]); meta=[]; t0=0.
def add(x):
  global n; out.append(x); n+=len(x)
for i,l in enumerate(L):
  ph=[]
  for j,p in enumerate(l):
    best=None
    g=s.GenerationConfig(); g.sid=5; g.speed=SP; g.num_steps=16; g.extra={"lang":"es"}
    a=T.generate(p,g); x=np.array(a.samples,dtype=np.float32); sr=a.sample_rate; q=np.where(np.abs(x)>.007)[0]
    x=x[max(0,q[0]-int(.03*sr)):q[-1]+int(.10*sr)]; k=int(.012*sr); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k)
    if sr!=SR:
      from scipy.signal import resample_poly; x=resample_poly(x,SR,sr)
    ph.append([p,n/SR,len(x)/SR]); add(x); add(np.zeros(int((.36 if j<len(l)-1 else .92)*SR)))
  end=n/SR-.40; meta.append(dict(t0=round(t0*30)/30,ph=ph)); t0=end
add(np.zeros(int(2.2*SR))); tot=n/SR
for i,m in enumerate(meta): m['t1']=meta[i+1]['t0'] if i<len(meta)-1 else round(tot*30)/30
json.dump(meta,open(K+'/meta.json','w'),ensure_ascii=False); v=np.concatenate(out); sf.write(K+'/voz.wav',v/np.abs(v).max()*.9,SR)
print(f'DURACION {tot:.1f} s = {int(tot//60)}:{int(tot%60):02d}  escenas {len(meta)}')
