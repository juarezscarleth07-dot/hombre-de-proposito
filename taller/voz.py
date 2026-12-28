import os,sherpa_onnx as so,numpy as np,soundfile as sf,json,sys
from scipy.signal import resample_poly,butter,sosfilt
D=os.environ.get('DL','/home/claude/dl')+'/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
import os
g=lambda k:[D+f for f in os.listdir(D) if k in f][0]
m=so.OfflineTtsSupertonicModelConfig(g('duration_predictor'),g('text_encoder'),g('vector_estimator'),g('vocoder'),g('tts.json'),g('unicode_indexer'),g('voice'))
c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2))
tts=so.OfflineTts(c)
S=[l.rstrip('\n') for l in open(sys.argv[2]+'/guion.txt') if l.strip()]
SR=48000; out=[np.zeros(int(.12*SR))]; pos=len(out[0]); meta=[]
speed=float(sys.argv[1])
for i,l in enumerate(S):
    a=pos; sents=[]
    for q in l.split('|'):
        q=q.strip()
        gc=so.GenerationConfig(); gc.sid=5; gc.speed=speed; gc.num_steps=16; gc.extra={'lang':'es'}
        r=tts.generate(q,gc); x=np.array(r.samples,dtype=float)
        x=resample_poly(x,SR,r.sample_rate) if r.sample_rate!=SR else x
        e=np.convolve(np.abs(x),np.ones(480)/480,'same'); k=np.where(e>.006)[0]
        x=x[max(0,k[0]-1200):k[-1]+2600]; n=600; x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
        x*=.09/np.sqrt(np.mean(x[np.abs(x)>.01]**2))
        sents.append([q,pos/SR,(pos+len(x))/SR]); out.append(x); pos+=len(x)
        gap=int(.17*SR); out.append(np.zeros(gap)); pos+=gap
    ex=int((.16 if i<len(S)-1 else 1.1)*SR); out.append(np.zeros(ex)); pos+=ex
    meta.append(dict(start=0 if i==0 else a/SR-.1,sents=sents))
y=np.concatenate(out)
for i,mm in enumerate(meta): mm['end']=meta[i+1]['start'] if i<len(meta)-1 else len(y)/SR
sf.write(sys.argv[2]+'/voz_raw.wav',y,SR); json.dump(meta,open(sys.argv[2]+'/meta.json','w'),ensure_ascii=False)
print(len(y)/SR,[round(m['end']-m['start'],1) for m in meta])
