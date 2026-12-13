import sys,re,json
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..'))
src=open(os.path.join(HERE,'..','overlay_designs.py')).read()
GR="linear-gradient(90deg,#E3120B,#FF6A00)"
CSS=re.search(r'CSS="""(.*?)""".replace',src,re.S).group(1).replace("GR",GR)
CSS=CSS.replace("</style>",""".outS{animation:outS .8s ease-in var(--o)}
@keyframes outS{from{opacity:1;transform:none}to{opacity:0;transform:translateX(-40px)}}
.wipeD{animation:wipeD .6s cubic-bezier(.2,.8,.2,1) var(--d,0s)}@keyframes wipeD{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
.fadeOnly{animation:fo .6s ease-in var(--o)}@keyframes fo{from{opacity:1}to{opacity:0}}
</style>""")
EXTRA=re.search(r'EXTRA="""(.*?)"""',src,re.S).group(1)
def blk(cls,text,size,d,extra=""):
    return f'<div class="b {cls} wipe" style="font-size:{size}px;--d:{d}s;{extra}"><span class="txt" style="display:inline-block;--d:{d+0.08}s">{text}</span></div>'
def page(n,body,D,out='out',outdur=0.4,head=''):
    open(n+".html","w").write(CSS.replace("</head>",head+"</head>")+f'<div class="{out}" style="position:absolute;inset:0;--o:{D-outdur}s">'+body+"</div></body></html>")
def namebar(n,x,first,last,role):
    page(n,f"""<div class="a fb fade" style="left:{x}px;width:958px"></div>
<div class="a sk" style="left:{x+66}px;bottom:66px">{blk('o',first,52,0.1)}<br>{blk('w',last,52,0.28,'margin-top:8px')}
<div class="l up" style="margin-top:14px;--d:.5s">{role}</div></div>""",6)
G=json.load(open('names.json'))
namebar('guest',0,G['gf'],G['gl'],G['grole'])
namebar('host_full',0,'Aninder','Singh','Host · Paragliding Atlas')
namebar('host_split',962,'Aninder','Singh','Host · Paragliding Atlas')
def chapter(n,num,tot,topic):
    size=32 if len(topic)<=30 else 28 if len(topic)<=40 else 25
    page(n,f"""<div class="a ft fade" style="left:0;width:1100px"></div>
<div class="a sk" style="left:66px;top:44px;display:flex;align-items:center;gap:20px">
<div class="up" style="font:86px/1 Michroma;color:transparent;-webkit-text-stroke:3.5px #FF6A00;--d:.1s">{num:02d}</div>
<div class="wipe" style="--d:.25s"><div class="l" style="color:#FF8A3D;font-weight:700;letter-spacing:.22em">Chapter {num:02d} / {tot:02d}</div>
<div style="font:{size}px/1.1 Michroma;text-transform:uppercase;margin-top:6px;max-width:640px;text-wrap:balance">{topic}</div></div></div>""",6)
for c in G['chapters']: chapter(f"ch{c[0]:02d}",c[0],G['tot'],c[1])
# Patreon QR, 15 s, slower: scale delays x2
pq=re.search(r'open\("a4-patreon-qr.html","w"\)\.write\(CSS.*?\+f\'\'\'(.*?)\'\'\'\)',src,re.S).group(1)
body=pq.split('{O}">',1)[1].rsplit('</div></body></html>',1)[0]
def slow(m): return f"--d:{float(m.group(1))*1.8:.2f}s"
body=re.sub(r'--d:\.?(\d*\.?\d+)s',lambda m: f"--d:{float('0'+m.group(0)[4:-1] if m.group(0)[4]=='.' else m.group(0)[4:-1])*1.8:.2f}s",body)
ex=EXTRA.replace("beam 1.2s ease-in-out .9s 3 alternate, beamOff .3s linear 4.4s","beam 1.4s ease-in-out 1.6s 3 alternate, beamOff .3s linear 5.8s").replace("phoneIn .6s cubic-bezier(.2,.8,.2,1) .7s, tilt 2.4s ease-in-out 1.3s","phoneIn 1s cubic-bezier(.2,.8,.2,1) .9s, tilt 2.4s ease-in-out 1.9s").replace(".chev{animation:chev 1s ease-in-out .8s infinite}",".chev{animation:chev 1s ease-in-out 1.2s 12}")
ex=ex.replace('.wipe{','.wipe{')
body=body.replace('margin-top:14px;--d:','margin-top:14px;text-shadow:0 2px 6px rgba(0,0,0,.9),0 0 16px rgba(0,0,0,.7);--d:')
page('patreon',body,15,out='outS',outdur=0.8,head=ex+"<style>.pop,.wipe,.up,.fade{animation-duration:.75s!important}</style>")
# Newsletter L-bar, 20 s
page('newsletter',f"""<div class="a wipeD" style="left:0;top:0;width:432px;height:1080px;background:linear-gradient(180deg,#E3120B,#FF6A00);--d:0s"></div>
<div class="a wipe" style="left:432px;top:837px;right:0;bottom:0;background:#0C0C0D;--d:.3s"></div>
<div class="a" style="left:0;top:70px;width:432px;text-align:center">
<div class="l up" style="font-weight:700;letter-spacing:.2em;--d:.6s">Free newsletter</div>
<div class="pop" style="--d:.55s;display:inline-block;margin:22px 0"><img src="qr.png" style="width:300px;display:block"></div>
<div class="l up" style="--d:.85s">Link in the description</div></div>
<div class="a sk" style="left:490px;top:878px">{blk('o','Scan to join',46,0.6)}{blk('w','my newsletter',46,0.8,'margin-left:10px')}
<div class="l up" style="margin-top:16px;color:#e6e2de;--d:1.05s">Paragliding Atlas · straight to your inbox</div></div>""",20,out='outS',outdur=0.8,
 head="<style>.wipe,.pop,.up{animation-duration:.6s!important}</style>")
# End card 20 s (opaque)
page('end',f"""<div class="a fade" style="inset:0;background:#0C0C0D;--d:0s"></div>
<div class="a wipeD" style="left:0;top:0;bottom:0;width:12px;background:linear-gradient(180deg,#E3120B,#FF6A00);--d:.2s"></div>
<div class="a" style="left:144px;top:150px"><img class="fade" src="logo.png" style="width:300px;display:block;margin-bottom:34px;--d:.3s">
<div class="sk">{blk('o','Thanks for',64,0.45)}<br>{blk('w','watching',64,0.6,'margin-top:10px')}</div>
<div class="l up" style="margin-top:22px;color:#cfcac5;font-size:30px;--d:.85s">New episodes every week · paraglidingatlas.com</div></div>
<div class="a up" style="left:144px;bottom:110px;display:flex;gap:48px;align-items:flex-end;--d:1s">
<div><div class="l" style="color:#FF8A3D;font-weight:700">Watch next</div><div style="width:600px;height:338px;border:3px dashed #fff5;margin-top:12px"></div></div>
<div><div class="l" style="color:#FF8A3D;font-weight:700">Best for you</div><div style="width:600px;height:338px;border:3px dashed #fff5;margin-top:12px"></div></div>
<div style="width:220px;height:220px;border-radius:50%;border:3px dashed #fff5"></div></div>""",20,out='none',outdur=0)
print('ok')
