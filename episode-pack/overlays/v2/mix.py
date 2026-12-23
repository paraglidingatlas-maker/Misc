import subprocess,numpy as np,sys,json
SR=48000
def load(f,ss=0,t=None):
    cmd=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def env(x,w=0.02):
    m=x.mean(1).astype(np.float64); k=int(SR*w); c=np.concatenate([[0],np.cumsum(m**2)])
    i=np.arange(len(m)); lo=np.clip(i-k//2,0,len(m)); hi=np.clip(i-k//2+k,0,len(m))
    return np.sqrt(np.maximum(c[hi]-c[lo],0)/k)
def peak_t(x): return env(x).argmax()/SR
def speech_ref(x):
    e=env(x,0.4); return np.percentile(e[e>1e-4],90)
def place(track,sfx,peak_at,ref,under_db,maxlen=None,gain=0.65):
    s=load(sfx)
    if maxlen:
        n=int(maxlen*SR); s=s[:n].copy(); f=int(0.25*SR); s[-f:]*=np.linspace(1,0,f)[:,None]
    p=peak_t(s); g=gain*ref*10**(-under_db/20)/env(s).max(); s*=g
    st=int((peak_at-p)*SR)
    if st<0: s=s[-st:]; st=0
    n=min(len(s),len(track)-st); track[st:st+n]+=s[:n]
