import subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
def ok(u): return subprocess.run(['curl','-s','-o','/dev/null','-m','15','-r','0-100','-w','%{http_code}',u],capture_output=True,text=True).stdout in('200','206')
for i in sys.argv[1:]:
    c=[f'https://videos.pexels.com/video-files/{i}/{i}-{q}_{f}fps.mp4' for f in('24','25','30','50','60') for q in('hd_2048_1080','uhd_3840_2160','uhd_4096_2160','hd_1366_720','hd_1280_720','uhd_2160_3840','uhd_2732_1440','hd_1080_2048','hd_720_1280','hd_2160_3840','uhd_2160_4096','hd_1920_1012','hd_1920_1014','uhd_2560_1350')]+[f'https://videos.pexels.com/video-files/{i}/{x}' for x in(f'{i}-hd_1920_1080_{f}fps.mp4' for f in('23','29'))]
    with T(10) as p:r=list(p.map(ok,c))
    u=next((u for u,o in zip(c,r) if o),None);print(i,u,flush=True)
    if u: subprocess.run(['curl','-s','-o',f'src/{i}.mp4',u]);subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',f'src/{i}.mp4','-frames:v','1','-vf','scale=-2:360',f'src/{i}.jpg'])
