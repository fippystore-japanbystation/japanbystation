import torch,soundfile as sf,time,os
from script import S
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2);t0=time.time();os.makedirs('wav2',exist_ok=True)
m=Qwen3TTSModel.from_pretrained("tts/Base",device_map="cpu",dtype=torch.bfloat16)
N="美国跟中国，才刚说好休战。隔天，川普就说，要签晶片禁令。我问他有没有买，他说没有。我觉得，这张禁令，美国短期会赢，长期很可能会输。"
p=m.create_voice_clone_prompt(ref_audio="wav/m_N3.wav",ref_text=N)
import sys;only=sys.argv[1:]
for i,sp,t,c in S:
    if sp!='n' or (os.path.exists(f'wav2/{i}.wav') and i not in only): continue
    torch.manual_seed(7+(len(only)*31));w,sr=m.generate_voice_clone(text=t,language="Chinese",voice_clone_prompt=p);sf.write(f'wav2/{i}.wav',w[0],sr);print('d',i,round(len(w[0])/sr,1),round(time.time()-t0),flush=True)
