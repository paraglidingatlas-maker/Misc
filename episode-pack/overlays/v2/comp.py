import os
import json,os,numpy as np
from PIL import Image
from functools import lru_cache
B=os.environ.get('WORK','work')+'/'
OV=B+'ov/'
FPS=30
def items():
    O=json.load(open(B+'timetable.json')); L=json.load(open(B+'logo.json'))
    out=[]
    for o in O:
        k=o['kind']
        if k.startswith('Chapter'): src=('seq','f_ch'+k.split()[1]); fx='chapter'
        elif k=='Guest name bar': src=('seq','f_guest'); fx='namebar'
        elif k=='Host name bar': src=('seq','f_host_full' if 'full' in o['where'] else 'f_host_split'); fx='namebar'
        elif k=='Subscribe': src=('seq','f_sub'); fx='subscribe'
        elif k.startswith('Patreon'): src=('seq','f_patreon'); fx='patreon'
        elif k.startswith('Newsletter'): src=('seq','f_newsletter'); fx='newsletter'
        elif k=='End card': src=('seq','f_end'); fx=None
        else: continue
        out.append(dict(t=o['t'],d=o['d'],src=src,fx=fx,kind=k))
    for t in L: out.append(dict(t=t,d=90,src=('logo',None),fx='logo',kind='Logo'))
    return sorted(out,key=lambda x:x['t'])
@lru_cache(maxsize=8)
def img(path):
    a=np.asarray(Image.open(path).convert('RGBA'),dtype=np.float32)/255.0
    return a
def seqlen(d): return len(os.listdir(OV+d))
def frame_of(it,t):
    i=int(round((t-it['t'])*FPS))
    if it['src'][0]=='logo':
        n=int(round(it['d']*FPS))
        if i<30: return OV+f'f_logo/in{i:03d}.png'
        if i>=n-18: return OV+f'f_logo/out{min(17,i-(n-18)):03d}.png'
        return OV+'f_logo/hold.png'
    d=it['src'][1]; n=seqlen(d); i=min(i,n-1)
    return OV+f'{d}/{i:04d}.png'
def active(IT,t): return [it for it in IT if it['t']<=t<it['t']+it['d']]
def over(dst,src):  # premultiplied-free 'over' for RGBA float, dst may be None
    if dst is None: return src.copy()
    a=src[...,3:4]; outa=a+dst[...,3:4]*(1-a)
    rgb=(src[...,:3]*a+dst[...,:3]*dst[...,3:4]*(1-a))/np.maximum(outa,1e-6)
    return np.concatenate([rgb,outa],-1)
def compose(IT,t):
    acc=None
    for it in sorted(active(IT,t),key=lambda x:x['kind']=='End card'):
        acc=over(acc,img(frame_of(it,t)))
    return acc
SFX={ # (file, offset from overlay start, dB under speech[, max length s]); all x0.65 volume in place()
 'namebar':[('es_low_short.mp3',0.15,6),('es_low_short.mp3','end-0.3',10)],
 'chapter':[('whoosh_cin.mp3',0.25,6),('impact_boom05.mp3',0.30,6),('swish27.mp3','end-0.3',10)],
 'subscribe':[('click.wav',1.68,8),('click.wav',2.56,8),('click.wav',3.44,8)],
 'patreon':[('whoosh_heavy.mp3',0.35,5,1.6),('impact_boom05.mp3',1.15,5),('swish27.mp3','end-0.5',10)],
 'newsletter':[('whoosh_heavy.mp3',0.3,5,1.6),('epic_hit16.wav',0.95,6),('swish27.mp3','end-0.5',10)],
 'logo':[('whoosh_cin5.mp3',0.15,6),('epic_hit16.wav',0.55,5),('impact_boom05.mp3',0.56,8),('swish27.mp3','end-0.35',10)],
}
def cues(IT,limit=600):
    C=[]
    for it in IT:
        for cue in (SFX.get(it['fx'],[]) if it['fx'] else []):
            f,off,db=cue[:3]; ml=cue[3] if len(cue)>3 else None
            at=it['t']+(it['d']+float(off[3:]) if isinstance(off,str) else off)
            if at<limit: C.append((f,at,db,ml))
    return C
