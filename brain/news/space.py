"""Spacing for text posts (Ling, 26 Dec 16:50): one idea = one paragraph, blank line between. Usage: python3 space.py in.txt > out.txt
Changes only line breaks, never words. Always read the result once: keep what belongs together together."""
import re,sys
def sents(l):
    out=[];b='';d=0
    for i,ch in enumerate(l):
        b+=ch
        if ch=='「':d+=1
        if ch=='」':d-=1
        if ch in '。？！' and d==0 and (i+1==len(l) or l[i+1] not in '」）'): out.append(b.strip());b=''
    if b.strip(): out.append(b.strip())
    return out
KEEP=re.compile(r'^(A |B |- |誰賺|誰賠|那誰|這次誰|這一次誰|#)')
def space(t):
    L=t.strip().split('\n');out=[L[0]+'\n'+L[1]]
    for g in re.split(r'\n\s*\n','\n'.join(L[2:]).strip()):
        ls=g.split('\n')
        if g.startswith(('= ','【')) and len(ls)==1: out.append(g);continue
        u=[]
        for l in ls:
            if KEEP.match(l): u.append((l,1));continue
            s=sents(l) if len(l)>34 else [l]
            for x in s: u.append((x,0))
        cur=[]
        for x,k in u:
            if cur and ((k and cur[-1][1]) or (not k and not cur[-1][1] and len(cur)==1 and len(x)<=15 and len(cur[-1][0])<=15)): cur.append((x,k))
            else:
                if cur: out.append('\n'.join(a for a,_ in cur))
                cur=[(x,k)]
        out.append('\n'.join(a for a,_ in cur))
    return '\n\n'.join(out)+'\n'
if __name__=='__main__': sys.stdout.write(space(open(sys.argv[1]).read()))
