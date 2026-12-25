import soundfile as sf,numpy as np,subprocess,json,re,sherpa_onnx,glob
from script import S
from opencc import OpenCC
t2s=OpenCC('t2s')
D=glob.glob('tts/sherpa-onnx-sense*')[0]
A=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D+'/model.onnx',tokens=D+'/tokens.txt',language='zh',use_itn=False)
def asr(x,sr):
    s=A.create_stream();s.accept_waveform(sr,x.astype(np.float32));A.decode_stream(s);return s.result.tokens,s.result.timestamps
def tight(x,sr,mx):
    h=int(sr*.01);e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);q=e<(max(.012,e.max()*.03) if mx<.3 else e.max()*.008)
    on=np.where(~q)[0];a,b=max(0,on[0]-(3 if mx<.3 else 8)),min(len(q),on[-1]+9);keep=[];run=0
    for i in range(a,b):
        run=run+1 if q[i] else 0
        keep.append(run<=mx*100)
    k=np.repeat(np.array(keep),h);y=x[a*h:a*h+len(k)][:len(k)];k=k[:len(y)]
    # crossfade at joins
    out=[];segs=np.split(np.arange(len(y)),np.where(np.diff(k.astype(int))!=0)[0]+1)
    for s in segs:
        if k[s[0]]:
            z=y[s].copy();n=min(120,len(z)//2);z[:n]*=np.linspace(0,1,n);z[-n:]*=np.linspace(1,0,n);out.append(z)
    return np.concatenate(out)
nums={'0':'零','1':'一','2':'二','3':'三'}
def norm(s): return re.sub(r'[^\u4e00-\u9fffA-Za-z]','',t2s.convert(s).replace('著','着')).lower()
from difflib import SequenceMatcher
SP={'兩年前的 12 月':'两年前的十二月','接近 12,900 美元':'接近一万两千九百美元','12 月 24 號 星期四':'十二月二十四号星期四','只剩 5,700 左右':'只剩五千七百左右','平均貴了 15%':'平均贵了百分之十五','每賣 100 塊':'每卖一百块','留下將近 43 塊':'留下将近四十三块','只有 32 塊':'只有三十二块','20 塊美金左右':'二十块美金左右','可以買 250 顆巧克力':'可以买两百五十颗巧克力','只剩 135 顆':'只剩一百三十五颗'}
SR=24000;t=0.08;seg=[];mix=[]
GAP={'01':.2,'03':.22,'04':.2,'05':.25,'06':.3,'07':.25,'08':.3,'09':.25,'10':.25,'11':.3,'12':.3,'13':.55}
for (i,sp,tx,cap) in S:
    src=f'wav2/{i}.wav'
    x,sr=sf.read(src);x=x*.1/np.sqrt(np.mean(x[np.abs(x)>np.abs(x).max()*.05]**2));x=np.tanh(x*1.0);y=tight(x,sr,.26 if sp=='n' else .38);sf.write('/tmp/a.wav',y,sr)
    tempo=1.05 if sp=='n' else 1.12
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.wav','-af',f'atempo={tempo}','-ar',str(SR),f'wav2/f{i}.wav'],check=True)
    y,_=sf.read(f'wav2/f{i}.wav');tk,ts=asr(y,SR)
    hyp='';tm=[]
    for a,b in zip(tk,ts):
        for ch in norm(a): hyp+=ch;tm.append(b)
    ref=norm(tx);m=SequenceMatcher(None,ref,hyp,autojunk=False);print(i,round(len(y)/SR,2),round(m.ratio(),3));
    if ref!=hyp: print('   R',ref,'\n   H',hyp)
    pos=np.full(len(ref),np.nan)
    for bl in m.get_matching_blocks():
        for k in range(bl.size): pos[bl.a+k]=tm[bl.b+k]
    idx=np.arange(len(ref));ok=~np.isnan(pos);pos=np.interp(idx,idx[ok],pos[ok])
    # caption starts: walk through ref using spoken pieces
    starts=[];p=0
    for c_ in cap:
        n=norm(SP.get(c_,c_));q=ref.find(n,p);assert q>=0,(c_,n,ref[p:]);starts.append(q);p=q+max(len(n),1)
    cs=[round(float(t+pos[q]),3) for q in starts]
    seg.append(dict(id=i,s=round(t,3),e=round(t+len(y)/SR,3),cap=cs,txt=cap));mix.append((t,y));t+=len(y)/SR+GAP.get(i,.14)
end=t+1.5
json.dump(dict(seg=seg,end=round(end,2)),open('timing0.json','w'),ensure_ascii=False)
v=np.zeros(int((end+.1)*SR));
for a,y in mix: n=int(a*SR);v[n:n+len(y)]+=y
sf.write('voice.wav',v,SR);print('end',end)
for s in seg: print(s['id'],s['s'],s['e'],[f"{a:.2f}{b[:4]}" for a,b in zip(s['cap'],s['txt'])])
