"""Animated hero GIFs: the wing and pilot drift and sway gently over the giant word, looping seamlessly.
Inputs (from compose.js and the layer step): img/<id>-bg.png (clean plate + shade + word), img/<id>-cut.png (wing+pilot RGBA).
Output: ../img/<id>-big.gif at 600 px wide."""
import math,sys,numpy as np
from PIL import Image
N,MS,W=36,100,600          # frames, ms per frame (3.6 s loop), output width
CFG={'tap':dict(dy=9,dx=5,rot=1.1),'ind':dict(dy=9,dx=-5,rot=-1.1)}
dith=Image.Dither.FLOYDSTEINBERG if 'fs' in sys.argv else Image.Dither.NONE
for n,c in CFG.items():
    bg=Image.open(f'img/{n}-bg.png').convert('RGB');layer=Image.open(f'img/{n}-cut.png').convert('RGBA')
    a=np.array(layer)[...,3];ys,xs=np.nonzero(a>20);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2
    H=round(bg.height*W/bg.width);frames=[]
    for i in range(N):
        t=2*math.pi*i/N
        dx=c['dx']*math.sin(t+1.2);dy=c['dy']*math.sin(t);r=c['rot']*math.sin(t+0.6)
        L=layer.rotate(r,resample=Image.BICUBIC,center=(cx,cy),translate=(dx,dy))
        f=bg.copy();f.paste(L,(0,0),L);frames.append(f.resize((W,H),Image.LANCZOS))
    # palette weighted towards the wing, pilot and orange caption, so small coloured areas keep their colours
    k=W/bg.width;box=tuple(int(v*k) for v in (xs.min()-20,ys.min()-20,xs.max()+20,ys.max()+20))
    wing=frames[0].crop(box);cap=frames[0].crop((0,H-70,W//2,H))
    m=Image.new('RGB',(W,H+wing.height*8+cap.height*2))
    m.paste(frames[0],(0,0))
    for j in range(8): m.paste(wing,(0,H+j*wing.height))
    for j in range(2): m.paste(cap,(0,H+8*wing.height+j*cap.height))
    pal=m.quantize(colors=256,method=Image.Quantize.MEDIANCUT,kmeans=3)
    q=[f.quantize(palette=pal,dither=dith) for f in frames]
    q[0].save(f'../img/{n}-big.gif',save_all=True,append_images=q[1:],duration=MS,loop=0,optimize=True,disposal=1)
    import os;print(n,os.path.getsize(f'../img/{n}-big.gif')//1024,'KB')
