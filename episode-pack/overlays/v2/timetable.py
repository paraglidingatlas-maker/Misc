import os
W=os.environ.get('WORK','work')
import json,re,random
L=5271+4/30
runs=json.load(open(W+'/runs.json'))
def lay(a,b):
    return {k for k,x,y in runs if x<b and y>a}
def ts(s):
    p=list(map(int,s.split(':'))); return p[0]*3600+p[1]*60+p[2]
kit=open(W+'/youtube-kit.md').read()
ch=[(ts(m[1]),m[2].strip()) for m in re.finditer(r'^(\d:\d\d:\d\d) (.+)$',kit,re.M)]
ch=ch[:len(ch)//2] if len(ch)>40 else ch
srt=[]
for blk in open(W+'/final-edit-v2.srt').read().strip().split('\n\n'):
    l=blk.split('\n'); m=re.match(r'(\d+):(\d+):(\d+),(\d+)',l[1]); srt.append(int(m[1])*3600+int(m[2])*60+int(m[3])+int(m[4])/1000)
def snap(t):
    c=[s for s in srt if t-2.5<=s<=t+1.0]; return min(c,key=lambda s:abs(s-t)) if c else t
O=[]
def add(t,d,kind,where,note=''): O.append(dict(t=round(t,2),d=d,kind=kind,where=where,note=note))
NB=6
# name bars
for t,who in [(4,'H'),(72.5,'G'),(222,'G'),(405,'H'),(545,'G'),(680,'H'),(730,'G'),(845,'H'),(2660,'H'),(2780,'G')]:
    l=lay(t,t+NB); pos='bottom left (full screen)' if l=={who} else ('under '+('guest, left half' if who=='G' else 'host, right half') if l=={'S'} else 'MIXED '+str(l))
    add(t,NB,'Host name bar' if who=='H' else 'Guest name bar',pos)
for i,(t,name) in enumerate(ch[1:],start=2):
    add(100 if i==2 else snap(t),6,f'Chapter {i:02d} / {len(ch):02d}','top left',name)
for t in [81.5,298,580]: add(t,7,'Subscribe','bottom centre')
for t in [145,335]: add(t,15,'Patreon (QR)','bottom centre')
for t in [196,496]: add(t,20,'Newsletter L-bar','left + bottom (you shrink the video)')
add(L-20,20,'End card','full frame')
def free(a,b,clear):
    return all(b+clear<=o['t'] or a>=o['t']+o['d']+clear for o in O)
# later subscribes and patreons near targets
for tgt,dur,kind,clr in [(1275,15,'Patreon (QR)',3),(4800,15,'Patreon (QR)',3),(1020,7,'Subscribe',20),(1560,7,'Subscribe',20),(2400,7,'Subscribe',20),(3540,7,'Subscribe',20),(4980,7,'Subscribe',20)]:
    for dt in sorted(range(-120,121),key=abs):
        a=tgt+dt
        if kind.startswith('Patreon') and lay(a,a+dur)!={'G'}: continue
        if free(a,a+dur,max(clr,3)) and all(not(o['kind']=='Subscribe') or True for o in O):
            # subscribe needs 20 s from everything; others need 20 s from subscribes
            if kind!='Subscribe' and not all(a>=o['t']+o['d']+20 or a+dur+20<=o['t'] for o in O if o['kind']=='Subscribe'): continue
            add(a,dur,kind,'bottom centre'); break
# logos: 90 s on, >=60 s off, can overlap anything except QR overlays and end card (10 s clear)
LOGO=[]
def qr_free(a,b):
    return all(b+10<=o['t'] or a>=o['t']+o['d']+10 for o in O if o['kind'].startswith(('Patreon','Newsletter','End')))
t=30
while t<L-60:
    if qr_free(t,t+90): LOGO.append(t); t+=90+75
    else: t+=1
O.sort(key=lambda o:o['t'])
# checks
for x,y in zip(O,O[1:]):
    gap=y['t']-(x['t']+x['d'])
    need=20 if 'Subscribe' in (x['kind'],y['kind']) else 25 if 'Logo' in (x['kind'],y['kind']) else 3
    if gap<need: pass;print('GAP',x['kind'],x['t'],y['kind'],y['t'],round(gap,1))
json.dump(O,open(W+'/timetable.json','w'),indent=0)
def f(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
for o in O: print(f(o['t']),'-',f(o['t']+o['d']),'|',o['kind'],'|',o['where'],'|',o['note'],'| SFX' if o['t']<600 else '')
from collections import Counter; print(Counter(o['kind'].split(' /')[0][:7] for o in O))

print('LOGO windows:',' '.join(f(x)[2:7]+'-'+f(x+90)[2:7] for x in LOGO), len(LOGO))
json.dump(LOGO,open(W+'/logo.json','w'))
