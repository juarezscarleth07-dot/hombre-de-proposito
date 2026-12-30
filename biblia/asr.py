# Uso: python3 asr.py CARPETA   transcribe la voz escena por escena, para comparar con el guion
import sherpa_onnx as s,glob,soundfile as sf,sys,os,json,numpy as np
from scipy.signal import resample_poly
D=glob.glob(os.environ.get('DL','/home/claude/dl')+'/sherpa-onnx-whisper-small/')[0]
r=s.OfflineRecognizer.from_whisper(encoder=D+'small-encoder.int8.onnx',decoder=D+'small-decoder.int8.onnx',tokens=D+'small-tokens.txt',language='es',num_threads=os.cpu_count())
f=sys.argv[2] if len(sys.argv)>2 else sys.argv[1]+'/voz.wav'
x,sr=sf.read(f,dtype='float32'); x=x if x.ndim==1 else x.mean(1); x=resample_poly(x,160,sr//100).astype('float32')
for i,m in enumerate(json.load(open(sys.argv[1]+'/meta.json'))):
  st=r.create_stream(); y=x[int(m['ph'][0][1]*16000)-1600 if i else 0:int(m['t1']*16000)]; st.accept_waveform(16000,np.concatenate([np.zeros(4000,'f4'),y,np.zeros(8000,'f4')])); r.decode_stream(st); print(i+1,st.result.text.strip())
