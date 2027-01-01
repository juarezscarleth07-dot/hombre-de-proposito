# Uso: python3 voz.py capNN [velocidad=1.0]  guion.txt: una linea = un plano; ' | ' separa frases -> a/*.wav, lines.json
import sherpa_onnx as s,numpy as np,soundfile as sf,json,glob,os,sys
K=sys.argv[1]; V=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
D=next(iter(glob.glob(os.environ.get('DL','/home/claude/dl')+'/sherpa-onnx-supertonic*/')+glob.glob('/home/claude/tts/sherpa*/')))
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',D+'voice.bin'),num_threads=2)))
os.makedirs(K+'/a',exist_ok=True); [os.remove(f) for f in glob.glob(K+'/a/*.wav')]; out=[]
for i,l in enumerate([l.strip() for l in open(K+'/guion.txt') if l.strip()]):
  r=[]
  for j,p in enumerate(l.split(' | ')):
    g=s.GenerationConfig(); g.sid=5; g.speed=V; g.num_steps=16; g.extra={"lang":"es"}; a=t.generate(p,g); x=np.array(a.samples,dtype=np.float32); sr=a.sample_rate
    q=np.where(np.abs(x)>.012)[0]; x=x[max(0,q[0]-int(.03*sr)):q[-1]+int(.07*sr)]; n=int(.012*sr); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); sf.write(f'{K}/a/{i:02d}_{j}.wav',x,sr); r.append((p,len(x)/sr))
  out.append(r)
json.dump(out,open(K+'/lines.json','w'),ensure_ascii=False); print('voz',round(sum(d for r in out for _,d in r),1),'s en',len(out),'planos')
