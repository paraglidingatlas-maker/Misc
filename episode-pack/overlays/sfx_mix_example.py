import subprocess,sys
# (file, peak_in_file, event_time, volume)
P={'swish':.47,'cine':.88,'cine5':.68,'heavy':.77,'impact':.38,'airy':1.42}
ev=[('swish',1.30,.45),('airy',6.80,.22),   # guest in / out
    ('cine',8.35,.40),('impact',8.40,.18),('airy',13.80,.22),  # section
    ('heavy',15.35,.55),('cine5',15.55,.3),('airy',20.80,.22)]  # patreon
args=['ffmpeg','-v','error','-i','ep_clip.wav'];fl=[]
for i,(f,t,v) in enumerate(ev):
    args+=['-i',f'sfx/{f}.mp3'];ms=int((t-P[f])*1000)
    fl.append(f'[{i+1}]aformat=channel_layouts=stereo,aresample=48000,volume={v},adelay={ms}|{ms}[s{i}]')
mix=''.join(f'[s{i}]' for i in range(len(ev)))
fl.append(f'{mix}amix=inputs={len(ev)}:normalize=0[fx];[0][fx]amix=inputs=2:normalize=0:duration=first[a]')
args+=['-filter_complex',';'.join(fl),'-map','[a]','-y','mix.wav']
subprocess.run(args,check=True)
