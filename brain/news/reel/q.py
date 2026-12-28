import json,sys,subprocess
from collections import OrderedDict
p='/home/claude/jbs-news/brain/news/queue.json';q=json.load(open(p))
for a in sys.argv[1:]:
    id_,cap,f,at=a.split('|')
    q['items'].append({"id":id_,"type":"video","message":open('/home/claude/cut/cap/'+cap).read().strip(),"media":"https://raw.githubusercontent.com/fippystore-japanbystation/japanbystation/news-media/"+f,"at":at})
json.dump(q,open(p,'w'),ensure_ascii=False,indent=1)
