import torch,time,os,gc,soundfile as sf
from script import S
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2); torch.manual_seed(7)
os.makedirs('wav',exist_ok=True)
m=Qwen3TTSModel.from_pretrained("tts/Qwen3-TTS-12Hz-1.7B-CustomVoice",device_map="cpu",dtype=torch.bfloat16)
I="像跟朋友聊天一样讲一件刚发生的事，口气自然直接，有起伏，关键的字加重，语速偏快，不要像播报新闻"
for i,sp,t,c in S:
    if sp!="n" or os.path.exists(f'wav/{i}.wav'): continue
    w,sr=m.generate_custom_voice(text=t,language="Chinese",speaker="uncle_fu",instruct=I)
    sf.write(f'wav/{i}.wav',w[0],sr); print(i,round(len(w[0])/sr,2),flush=True)
del m; gc.collect()
from huggingface_hub import snapshot_download
snapshot_download("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",local_dir="tts/VD")
m=Qwen3TTSModel.from_pretrained("tts/VD",device_map="cpu",dtype=torch.bfloat16)
for k in (1,2):
    torch.manual_seed(k)
    w,sr=m.generate_voice_design(text=S[4][2],language="Chinese",instruct="五十多岁的台湾大叔，台湾腔，嗓门大，激动又笃定，像在巷口跟邻居讲八卦，语速快，声音略沙哑")
    sf.write(f'wav/05_{k}.wav',w[0],sr); print('05',k,len(w[0])/sr,flush=True)
print('DONE')
