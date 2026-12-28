# tq.py "of-item-id|cover file name in brain/img2|at"  (4th field = other id prefix, to replace a cover that was already set)
import json,sys
p='/home/claude/jbs-news/brain/news/queue.json';q=json.load(open(p))
for a in sys.argv[1:]:
    of,f,at,*pre=a.split('|');q['items'].append({"id":(pre[0] if pre else "cover-")+of,"type":"thumb","of":of,"media":"https://raw.githubusercontent.com/fippystore-japanbystation/japanbystation/studio/brain/img2/"+f,"at":at})
json.dump(q,open(p,'w'),ensure_ascii=False,indent=1)
