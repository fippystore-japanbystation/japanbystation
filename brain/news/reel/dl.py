import subprocess,itertools,sys
from concurrent.futures import ThreadPoolExecutor as T
def ok(u):
    r=subprocess.run(['curl','-s','-o','/dev/null','-m','15','-r','0-100','-w','%{http_code}',u],capture_output=True,text=True).stdout
    return r in('200','206')
def find(i):
    c=[]
    for fps in ('25','30','24','50','60'):
        for q in ('uhd_2560_1440','hd_1920_1080','hd_1080_1920','uhd_1440_2732','hd_1080_2048','uhd_1440_2560'):
            c.append(f'https://videos.pexels.com/video-files/{i}/{i}-{q}_{fps}fps.mp4')
    with T(8) as p: r=list(p.map(ok,c))
    return next((u for u,o in zip(c,r) if o),None)
for i in sys.argv[1:]:
    u=find(i); print(i,u,flush=True)
    if u: subprocess.run(['curl','-s','-o',f'src/{i}.mp4',u]); subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',f'src/{i}.mp4','-frames:v','1','-vf','scale=-2:360',f'src/{i}.jpg'])
