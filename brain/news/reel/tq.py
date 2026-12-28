# tq.py "of-item-id|cover file name in brain/img2|at"
import json,sys
p='/home/claude/jbs-news/brain/news/queue.json';q=json.load(open(p))
for a in sys.argv[1:]:
    of,f,at=a.split('|');q['items'].append({"id":"cover-"+of,"type":"thumb","of":of,"media":"https://raw.githubusercontent.com/fippystore-japanbystation/japanbystation/studio/brain/img2/"+f,"at":at})
json.dump(q,open(p,'w'),ensure_ascii=False,indent=1)
