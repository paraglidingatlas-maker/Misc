"""Per-frame layout of a Riverside-style edit: S = split screen, G = full-screen guest, H = full-screen host.
Nearest match on 64x36 thumbnails against reference frames. Set `refs` to times of clear examples of each
layout in YOUR episode before use. classify(t0, dur, fps) -> list of labels. Holds no episode material."""
import subprocess, numpy as np, json
import os
SRC=os.environ.get('EPISODE','dl/episode.mp4'); FW,FH=64,36  # EPISODE env var = the episode video
def grab(t0,d,fps=10):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-t',f'{d:.3f}','-i',SRC,'-vf',f'fps={fps},scale={FW}:{FH}',
        '-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,FH,FW,3).astype(np.float32)
refs={'S':[3488.4,1201,4709,4893,1209.5],'G':[3482,1055,4984,2849,1967,4724.5],'H':[478,4691,4791,4696]}
R=[];L=[]
for k,ts in refs.items():
    for t in ts: R.append(grab(t,0.1)[0]); L.append(k)
R=np.array(R)
def classify(t0,d,fps=10):
    fr=grab(t0,d,fps)
    out=[]
    for f in fr:
        dists=np.abs(R-f).mean(axis=(1,2,3)); out.append(L[int(np.argmin(dists))])
    return out
if __name__=='__main__':
    def tc(v):
        h,m,s,f=map(int,v.split(':'));return h*3600+m*60+s+f/25
    res={}
    for l in open('clips.txt'):
        n,a,b=l.split(); A,B=tc(a)-1,tc(b)+1
        c=classify(A,B-A); res[n]={'t0':A,'fps':10,'lab':''.join(c)}
        print(n, ''.join(c))
    json.dump(res,open('work/layout.json','w'))
