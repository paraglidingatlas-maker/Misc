"""Animated overlay designs (owner-approved 13 Dec 2026: style 3 + fonts of 4, sporty).
Writes one HTML page per overlay; capture.js turns each into transparent PNG frames.
Names come from env vars so no episode material lives in this public repo:
GUEST_FIRST, GUEST_LAST, GUEST_ROLE, HOST_FIRST, HOST_LAST, HOST_ROLE.
Assets expected next to the pages: logo.png, qr.png (newsletter), patreon_qr.png, sub.png."""
import os
E=lambda k,d: os.environ.get(k,d)
GR="linear-gradient(90deg,#E3120B,#FF6A00)"
CSS="""<html><head><link href="https://fonts.googleapis.com/css2?family=Michroma&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">
<style>body{margin:0;width:1920px;height:1080px;overflow:hidden;position:relative;color:#fff;background:transparent}
.a{position:absolute}.sk{transform:skewX(-8deg);transform-origin:left bottom}
.b{display:inline-block;font-family:Michroma;text-transform:uppercase;line-height:1;padding:12px 20px 10px}
.o{background:GR}.w{background:#fff;color:#0C0C0D}
.l{font:600 27px 'Barlow Condensed';letter-spacing:.16em;text-transform:uppercase}
.fb{left:0;bottom:0;height:250px;background:linear-gradient(0deg,rgba(12,12,13,.8),rgba(12,12,13,.55) 45%,rgba(12,12,13,0))}
.ft{top:0;height:200px;background:linear-gradient(180deg,rgba(12,12,13,.8),rgba(12,12,13,.55) 45%,rgba(12,12,13,0))}
*{animation-fill-mode:both!important;animation-play-state:paused!important}
.wipe{animation:wipe .45s cubic-bezier(.2,.8,.2,1) var(--d,0s)}
.wipeR{animation:wipeR .45s cubic-bezier(.2,.8,.2,1) var(--d,0s)}
.txt{animation:txt .5s cubic-bezier(.2,.8,.2,1) var(--d,0s)}
.up{animation:up .4s ease-out var(--d,0s)}
.fade{animation:fade .4s ease-out var(--d,0s)}
.pop{animation:pop .45s cubic-bezier(.2,.8,.2,1) var(--d,0s)}
.out{animation:out .4s ease-in var(--o)}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes wipeR{from{clip-path:inset(0 0 0 100%)}to{clip-path:inset(0 0 0 0)}}
@keyframes txt{from{transform:translateX(-40px);opacity:0}to{transform:none;opacity:1}}
@keyframes up{from{transform:translateY(14px);opacity:0}to{transform:none;opacity:1}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes pop{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes out{from{opacity:1;transform:none}to{opacity:0;transform:translateX(-30px)}}
</style></head><body>""".replace("GR",GR)
D=6.0; O=f"--o:{D-0.4}s"
def page(n,body): open(n+".html","w").write(CSS+f'<div class="out" style="position:absolute;inset:0;{O}">'+body+"</div></body></html>")
def blk(cls,text,size,d,extra=""):
    return f'<div class="b {cls} wipe" style="font-size:{size}px;--d:{d}s;{extra}"><span class="txt" style="display:inline-block;--d:{d+0.08}s">{text}</span></div>'
page("a1-guest", f"""<div class="a fb fade" style="width:958px"></div>
<div class="a sk" style="left:66px;bottom:66px">{blk('o',E('GUEST_FIRST','Guest'),52,0.1)}<br>{blk('w',E('GUEST_LAST','Name'),52,0.28,'margin-top:8px')}
<div class="l up" style="margin-top:14px;--d:.5s">{E('GUEST_ROLE','Guest · Paragliding Atlas Podcast')}</div></div>""")
page("a2-section", f"""<div class="a ft fade" style="right:0;width:958px"></div>
<div class="a sk" style="right:66px;top:44px;display:flex;align-items:center;gap:20px">
<div class="up" style="font:86px/1 Michroma;color:transparent;-webkit-text-stroke:3px #FF6A00;--d:.1s">02</div>
<div class="wipe" style="--d:.25s"><div class="l" style="color:#FF8A3D;font-weight:700;letter-spacing:.22em">Chapter 02 / 06</div>
<div style="font:36px/1.1 Michroma;text-transform:uppercase;margin-top:6px">Section topic</div></div></div>""")
page("a3-patreon", f"""<div class="a fade" style="left:460px;width:1000px;bottom:0;height:300px;background:radial-gradient(ellipse at 50% 100%,rgba(12,12,13,.85),rgba(12,12,13,.55) 45%,rgba(12,12,13,0) 72%)"></div>
<div class="a" style="left:0;right:0;bottom:46px;text-align:center">
<div class="sk" style="display:inline-block;transform-origin:center"><div class="b o pop" style="font-size:40px;--d:.1s"><span class="up" style="display:inline-block;--d:.3s">Support the podcast</span></div><br>
<div class="b w pop" style="font:700 34px/1 'Barlow Condensed';letter-spacing:.12em;margin-top:8px;--d:.3s"><span class="up" style="display:inline-block;--d:.45s">PATREON.COM/PARAGLIDINGATLAS</span></div></div>
<div class="l up" style="color:#FF8A3D;font-weight:700;margin-top:14px;--d:.65s">Link in the description</div></div>""")

# Patreon with QR + phone scan animation (10 s)
D=10.0; O=f"--o:{D-0.4}s"
EXTRA="""<style>
.beam{animation:beam 1.2s ease-in-out .9s 3 alternate, beamOff .3s linear 4.4s}
@keyframes beam{from{top:6%}to{top:90%}}@keyframes beamOff{from{opacity:1}to{opacity:0}}
.chev{animation:chev 1s ease-in-out .8s infinite}
.chev:nth-child(2){animation-delay:.95s}.chev:nth-child(3){animation-delay:1.1s}
@keyframes chev{0%,100%{opacity:.25}40%{opacity:1}}
.phone{animation:phoneIn .6s cubic-bezier(.2,.8,.2,1) .7s, tilt 2.4s ease-in-out 1.3s infinite alternate}
@keyframes phoneIn{from{transform:translate(80px,60px) rotate(18deg);opacity:0}to{transform:rotate(-8deg);opacity:1}}
@keyframes tilt{from{transform:rotate(-8deg)}to{transform:rotate(-14deg) translateX(-8px)}}
</style>"""
open("a4-patreon-qr.html","w").write(CSS.replace("</style></head>","</style>"+EXTRA+"</head>")+f'''<div class="out" style="position:absolute;inset:0;{O}">
<div class="a fade" style="left:330px;width:1260px;bottom:0;height:340px;background:radial-gradient(ellipse at 50% 100%,rgba(12,12,13,.85),rgba(12,12,13,.55) 45%,rgba(12,12,13,0) 72%)"></div>
<div class="a" style="left:0;right:0;bottom:46px;display:flex;justify-content:center;align-items:flex-end;gap:34px;padding-right:150px">
 <div style="text-align:center">
  <div class="sk" style="display:inline-block;transform-origin:center"><div class="b o pop" style="font-size:40px;--d:.1s"><span class="up" style="display:inline-block;--d:.3s">Like the show?</span></div><br>
  <div class="b w pop" style="font-size:30px;margin-top:8px;--d:.3s"><span class="up" style="display:inline-block;--d:.45s">You can support it here</span></div></div>
  <div class="l up" style="color:#FF8A3D;font-weight:700;margin-top:14px;--d:.65s">patreon.com/ParaglidingAtlas · link in the description</div>
 </div>
 <div class="fade" style="--d:.6s;display:flex;gap:6px;margin-bottom:96px;font:700 64px/1 Michroma;color:#FF6A00;text-shadow:0 0 12px rgba(0,0,0,.6)"><span class="chev">›</span><span class="chev">›</span><span class="chev">›</span></div>
 <div class="pop" style="--d:.5s;position:relative;width:210px;height:210px;padding:8px;background:linear-gradient(135deg,#E3120B,#FF6A00)">
  <img src="patreon_qr.png" style="width:210px;height:210px;display:block">
  <div class="beam a" style="left:4px;right:4px;height:3px;background:rgba(255,106,0,.75);box-shadow:0 0 10px 2px rgba(255,106,0,.45)"></div>
  <div class="a l up" style="--d:.8s;left:0;right:0;top:-40px;text-align:center;font-weight:700;letter-spacing:.24em">Scan me</div>
  <svg class="a phone" style="right:-150px;bottom:-14px;transform-origin:50% 90%" width="118" height="236" viewBox="0 0 118 236" aria-hidden="true">
<defs><linearGradient id="ti" x1="0" x2="1"><stop offset="0" stop-color="#b8521c"/><stop offset=".25" stop-color="#ff9a52"/><stop offset=".5" stop-color="#d96a2b"/><stop offset=".8" stop-color="#ffb27a"/><stop offset="1" stop-color="#a5481a"/></linearGradient>
<linearGradient id="scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2622"/><stop offset="1" stop-color="#14110f"/></linearGradient>
<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<rect x="0" y="52" width="3" height="20" rx="1.5" fill="#c45f24"/><rect x="0" y="80" width="3" height="30" rx="1.5" fill="#c45f24"/><rect x="0" y="116" width="3" height="30" rx="1.5" fill="#c45f24"/><rect x="115" y="86" width="3" height="44" rx="1.5" fill="#c45f24"/>
<rect x="2" y="2" width="114" height="232" rx="24" fill="url(#ti)"/>
<rect x="5" y="5" width="108" height="226" rx="21" fill="#050505"/>
<rect x="8" y="8" width="102" height="220" rx="18" fill="url(#scr)"/>
<rect x="41" y="15" width="36" height="11" rx="5.5" fill="#000"/><circle cx="70" cy="20.5" r="2.6" fill="#1b2433"/>
<g stroke="#FFD23F" stroke-width="3" fill="none" stroke-linecap="round"><path d="M28 78v-12h12M90 78v-12h-12M28 152v12h12M90 152v12h-12"/></g>
<g fill="#e9e6e1" opacity=".9"><rect x="36" y="74" width="14" height="14"/><rect x="68" y="74" width="14" height="14"/><rect x="36" y="142" width="14" height="14"/>
<rect x="55" y="96" width="8" height="8"/><rect x="66" y="108" width="10" height="6"/><rect x="40" y="112" width="12" height="8"/><rect x="58" y="126" width="6" height="12"/><rect x="70" y="138" width="12" height="10"/></g>
<rect x="34" y="182" width="50" height="16" rx="8" fill="#FFD23F"/><text x="59" y="194" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="11" fill="#111">patreon.com</text>
<rect x="41" y="217" width="36" height="3.5" rx="1.75" fill="#fff" opacity=".85"/>
<rect x="8" y="8" width="102" height="220" rx="18" fill="url(#gl)"/></svg>
 </div></div></div></body></html>''')
