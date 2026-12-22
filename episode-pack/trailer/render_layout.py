#!/usr/bin/env python3
"""Layout-aware DOAC trailer render: 2.39:1 bars, warm grade, light grain, one person per shot.
Run from a work dir holding dl/ (music, sfx) and work/env.npy (from `trailer.py words`), with layout.py beside it:
  EPISODE=dl/episode.mp4 python3 render_layout.py edl.json out.mp4
Split-screen frames show the chosen half (view G/H) at 1.4x on a blurred bed; full-screen frames fill the width.
EDL as in STANDARD.md, plus land_at.offset (seconds into the shot) and sfx cut_at_anchor. No episode material here."""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout

def sh(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))

E = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W = os.path.abspath('work/r'); os.makedirs(W, exist_ok=True)
SRC = os.environ.get('EPISODE', 'dl/episode.mp4'); FPS = 30; AH = 804; BAR = (1080 - AH) // 2
env = np.load('work/env.npy')
GRADE = ("colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.025:rh=0.01:bh=-0.01,"
         "eq=contrast=1.06:saturation=1.04:gamma=0.98,vignette=angle=0.45,noise=alls=7:allf=t")
# region geometry: (x0, y0, w, h, face_fx, face_fy) in source px at zoom 1
FULL = {'G': (0, 50, 1920, AH, 1050/1920, 0.45), 'H': (0, 263, 1920, AH, 920/1920, 0.45)}
SPL_SCALE = 1.4; SH = round(AH / SPL_SCALE)  # 574
SPLIT = {'G': (0, 128, 960, SH, 600/960, 0.5), 'H': (960, 330, 960, SH, 400/960, 0.5)}

def gain(t0, t1):
    s = env[int(t0*100):int(t1*100)]; s = s[s > -40]
    return 0.0 if len(s) == 0 else -20 - float(s.mean())

def runs(a, b):
    lab = layout.classify(a, b - a, fps=FPS)
    out, i = [], 0
    while i < len(lab):
        j = i
        while j < len(lab) and lab[j] == lab[i]: j += 1
        out.append([lab[i], a + i/FPS, a + j/FPS]); i = j
    # absorb flicker runs shorter than 3 frames into the previous run
    m = []
    for r in out:
        if m and (r[2]-r[1]) < 3/FPS: m[-1][2] = r[2]
        else: m.append(r)
    m[-1][2] = b
    return m

def subrun(i, k, L, view, t0, t1, z0, z1, sd, off):
    """Render one layout run of a shot to a 1920x1080 clip (picture only)."""
    f = os.path.join(W, f'v{i:02d}_{k}.mov'); d = t1 - t0; n = max(1, round(d*FPS))
    za = z0 + (z1-z0)*off/sd; zb = z0 + (z1-z0)*(off+d)/sd
    if L == 'S':
        x0, y0, w, h, fx, fy = SPLIT[view]; ow = round(w*SPL_SCALE)//2*2
    else:
        x0, y0, w, h, fx, fy = FULL[L]; ow = 1920
    big = f'{ow*2}:{AH*2}'
    zx = f"max(0,min(iw-iw/zoom,{fx}*iw-iw/zoom/2))"; zy = f"max(0,min(ih-ih/zoom,{fy}*ih-ih/zoom/2))"
    zp = (f"crop={w}:{h}:{x0}:{y0},scale={big}:flags=lanczos,"
          f"zoompan=z='{za}+({zb-za})*on/{n}':x='{zx}':y='{zy}':d=1:s={ow}x{AH}:fps={FPS}")
    if ow == 1920:
        vf = f"[0:v]{zp},unsharp=5:5:0.3,{GRADE},pad=1920:1080:0:{BAR}:black,setsar=1,format=yuv420p[v]"
    else:
        vf = (f"[0:v]split[a][b];[b]crop={w}:{h}:{x0}:{y0},scale=1920:{AH}:force_original_aspect_ratio=increase,"
              f"crop=1920:{AH},boxblur=40:2,eq=brightness=-0.25:saturation=0.6[bg];"
              f"[a]{zp},unsharp=5:5:0.45[fg];[bg][fg]overlay={(1920-ow)//2}:0,{GRADE},"
              f"pad=1920:1080:0:{BAR}:black,setsar=1,format=yuv420p[v]")
    sh(['ffmpeg','-v','error','-y','-ss',f'{t0:.3f}','-t',f'{d:.3f}','-i',SRC,'-filter_complex',vf,'-map','[v]',
        '-an','-r',str(FPS),'-c:v','libx264','-preset','fast','-crf','14',f])
    return f

tl, t = [], 0.0
shots = E['shots']
for i, s in enumerate(shots):
    f = os.path.join(W, f'shot{i:02d}.mov')
    if 'black' in s:
        d = s['black']
        sh(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=black:s=1920x1080:r={FPS}:d={d}','-f','lavfi','-i',
            'anullsrc=r=48000:cl=stereo','-t',str(d),'-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p',
            '-c:a','pcm_s16le',f])
    else:
        a0, b0 = s['a'], s['b']; d = b0 - a0; z0, z1 = s.get('zoom', [1.0, 1.0])
        parts = [subrun(i, k, L, s['view'], ta, tb, z0, z1, d, ta - a0) for k, (L, ta, tb) in enumerate(runs(a0, b0))]
        lst = os.path.join(W, f'l{i:02d}.txt'); open(lst,'w').write(''.join(f"file '{p}'\n" for p in parts))
        vid = os.path.join(W, f'v{i:02d}.mov')
        sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',vid])
        prev_cont = i > 0 and shots[i-1].get('b') == a0
        next_cont = i+1 < len(shots) and shots[i+1].get('a') == b0
        mute = s.get('mute_until')
        g = s.get('gain_db', gain(mute if mute and mute < b0 else a0, b0))
        fo = 0.012 if s.get('hard_cut') else s.get('fade_out', 0.03)
        af = f'aresample=48000,volume={g:.1f}dB'
        if not prev_cont: af += ',afade=t=in:d=0.025'
        if not next_cont: af += f',afade=t=out:st={d-fo:.3f}:d={fo}'
        if mute: af += f",volume=0:enable='lt(t,{min(mute,b0)-a0:.3f})'"
        sh(['ffmpeg','-v','error','-y','-i',vid,'-ss',f'{a0:.3f}','-t',f'{d:.3f}','-i',SRC,'-filter_complex',
            f'[1:a]{af}[o]','-map','0:v','-map','[o]','-c:v','copy','-c:a','pcm_s16le','-ar','48000','-ac','2',
            '-t',f'{d:.3f}',f])
        d = dur(f)
    tl.append({'t': t, 'd': d}); print(f'shot {i:2d} at {t:6.2f}s {d:5.2f}s', flush=True); t += d
total = t
T = lambda i: tl[i]['t']; END = lambda i: tl[i]['t'] + tl[i]['d']; ms = lambda v: int(round(v*1000))
open(os.path.join(W,'list.txt'),'w').write(''.join(f"file '{os.path.join(W,f'shot{i:02d}.mov')}'\n" for i in range(len(tl))))
dialog = os.path.join(W, 'dialog.mov')
sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',os.path.join(W,'list.txt'),'-c','copy',dialog])

def layer(name, path, af):
    o = os.path.join(W, f'L_{name}.wav')
    sh(['ffmpeg','-v','error','-y','-i',path,'-af',af+f',aresample=48000,aformat=channel_layouts=stereo,'
        f'apad=whole_dur={total},atrim=0:{total}','-c:a','pcm_s16le',o]); return o
mus = []
for k, m in enumerate(E.get('music', [])):
    t0 = T(m['start_shot']) + m.get('start_offset', 0.0); frm = m['from']
    if 'land_at' in m:   # put track_time on shot start + offset; trim the track start accordingly
        la = m['land_at']; hit = T(la['shot']) + la.get('offset', 0.0)
        frm = la['track_time'] - (hit - t0)
    t1 = END(m['end_shot']) + m.get('end_offset', 0.0); L = t1 - t0
    fi = m.get('fade_in', 0.0); fo = m.get('fade_out', 0.1)
    af = f"atrim={frm}:{frm+L+0.2},asetpts=N/SR/TB,volume={m['volume']}"
    if fi: af += f',afade=t=in:d={fi}'
    af += f',afade=t=out:st={max(0,L-fo)}:d={fo},adelay={ms(t0)}:all=1'
    mus.append(layer(f'm{k}', 'dl/'+m['file'], af))
sfx = []
for k, x in enumerate(E.get('sfx', [])):
    at = (END(x['shot']) if x.get('anchor') == 'end' else T(x['shot'])) + x.get('offset', 0.0) - x.get('peak', 0.0)
    af = (f"atrim={x['trim'][0]}:{x['trim'][1]},asetpts=N/SR/TB," if 'trim' in x else '')
    if x.get('cut_at_anchor'):   # stop the SFX dead at its anchor (hard cut)
        af += f"atrim=0:{x.get('peak',0.0)},"
    af += f"volume={x.get('volume',1.0)},adelay={ms(max(0,at))}:all=1"
    sfx.append(layer(f's{k}', 'dl/'+x['file'], af))
def mixdown(paths, o):
    sh(['ffmpeg','-v','error','-y']+sum([['-i',p] for p in paths],[])+['-filter_complex',
        f'amix=inputs={len(paths)}:normalize=0','-c:a','pcm_s16le',o]); return o
mmix = mixdown(mus, os.path.join(W,'L_music.wav')); smix = mixdown(sfx, os.path.join(W,'L_sfx.wav'))
dk = E['duck']
fc = (f'[0:a]aresample=48000,apad=whole_dur={total},atrim=0:{total},asplit[dl][sc];'
      f"[1:a][sc]sidechaincompress=threshold={dk['threshold']}:ratio={dk['ratio']}:attack={dk['attack']}:release={dk['release']}[dk];"
      f"[dl][dk][2:a]amix=inputs=3:normalize=0,loudnorm=I={E['lufs']}:TP=-1.5:LRA=11[out]")
mix = os.path.join(W,'mix.wav')
sh(['ffmpeg','-v','error','-y','-i',dialog,'-i',mmix,'-i',smix,'-filter_complex',fc,'-map','[out]','-ar','48000',
    '-c:a','pcm_s16le',mix])
def ts(v): return f'{int(v//3600)}:{int(v%3600//60):02d}:{v%60:05.2f}'
ass = ['[Script Info]','ScriptType: v4.00+','PlayResX: 1920','PlayResY: 1080','','[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, '
       'Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: Card,Inter Display,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,3,0,1,0,0,5,100,100,0,1',
       '','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for i, s in enumerate(shots):
    if 'black' in s and s.get('title'):
        ass.append(f"Dialogue: 0,{ts(T(i)+0.08)},{ts(END(i)-0.1)},Card,,0,0,0,,{{\\fad(250,350)\\pos(960,540)}}{s['title']}")
open(os.path.join(W,'cards.ass'),'w').write('\n'.join(ass))
sh(['ffmpeg','-v','error','-y','-i',dialog,'-i',mix,'-map','0:v','-map','1:a','-vf',
    f"fade=t=in:st=0:d=0.6,ass={os.path.join(W,'cards.ass')}:fontsdir=/usr/share/fonts/opentype/inter",
    '-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000',
    '-movflags','+faststart','-shortest',OUT])
json.dump(tl, open(os.path.join(W,'timeline.json'),'w'))
print(f'done {OUT} {total:.1f}s')
