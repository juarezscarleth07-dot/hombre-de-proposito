import os,sherpa_onnx as so,soundfile as sf,json,sys
D=os.environ.get('DL','/home/claude/dl')+'/sherpa-onnx-whisper-small/'
r=so.OfflineRecognizer.from_whisper(D+'small-encoder.int8.onnx',D+'small-decoder.int8.onnx',D+'small-tokens.txt',language='es',num_threads=2)
x,sr=sf.read(sys.argv[1]+'/'+(sys.argv[2] if len(sys.argv)>2 else 'voz_raw')+'.wav')
for m in json.load(open(sys.argv[1]+'/meta.json')):
    s=r.create_stream(); s.accept_waveform(sr,x[int(m['start']*sr):int(m['end']*sr)].astype('float32')); r.decode_stream(s); print(round(m['start'],1),s.result.text)
