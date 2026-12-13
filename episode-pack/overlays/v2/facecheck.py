import os
import sys,subprocess,numpy as np,cv2,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comp import *
EP=B+'ep.mp4'; IT=items()
det=cv2.FaceDetectorYN.create(os.environ.get('YUNET','yunet.onnx'),'',(960,540),0.7)
def grab(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',EP,'-frames:v','1','-vf','scale=960:540','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(540,960,3)
bad=[]
for it in IT:
    if it['kind'] in ('End card',) or it['fx']=='newsletter': continue
    step=1.0 if it['fx']=='logo' else 1/3
    t=it['t']+0.8
    while t<it['t']+it['d']-0.3:
        g=grab(t); f=det.detect(g)[1]; faces=[] if f is None else [tuple(int(v) for v in r[:4]) for r in f]
        a=np.asarray(Image.open(frame_of(it,t)))[::2,::2,3]
        for (x,y,w,h) in faces:
            # face box grown a bit (forehead/chin)
            y0=max(0,y-h//5); y1=min(540,y+h+h//6)
            cov=(a[y0:y1,max(0,x):x+w]>40).mean()
            if cov>0.02: bad.append((it['kind'],round(it['t'],1),round(t,1),round(float(cov),3)))
        t+=step
json.dump(bad,open(B+'out/facecheck.json','w'))
from collections import defaultdict
d=defaultdict(list)
for k,t0,t,c in bad: d[(k,t0)].append((t,c))
for k,v in d.items(): print(k,len(v),'hits, max',max(c for _,c in v),'at',v[0][0])
print('items with hits:',len(d))
