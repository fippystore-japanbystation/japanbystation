import torch,soundfile as sf,time
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2);t0=time.time()
m=Qwen3TTSModel.from_pretrained("tts/VD",device_map="cpu",dtype=torch.bfloat16)
N="美国跟中国，才刚说好休战。隔天，川普就说，要签晶片禁令。我问他有没有买，他说没有。我觉得，这张禁令，美国短期会赢，长期很可能会输。"
O="这一定是套好的啦！先吓你，再骗你去买！"
J=[('N1',N,"二十五岁左右的年轻男生，说标准普通话，发音标准清晰，短视频新闻解说的声音，清亮有精神，语气自然有起伏，节奏明快",1),
('N2',N,"三十岁左右的男生，说标准普通话，中性口音，不带北京腔，没有儿化音，短视频财经解说的声音，沉稳有磁性，像在讲故事，节奏明快",1),
('N3',N,"年轻男生，说标准普通话，咬字轻松柔和，没有儿化音，像跟朋友聊天一样讲新闻，自然亲切，节奏明快",1),
('O1',O,"七十岁的老爷爷，说普通话，声音苍老、低沉沙哑，很有自信，激动地跟邻居爆料",1),
('O2',O,"六十五岁的大叔，说普通话，声音低沉、有点沙哑，笃定又带点神秘地讲八卦",1),
('N1b',N,"二十五岁左右的年轻男生，说标准普通话，发音标准清晰，短视频新闻解说的声音，清亮有精神，语气自然有起伏，节奏明快",5)]
for n,t,d,s in J:
    torch.manual_seed(s);w,sr=m.generate_voice_design(text=t,language="Chinese",instruct=d);sf.write(f'wav/m_{n}.wav',w[0],sr);print('m_'+n,round(len(w[0])/sr,1),round(time.time()-t0),flush=True)
