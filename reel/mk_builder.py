import json,sys,os,re,subprocess,urllib.parse
ST='/home/claude/jbs-studio'
def meta(g):
    s=open(f'{ST}/site/guides/{g}.html').read(); i=s.index('{'); return json.JSONDecoder().raw_decode(s[i:])[0]
def big(u):
    return [re.sub(r'/(\d+)px-',f'/{w}px-',u) for w in (1920,1280,960,500)] if '/thumb/' in u else [u]
def fetch(urls,out):
    if os.path.exists(out) and os.path.getsize(out)>20000: return True
    import time
    for u in urls:
        time.sleep(6)
        r=subprocess.run(['curl','-sL','-A','Mozilla/5.0 (JbS reel builder)','-o',out,'-w','%{http_code}',u],capture_output=True,text=True)
        if r.stdout.strip()=='200' and os.path.getsize(out)>15000: return True
    return False
def pex(pid,out): return fetch([f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?w=2400'],out)
def build(cfg):
    m=meta(cfg['guide']); P={p['name']:p for p in m.get('picks',[])}; air=f'{ST}/reel/air/'; pre=cfg['pre']; credits=[]
    def pick_photos(name,n,off=0):
        p=P[name]; fs=[]
        for k,ph in list(enumerate(p.get('photos',[])))[off:off+n]:
            import hashlib; f=f'{pre}_{hashlib.md5(ph["src"].encode()).hexdigest()[:8]}.jpg'
            if fetch(big(ph['src']),air+f): fs.append([f]); credits.append(ph['credit'].replace(' via Wikimedia Commons','')+f" ({ph['licence']})" if 'wikimedia' in ph['src'] else None)
        return fs
    scenes=[]
    for sc in cfg['scenes']:
        clips=[]
        for x in sc['photos']:
            if isinstance(x,int) and x<0:
                from PIL import Image
                src=f'{pre}_px{-x}.jpg'; pex(-x,air+src); f=f'{pre}_px{-x}_c.jpg'
                im=Image.open(air+src).convert('RGB'); w,h=im.size; im.crop((int(w*.2),int(h*.1),int(w*.8),int(h*.9))).save(air+f,quality=92); clips.append([f])
            elif isinstance(x,int):
                f=f'{pre}_px{x}.jpg'
                if pex(x,air+f): clips.append([f])
            elif isinstance(x,str) and x.startswith('EXIT:'):
                import shutil; f=f'{pre}_exit.jpg'; shutil.copy(f'{ST}/live/exitcards/{x[5:]}.jpg',air+f); clips.append([f])
            elif isinstance(x,str):
                import hashlib; f=f'{pre}_u{hashlib.md5(x.encode()).hexdigest()[:8]}.jpg'
                if fetch(big(x.split('|')[0]),air+f): clips.append([f]); credits.append(x.split('|')[1] if '|' in x else None)
            else:
                clips+=pick_photos(*x)
        d={'id':sc['id'],'clips':clips,'clauses':sc['clauses']}
        if 'card' in sc: d['card']=sc['card']
        scenes.append(d)
    credits=[c for c in dict.fromkeys(credits) if c]
    cap=cfg['caption']
    if credits: cap=cap.replace('{CREDITS}','📷 '+', '.join(credits)+', via Wikimedia Commons')
    else: cap=cap.replace('{CREDITS}\n','')
    spec={'clipdir':'air/','outdir':'out/','slug':cfg['slug'],'keyword':m['keyword'],'guide':cfg['guide'],'music':cfg['music'],'kbyg':True,'pace':{'scene_gap':0.3,'sentence_gap':0.08},'speed':1.1,'sharp_fit':True,'stack':False,'readable_v':1,
          'emph':cfg['emph'],'pronounce':cfg['pronounce'],'promise':cfg['promise'],'hook_type':cfg['hook_type'],'opening_type':'a surprising number',
          'series':cfg.get('series'),'hook':{'tag':cfg['tag'],'lines':cfg['hook_lines']},'cover':{'title':'|'.join(cfg['hook_lines']),'category':cfg.get('cover_cat',cfg['tag']),'color':'coral','clip':scenes[0]['clips'][0][0],'t':0},
          'scenes':scenes,'caption':cap}
    json.dump(spec,open(f"{ST}/reel/specs/{cfg['slug']}.json",'w'),ensure_ascii=False,indent=1)
    for s in scenes: print(s['id'],len(s['clips']),[c[0] for c in s['clips']])
if __name__=='__main__': build(json.load(open(sys.argv[1])))
