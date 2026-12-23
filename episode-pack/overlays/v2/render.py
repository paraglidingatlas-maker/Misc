import os
import sys,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comp import *
from functools import lru_cache
a,b,out,codec=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3],sys.argv[4]
OUT=int(os.environ.get('OUT_FPS','30'))  # set OUT_FPS=24 for a 24 fps edit; a,b are output frame numbers then
IT=items()
EMPTY=bytes(1920*1080*4)
@lru_cache(maxsize=8)
def raw(path): return np.asarray(Image.open(path).convert('RGBA')).tobytes()
@lru_cache(maxsize=4)
def blended(key):
    acc=None
    for p in key: acc=over(acc,img(p))
    return (np.clip(acc*255+0.5,0,255)).astype(np.uint8).tobytes()
args={'qtrle':['-c:v','qtrle','-pix_fmt','argb','-g','150'],'png':['-c:v','png','-pix_fmt','rgba','-pred','mixed'],'prores':['-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-qscale:v','9']}[codec]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r',str(OUT),'-i','-']+args+[out],stdin=subprocess.PIPE)
n0=int(round(a*30)) if OUT==30 else int(a); n1=int(round(b*30)) if OUT==30 else int(b)
for n in range(n0,n1):
    t=n/OUT; act=sorted(active(IT,t),key=lambda x:x['kind']=='End card')
    key=tuple(frame_of(it,t) for it in act)
    if not key: buf=EMPTY
    elif len(key)==1: buf=raw(key[0])
    else: buf=blended(key)
    enc.stdin.write(buf)
enc.stdin.close(); enc.wait()
