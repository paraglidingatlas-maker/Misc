import os,sys,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
os.environ['EPISODE']=os.environ.get('WORK','work')+'/ep.mp4'
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','trailer'))
import layout
D=5271.149; N=8; step=D/N
def job(i):
    t0=i*step; d=min(step,D-t0)
    return layout.classify(t0,d,2)
with ProcessPoolExecutor(4) as ex: parts=list(ex.map(job,range(N)))
lab=''.join(''.join(p) for p in parts)
json.dump({'fps':2,'lab':lab},open(os.environ.get('WORK','work')+'/layout_full.json','w'))
print(len(lab))
