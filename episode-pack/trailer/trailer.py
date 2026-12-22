#!/usr/bin/env python3
"""Paragliding Atlas podcast trailer builder (Diary-of-a-CEO style).

Generic tool: it holds NO episode material. Each episode's edit list (EDL) is a JSON
file kept in that episode's private Google Drive folder, never in this public repo.

Subcommands (all paths are arguments; work happens in --work, e.g. the session scratchpad):
  words  VIDEO --work DIR            word-level timings (faster-whisper) -> DIR/words.json, DIR/words.txt
  probe  --work DIR T [T ...]        speech loudness every 30 ms around each time T (find real pauses)
  find   --work DIR "phrase"         exact start/end of a phrase in words.json
  render EDL.json --work DIR --out OUT.mp4 [--assets DIR]
                                      cut, frame, level, mix music + SFX with ducking, loudness -14 LUFS

Needs: ffmpeg; for `words`: a venv with faster-whisper + soundfile (see STANDARD.md).
"""
import argparse, json, os, subprocess, sys

def sh(cmd):
    subprocess.run(cmd, check=True)

def dur(path):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', path]))

# ---------------------------------------------------------------- words / probe / find
def cmd_words(a):
    import numpy as np  # noqa: F401  (pulled in by faster-whisper anyway)
    import soundfile as sf
    from faster_whisper import WhisperModel
    os.makedirs(a.work, exist_ok=True)
    wav = os.path.join(a.work, 'audio16k.wav')
    sh(['ffmpeg', '-v', 'error', '-y', '-i', a.video, '-vn', '-ac', '1', '-ar', '16000', wav])
    audio, _ = sf.read(wav, dtype='float32')  # pass samples: avoids a PyAV version clash
    m = WhisperModel(a.model, device='cpu', compute_type='int8', cpu_threads=os.cpu_count())
    segs, _ = m.transcribe(audio, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    out = []
    with open(os.path.join(a.work, 'words.txt'), 'w') as txt:
        for s in segs:
            out.append({'s': s.start, 'e': s.end, 't': s.text,
                        'w': [(w.start, w.end, w.word, round(w.probability, 2)) for w in s.words]})
            txt.write(f'{s.start:8.2f}-{s.end:8.2f}{s.text}\n'); txt.flush()
    json.dump(out, open(os.path.join(a.work, 'words.json'), 'w'))
    _envelope(a.work)

def _envelope(work):
    import numpy as np, soundfile as sf
    x, sr = sf.read(os.path.join(work, 'audio16k.wav'), dtype='float32')
    rms = np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, 'same')[::sr // 100])
    np.save(os.path.join(work, 'env.npy'), 20 * np.log10(rms + 1e-6))

def cmd_probe(a):
    import numpy as np
    db = np.load(os.path.join(a.work, 'env.npy'))
    for t in a.times:
        i0, i1 = int((t - 0.3) * 100), int((t + 0.3) * 100)
        print(f'{t}: ' + ' '.join(f'{i/100:.2f}:{db[i]:.0f}' for i in range(max(0, i0), i1, 3)))

def cmd_find(a):
    words = [w for s in json.load(open(os.path.join(a.work, 'words.json'))) for w in s['w']]
    norm = lambda s: ''.join(c for c in s.lower() if c.isalnum() or c == ' ').split()
    want = norm(a.phrase); toks = [norm(w[2]) for w in words]
    flat = [(i, t) for i, ts in enumerate(toks) for t in ts]
    for k in range(len(flat) - len(want) + 1):
        if [t for _, t in flat[k:k + len(want)]] == want:
            i0, i1 = flat[k][0], flat[k + len(want) - 1][0]
            print(f'{words[i0][0]:.2f} -> {words[i1][1]:.2f}  (word times are approximate: '
                  f'confirm both ends with `probe`)')

# ---------------------------------------------------------------- render
def cmd_render(a):
    E = json.load(open(a.edl))
    base = os.path.dirname(os.path.abspath(a.edl))
    assets = a.assets or base
    W = os.path.abspath(a.work); os.makedirs(W, exist_ok=True)
    src = os.path.join(assets, E['source'])
    regions = E['regions']                       # {"G": [x, y], "H": [x, y]} 960x720 windows
    rw, rh = E.get('region_size', [960, 720])
    env = None
    if os.path.exists(os.path.join(a.work, 'env.npy')):
        import numpy as np
        env = np.load(os.path.join(a.work, 'env.npy'))

    def gain(t0, t1):  # level every shot's speech to about -20 dBFS RMS
        if env is None:
            return 0.0
        s = env[int(t0 * 100):int(t1 * 100)]; s = s[s > -40]
        return 0.0 if len(s) == 0 else -20 - float(s.mean())

    tl, t = [], 0.0
    for i, s in enumerate(E['shots']):
        f = os.path.join(W, f'shot{i:02d}.mov')
        if 'black' in s:
            d = s['black']
            sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=black:s=1920x1080:r=30:d={d}',
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', str(d), '-c:v', 'libx264', '-preset',
                'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', f])
        else:
            a0, b0 = s['a'], s['b']; d = b0 - a0
            x, y = regions[s['view']]; z0, z1 = s.get('zoom', [1.0, 1.0]); n = max(1, round(d * 30))
            vf = (f'crop={rw}:{rh}:{x}:{y},split[a][b];'
                  f'[b]scale=1920:1080,boxblur=40:2,eq=brightness=-0.28:saturation=0.6[bg];'
                  f"[a]scale=2880:2160:flags=lanczos,zoompan=z='{z0}+({z1 - z0})*on/{n}':"
                  f"x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom*0.42)':d=1:s=1440x1080:fps=30,unsharp=5:5:0.45[fg];"
                  f'[bg][fg]overlay=240:0,setsar=1,format=yuv420p')
            mute = s.get('mute_until')
            g = gain(mute if mute and mute < b0 else a0, b0)
            fo = 0.012 if s.get('hard_cut') else s.get('fade_out', 0.03)
            af = f'aresample=48000,volume={g:.1f}dB,afade=t=in:d=0.025,afade=t=out:st={d - fo:.3f}:d={fo}'
            if mute:
                af += f",volume=0:enable='lt(t,{min(mute, b0) - a0:.3f})'"
            sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a0:.3f}', '-t', f'{d:.3f}', '-i', src, '-filter_complex',
                f'[0:v]{vf}[v];[0:a]{af}[o]', '-map', '[v]', '-map', '[o]', '-r', '30', '-c:v', 'libx264',
                '-preset', 'fast', '-crf', '16', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', f])
            d = dur(f)
        tl.append({'t': t, 'd': d}); print(f'shot {i:2d} at {t:6.2f}s  {d:5.2f}s'); t += d
    total = t
    T = lambda i: tl[i]['t']
    END = lambda i: tl[i]['t'] + tl[i]['d']
    ms = lambda v: int(round(v * 1000))

    open(os.path.join(W, 'list.txt'), 'w').write(''.join(f"file '{os.path.join(W, f'shot{i:02d}.mov')}'\n"
                                                         for i in range(len(tl))))
    dialog = os.path.join(W, 'dialog.mov')
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(W, 'list.txt'),
        '-c', 'copy', dialog])

    # Each music/SFX layer is rendered to its own full-length file first: mixing many delayed
    # layers inside one ffmpeg graph leaked sound into silent gaps (seen 3 Dec 2026).
    def layer(name, path, af):
        out = os.path.join(W, f'L_{name}.wav')
        sh(['ffmpeg', '-v', 'error', '-y', '-i', path, '-af', af + f',aresample=48000,aformat=channel_layouts=stereo,'
            f'apad=whole_dur={total},atrim=0:{total}', '-c:a', 'pcm_s16le', out])
        return out

    def asset(p):
        if p == 'builtin:boom':                  # deep sub hit, no licence needed
            out = os.path.join(W, 'boom.wav')
            sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                "aevalsrc='0.9*sin(2*PI*(38+60*exp(-t*9))*t)*exp(-t*2.2)+0.25*(random(0)-0.5)*exp(-t*14)':s=48000:d=3",
                '-ac', '2', out])
            return out
        return p if os.path.isabs(p) else os.path.join(assets, p)

    mus = []
    for k, m in enumerate(E.get('music', [])):
        t0 = T(m['start_shot']) + m.get('start_offset', 0.0)
        if 'land_at' in m:                       # align a musical hit (track time) to a shot start
            t0 = T(m['land_at']['shot']) - (m['land_at']['track_time'] - m['from'])
        t1 = END(m['end_shot']) + m.get('end_offset', 0.0)
        L = t1 - t0; fi = m.get('fade_in', 0.0); fo = m.get('fade_out', 0.1)
        af = f"atrim={m['from']}:{m['from'] + L + 0.2},asetpts=N/SR/TB,volume={m['volume']}"
        if fi: af += f',afade=t=in:d={fi}'
        af += f',afade=t=out:st={max(0, L - fo)}:d={fo},adelay={ms(t0)}:all=1'
        mus.append(layer(f'm{k}', asset(m['file']), af))
    sfx = []
    for k, x in enumerate(E.get('sfx', [])):
        at = (END(x['shot']) if x.get('anchor') == 'end' else T(x['shot'])) + x.get('offset', 0.0)
        at -= x.get('peak', 0.0)                 # put the SFX peak (seconds into the file) on the anchor
        af = (f"atrim={x['trim'][0]}:{x['trim'][1]},asetpts=N/SR/TB," if 'trim' in x else '')
        af += f"volume={x.get('volume', 1.0)},adelay={ms(max(0, at))}:all=1"
        sfx.append(layer(f's{k}', asset(x['file']), af))

    def mixdown(paths, out):
        if not paths:
            sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=stereo', '-t', str(total),
                '-c:a', 'pcm_s16le', out]); return out
        sh(['ffmpeg', '-v', 'error', '-y'] + sum([['-i', p] for p in paths], []) +
           ['-filter_complex', f'amix=inputs={len(paths)}:normalize=0', '-c:a', 'pcm_s16le', out]); return out
    mmix = mixdown(mus, os.path.join(W, 'L_music.wav'))
    smix = mixdown(sfx, os.path.join(W, 'L_sfx.wav'))
    duck = E.get('duck', {'threshold': 0.012, 'ratio': 8, 'attack': 10, 'release': 450})
    fc = (f'[0:a]aresample=48000,apad=whole_dur={total},atrim=0:{total},asplit[dl][sc];'
          f"[1:a][sc]sidechaincompress=threshold={duck['threshold']}:ratio={duck['ratio']}:"
          f"attack={duck['attack']}:release={duck['release']}[dk];"
          f"[dl][dk][2:a]amix=inputs=3:normalize=0,loudnorm=I={E.get('lufs', -14)}:TP=-1.5:LRA=11[out]")
    mix = os.path.join(W, 'mix.wav')
    sh(['ffmpeg', '-v', 'error', '-y', '-i', dialog, '-i', mmix, '-i', smix, '-filter_complex', fc,
        '-map', '[out]', '-ar', '48000', '-c:a', 'pcm_s16le', mix])

    # Cards always; subtitles only if the EDL asks (owner's standard: none).
    def ts(v): return f'{int(v // 3600)}:{int(v % 3600 // 60):02d}:{v % 60:05.2f}'
    ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1920', 'PlayResY: 1080', '', '[V4+ Styles]',
           'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, '
           'Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, '
           'MarginR, MarginV, Encoding',
           'Style: Sub,Inter,56,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,-1,0,0,0,100,100,0,0,1,3,1.5,2,200,200,80,1',
           'Style: Card,Inter Display,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,3,0,1,0,0,5,100,100,0,1',
           'Style: Small,Inter,40,&H00BEBEBE,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,100,100,0,1',
           '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for i, s in enumerate(E['shots']):
        if 'black' in s and s.get('title'):
            last = i == len(E['shots']) - 1
            y = 500 if s.get('sub') else 540
            ass.append(f"Dialogue: 0,{ts(T(i) + 0.08)},{ts(END(i) - (0 if last else 0.1))},Card,,0,0,0,,"
                       f"{{\\fad(250,{0 if last else 350})\\pos(960,{y})}}{s['title']}")
            if s.get('sub'):
                ass.append(f"Dialogue: 0,{ts(T(i) + 0.7)},{ts(END(i))},Small,,0,0,0,,{{\\fad(500,0)\\pos(960,605)}}{s['sub']}")
        elif E.get('subtitles') and s.get('text'):
            st = T(i) + ((s['mute_until'] - s['a']) if s.get('mute_until') else 0) + 0.04
            en = END(i) - 0.02; parts = s['text'].split('|'); tot = sum(map(len, parts)); x = st
            for p in parts:
                dd = (en - st) * len(p) / tot; ass.append(f'Dialogue: 0,{ts(x)},{ts(x + dd)},Sub,,0,0,0,,{p}'); x += dd
    open(os.path.join(W, 'cards.ass'), 'w').write('\n'.join(ass))
    fonts = E.get('fonts_dir', '/usr/share/fonts/opentype/inter')
    sh(['ffmpeg', '-v', 'error', '-y', '-i', dialog, '-i', mix, '-map', '0:v', '-map', '1:a', '-vf',
        f"fade=t=in:st=0:d=0.6,ass={os.path.join(W, 'cards.ass')}:fontsdir={fonts}",
        '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k',
        '-ar', '48000', '-movflags', '+faststart', '-shortest', a.out])
    print(f'done: {a.out}  ({total:.1f}s)')

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    w = sp.add_parser('words'); w.add_argument('video'); w.add_argument('--work', required=True)
    w.add_argument('--model', default='medium.en'); w.set_defaults(fn=cmd_words)
    pr = sp.add_parser('probe'); pr.add_argument('--work', required=True); pr.add_argument('times', type=float, nargs='+')
    pr.set_defaults(fn=cmd_probe)
    f = sp.add_parser('find'); f.add_argument('--work', required=True); f.add_argument('phrase'); f.set_defaults(fn=cmd_find)
    r = sp.add_parser('render'); r.add_argument('edl'); r.add_argument('--work', required=True)
    r.add_argument('--out', required=True); r.add_argument('--assets'); r.set_defaults(fn=cmd_render)
    a = p.parse_args(); a.fn(a)

if __name__ == '__main__':
    main()
