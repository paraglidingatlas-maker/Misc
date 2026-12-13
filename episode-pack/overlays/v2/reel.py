import os
import sys,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comp import *; from mix import load,place,speech_ref,SR
EP=B+'ep.mp4'; IT=items(); C=cues(IT)
W=[(2,12),(28,36),(70,92),(98,108),(117,123),(143,163),(194,218),(5264,5271.1)]
ref=speech_ref(load(EP,0,600)); print('ref',ref)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',B+'reel_v.mp4'],stdin=subprocess.PIPE)
aud=[]
for a,b in W:
    n=int(round((b-a)*30))
    dec=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-i',EP,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for k in range(n):
        buf=dec.stdout.read(1920*1080*3)
        if len(buf)<1920*1080*3: break
        cur=np.frombuffer(buf,np.uint8).reshape(1080,1920,3)
        t=a+k/30; bg=cur.astype(np.float32)/255
        if any(it['fx']=='newsletter' and it['t']<=t<it['t']+it['d'] for it in IT):
            small=np.asarray(Image.fromarray(cur).resize((1488,837)),np.float32)/255
            bg=np.zeros_like(bg); bg[0:837,432:1920]=small
        ov=compose(IT,t)
        if ov is not None: bg=ov[...,:3]*ov[...,3:4]+bg*(1-ov[...,3:4])
        enc.stdin.write((bg*255+0.5).astype(np.uint8).tobytes())
    seg=load(EP,a,b-a); tr=np.zeros_like(seg)
    for f,at,db,ml in C:
        if a-3<at<b+1: place(tr,OV+'../sfx/'+f,at-a,ref,db,ml)
    aud.append(seg+tr)
enc.stdin.close(); enc.wait()
A=np.concatenate(aud); A/=max(1,np.abs(A).max()/0.98); A.astype(np.float32).tofile(B+'reel_a.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'reel_v.mp4','-f','f32le','-ar','48000','-ac','2','-i',B+'reel_a.f32','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',B+'overlay-preview-all.mp4'])
print('done')
