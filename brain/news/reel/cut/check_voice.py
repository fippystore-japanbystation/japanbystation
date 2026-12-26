import sherpa_onnx,glob,numpy as np,librosa,sys,re
D=glob.glob('tts/sherpa-onnx-sense*')[0];A=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D+'/model.onnx',tokens=D+'/tokens.txt',language='auto',use_itn=False)
Z=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D+'/model.onnx',tokens=D+'/tokens.txt',language='zh',use_itn=False)
for f in sys.argv[1:]:
    x,sr=librosa.load(f,sr=16000);o=[]
    for M in(A,Z):
        q=M.create_stream();q.accept_waveform(sr,x);M.decode_stream(q);o.append(q.result)
    n=len(x)//3;L=[]
    for k in range(3):
        q=A.create_stream();q.accept_waveform(sr,x[k*n:(k+1)*n]);A.decode_stream(q);L.append(q.result.lang)
    p=librosa.yin(x,fmin=60,fmax=400,sr=sr);e=librosa.feature.rms(y=x,hop_length=512)[0];k=min(len(p),len(e));m=e[:k]>e.max()*.15
    print('>>',f.split('/')[-1],round(len(x)/sr,1),'lang',o[0].lang,L,'f0',int(np.median(p[:k][m])),'粤字',re.findall('[冇嘅佢唔咁係系噶哋]',o[0].text+o[1].text),o[1].text)
