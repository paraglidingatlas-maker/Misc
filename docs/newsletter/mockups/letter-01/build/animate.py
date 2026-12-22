"""Animated hero GIFs with a slow parallax glide (owner, 7 Dec 2026: no bobbing).
Three layers: the ground (img/<id>-clean.jpg, wing painted out) drifts back with a slow zoom; the shade, giant word and
caption (img/<id>-over.png) stay still; the wing and pilot (img/<id>-cut.png) creep forward.
The loop is seamless: the motion runs for LOOP+FADE seconds and its tail is dissolved into its start.
Run from this folder after `node compose.js`. Writes ../img/<id>-big.gif (compressed with gifsicle if installed)
and ../img/<id>-big.jpg (sharp 1200 px still, the first frame)."""
import os,shutil,subprocess,numpy as np
from PIL import Image
FPS,LOOP,FADE,W=6,6.0,1.5,600
# per hero: ground drift (px at 1200 wide, negative = left), ground zoom over the run, wing drift (dx,dy)
CFG={'tap':dict(g=(-34,6),zoom=0.035,w=(26,-8)),
     'ind':dict(g=(34,4),zoom=0.035,w=(-26,-6))}  # the India wing faces left (owner, 7 Dec 2026: it was sliding backwards)
def ease(t): return t  # linear: a glide, not a swing
for n,c in CFG.items():
    over=Image.open(f'img/{n}-over.png').convert('RGBA');Wb,Hb=over.size
    ground=Image.open(f'img/{n}-clean.jpg').convert('RGB')
    wing=Image.open(f'img/{n}-cut.png').convert('RGBA')
    still=Image.open(f'img/{n}-big.png').convert('RGB');still.save(f'../img/{n}-big.jpg',quality=88)
    span=LOOP+FADE;base_zoom=1.06   # start zoomed in a little so the drifting ground never shows an edge
    def frame(t):
        u=ease(t/span)
        z=base_zoom+c['zoom']*u;gx,gy=c['g'][0]*u,c['g'][1]*u
        # ground: scale about centre, then shift
        gw,gh=int(Wb*z),int(Hb*z);g=ground.resize((gw,gh),Image.BICUBIC)
        ox=(gw-Wb)/2-gx;oy=(gh-Hb)/2-gy
        f=g.transform((Wb,Hb),Image.AFFINE,(1,0,ox,0,1,oy),resample=Image.BICUBIC).convert('RGBA')
        f.alpha_composite(over)
        wx,wy=c['w'][0]*u,c['w'][1]*u
        L=wing.transform((Wb,Hb),Image.AFFINE,(1,0,-wx,0,1,-wy),resample=Image.BICUBIC)
        f.alpha_composite(L)
        return f.convert('RGB')
    N=int(LOOP*FPS);F=int(FADE*FPS);frames=[]
    for i in range(N):
        a=frame(i/FPS)
        if i<F:  # dissolve the tail of the run (t=LOOP..LOOP+FADE) into the start
            w=(i+1)/(F+1);a=Image.blend(frame(LOOP+i/FPS),a,w)
        frames.append(a.resize((W,round(Hb*W/Wb)),Image.LANCZOS))
    # palette weighted towards the wing and the caption so small coloured areas keep their colours
    H=frames[0].height;al=np.array(wing)[...,3];ys,xs=np.nonzero(al>20);k=W/Wb
    box=tuple(int(v*k) for v in (xs.min()-20,ys.min()-20,xs.max()+40,ys.max()+20))
    wc=frames[0].crop(box);cap=frames[0].crop((0,H-70,W//2,H))
    m=Image.new('RGB',(W,H*2+wc.height*8+cap.height*2));m.paste(frames[0],(0,0));m.paste(frames[N//2],(0,H))
    for j in range(8): m.paste(wc,(0,2*H+j*wc.height))
    for j in range(2): m.paste(cap,(0,2*H+8*wc.height+j*cap.height))
    pal=m.quantize(colors=256,method=Image.Quantize.MEDIANCUT,kmeans=3)
    q=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
    out=f'../img/{n}-big.gif'
    q[0].save(out,save_all=True,append_images=q[1:],duration=int(1000/FPS),loop=0,optimize=True,disposal=1)
    raw=os.path.getsize(out)
    if shutil.which('gifsicle'):
        subprocess.run(['gifsicle','-b','-O3','--lossy=110','--colors=200',out],check=True)
    print(n,'frames',N,'raw',raw//1024,'KB','final',os.path.getsize(out)//1024,'KB')
