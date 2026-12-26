import torch,soundfile as sf,time,os,sys
from scripts import R
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2);t0=time.time()
m=Qwen3TTSModel.from_pretrained("tts/Base",device_map="cpu",dtype=torch.bfloat16)
N="美国跟中国，才刚说好休战。隔天，川普就说，要签晶片禁令。我问他有没有买，他说没有。我觉得，这张禁令，美国短期会赢，长期很可能会输。"
torch.set_grad_enabled(False)
P=m.create_voice_clone_prompt(ref_audio="wav/m_N3.wav",ref_text=N)
seed=int(os.environ.get('SEED','21'));only=sys.argv[1:]
import gc;done=0
for k,L in R.items():
    for i,t,c,sp in L:
        f=f'wav2/{k}{i}.wav'
        if os.path.exists(f) and k+i not in only: continue
        if done>=5: sys.exit(3)
        torch.manual_seed(seed);w,sr=m.generate_voice_clone(text=t,language="Chinese",voice_clone_prompt=P,max_new_tokens=200);sf.write(f,w[0],sr);print('d',k+i,round(len(w[0])/sr,1),round(time.time()-t0),flush=True);done+=1;gc.collect()
print('DONE')
