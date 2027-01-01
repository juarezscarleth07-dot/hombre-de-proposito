# Uso: python3 asr.py archivo.wav|mp4 ... -> transcribe (trozos de 20 s)
import sherpa_onnx as s,glob,soundfile as sf,sys,os,subprocess
D=next(iter(glob.glob(os.environ.get('DL','/home/claude/dl')+'/sherpa-onnx-whisper-small*/')+glob.glob('/home/claude/tts/w/*/')))
r=s.OfflineRecognizer.from_whisper(encoder=D+'small-encoder.int8.onnx',decoder=D+'small-decoder.int8.onnx',tokens=D+'small-tokens.txt',language='es',num_threads=2)
for f in sys.argv[1:]:
  subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','/tmp/asr.wav'],check=True); x,sr=sf.read('/tmp/asr.wav',dtype='float32'); o=[]
  for k in range(0,len(x),20*sr): st=r.create_stream(); st.accept_waveform(sr,x[k:k+20*sr]); r.decode_stream(st); o.append(st.result.text.strip())
  print(f,'|'.join(o))
