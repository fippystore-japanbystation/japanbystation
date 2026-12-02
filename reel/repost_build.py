import sys, subprocess, io, json
sys.path.insert(0, '/root/jbs/studio/reel')
import cover
from PIL import Image, ImageDraw, ImageEnhance
spec = json.load(open(sys.argv[1])); slug = spec['slug']
V = spec['clip_v']; A = spec['clip_a']; W, H = 1080, 1920
work = f'/root/jbs/studio/reel/work/{slug}'; out = '/root/jbs/studio/reel/out'
subprocess.run(['mkdir', '-p', work, out])
F = cover.F; CREAM=(255,250,243); STROKE=(40,28,70); CORAL=(255,125,94)
# 1) hook card image = cover layout on the hook frame
cover.make(spec.get('hook_src', V), spec['hook_t'], spec['hook_title'], spec['place'], 'coral', '', f'{work}/hook.jpg')
# 2) travel card
b = subprocess.run(['ffmpeg','-loglevel','error','-ss',str(spec['end_t']),'-i',spec.get('travel_src', V),'-frames:v','1','-vf','scale=1080:1920','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True).stdout
im = Image.open(io.BytesIO(b)).convert('RGB'); im = ImageEnhance.Brightness(im).enhance(0.45).convert('RGBA')
d = ImageDraw.Draw(im)
def ctext(y, s, f, fill=CREAM, sw=6):
    d.text(((W-f.getlength(s))/2, y), s, font=f, fill=fill, stroke_width=sw, stroke_fill=STROKE)
y = 720
ctext(y, spec['card_title'], F(72)); y += 110
for s in spec['card_lines']:
    ctext(y, s, F(50, 'Medium'), sw=5); y += 82
y += 40
ctext(y, 'Video: ' + spec['creator'], F(42, 'Medium'), fill=(255,220,200), sw=4); y += 120
fb = F(50); s = 'Follow @japanbystation'; bw = fb.getlength(s)
d.rounded_rectangle((W/2-bw/2-40, y, W/2+bw/2+40, y+90), radius=45, fill=CORAL)
d.text((W/2-bw/2, y+12), s, font=fb, fill=CREAM)
im.convert('RGB').save(f'{work}/travel.jpg', quality=92)
# 3) segments
enc = ['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','128k','-ar','44100','-ac','2']
def still(img, dur, o):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-loop','1','-t',str(dur),'-i',img,'-f','lavfi','-t',str(dur),'-i','anullsrc=r=44100:cl=stereo',
      '-vf','scale=1080:1920,format=yuv420p,zoompan=z=\'min(zoom+0.0008,1.06)\':d=1:s=1080x1920:fps=30','-shortest']+enc+[o],check=True)
still(f'{work}/hook.jpg', spec['hook_dur'], f'{work}/s1.mp4')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',V,'-i',A,'-map','0:v','-map','1:a','-vf','scale=1080:1920,fps=30']+enc+[f'{work}/s2.mp4'],check=True)
still(f'{work}/travel.jpg', spec['travel_dur'], f'{work}/s3.mp4')
open(f'{work}/list.txt','w').write(''.join(f"file '{work}/s{i}.mp4'\n" for i in (1,2,3)))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{work}/list.txt','-c','copy','-movflags','+faststart',f'{out}/{slug}.mp4'],check=True)
subprocess.run(['cp', f'{work}/hook.jpg', f'{out}/{slug}.jpg'])
print('ok', subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{out}/{slug}.mp4'],capture_output=True,text=True).stdout)
