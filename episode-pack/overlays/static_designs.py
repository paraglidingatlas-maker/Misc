"""Static (non-animated) versions of all 8 overlays, approved 13 Dec 2026. Animate the rest like overlay_designs.py.
Guest name from GUEST_FIRST / GUEST_LAST env vars. Background frame: split.jpg (any episode frame)."""
import os
GR="linear-gradient(90deg,#E3120B,#FF6A00)"
HEAD="""<html><head><link href="https://fonts.googleapis.com/css2?family=Michroma&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">
<style>body{margin:0;width:1920px;height:1080px;overflow:hidden;position:relative;color:#fff;background:%s}
.a{position:absolute}.sk{transform:skewX(-8deg);transform-origin:left bottom}
.b{display:inline-block;font-family:Michroma;text-transform:uppercase;line-height:1;padding:12px 20px 10px}
.o{background:%s}.w{background:#fff;color:#0C0C0D}
.l{font:600 27px 'Barlow Condensed';letter-spacing:.16em;text-transform:uppercase}
.fb{left:0;bottom:0;height:250px;background:linear-gradient(0deg,rgba(12,12,13,.8),rgba(12,12,13,.55) 45%%,rgba(12,12,13,0))}
.ft{top:0;height:200px;background:linear-gradient(180deg,rgba(12,12,13,.8),rgba(12,12,13,.55) 45%%,rgba(12,12,13,0))}
</style></head><body>"""
def page(name, body, bg="url(split.jpg) center/cover"):
    open(name+".html","w").write(HEAD%(bg,GR)+body+"</body></html>")
def namebar(x, first, last, role, w=958):
    return f"""<div class="a fb" style="left:{x}px;width:{w}px"></div>
<div class="a sk" style="left:{x+66}px;bottom:66px">
<div class="b o" style="font-size:52px">{first}</div><br>
<div class="b w" style="font-size:52px;margin-top:8px">{last}</div>
<div class="l" style="margin-top:14px">{role}</div></div>"""
page("1-guest", namebar(0,os.environ.get("GUEST_FIRST","Guest"),os.environ.get("GUEST_LAST","Name"),"Guest · Paragliding Atlas Podcast"))
page("2-host", namebar(962,"Aninder","Singh","Host · Paragliding Atlas"))
page("3-section", """<div class="a ft" style="right:0;width:958px"></div>
<div class="a sk" style="right:66px;top:44px;display:flex;align-items:center;gap:20px">
<div style="font:86px/1 Michroma;color:transparent;-webkit-text-stroke:2px #FF6A00">02</div>
<div><div class="l" style="color:#FF8A3D;font-weight:700;letter-spacing:.22em">Chapter 02 / 06</div>
<div style="font:36px/1.1 Michroma;text-transform:uppercase;margin-top:6px">Section topic</div></div></div>""")
page("4-patreon", """<div class="a" style="left:460px;width:1000px;bottom:0;height:300px;background:radial-gradient(ellipse at 50% 100%,rgba(12,12,13,.85),rgba(12,12,13,.55) 45%,rgba(12,12,13,0) 72%)"></div>
<div class="a" style="left:0;right:0;bottom:46px;text-align:center">
<div class="sk" style="display:inline-block;transform-origin:center"><div class="b o" style="font-size:40px">Support the podcast</div><br>
<div class="b w" style="font:700 34px/1 'Barlow Condensed';letter-spacing:.12em;margin-top:8px">PATREON.COM/PARAGLIDINGATLAS</div></div>
<div class="l" style="color:#FF8A3D;font-weight:700;margin-top:14px">Link in the description</div></div>""")
page("5-logo", """<div class="a" style="right:0;top:0;width:640px;height:200px;background:radial-gradient(ellipse at 85% 20%,rgba(12,12,13,.55),rgba(12,12,13,0) 70%)"></div>
<img class="a" src="logo.png" style="right:54px;top:44px;width:240px">""")
page("6-subscribe", """<img class="a" src="sub.png" style="left:535px;bottom:60px;width:850px">
<div class="a l" style="left:24px;top:20px;background:#000a;padding:6px 14px">Your own animation, unchanged (still frame)</div>""")
page("7-newsletter", """<div class="a" style="left:432px;top:0;width:1488px;height:837px;background:url(split.jpg) center/cover"></div>
<div class="a" style="left:0;top:0;width:432px;height:1080px;background:linear-gradient(180deg,#E3120B,#FF6A00)"></div>
<div class="a" style="left:432px;top:837px;right:0;bottom:0;background:#0C0C0D"></div>
<div class="a" style="left:0;top:70px;width:432px;text-align:center">
<div class="l" style="font-weight:700;letter-spacing:.2em">Free newsletter</div>
<img src="qr.png" style="width:300px;margin:22px 0;display:inline-block">
<div class="l">Link in the description</div></div>
<div class="a sk" style="left:490px;top:878px">
<div class="b o" style="font-size:46px">Scan to join</div>
<div class="b w" style="font-size:46px;margin-left:10px">my newsletter</div>
<div class="l" style="margin-top:16px;color:#e6e2de">Paragliding Atlas · straight to your inbox</div></div>""", bg="#0C0C0D")
page("8-end", """<div class="a" style="left:0;top:0;bottom:0;width:12px;background:linear-gradient(180deg,#E3120B,#FF6A00)"></div>
<div class="a" style="left:144px;top:150px">
<img src="logo.png" style="width:300px;display:block;margin-bottom:34px">
<div class="sk"><div class="b o" style="font-size:64px">Thanks for</div><br><div class="b w" style="font-size:64px;margin-top:10px">watching</div></div>
<div class="l" style="margin-top:22px;color:#cfcac5;font-size:30px">New episodes every week · paraglidingatlas.com</div></div>
<div class="a" style="left:144px;bottom:110px;display:flex;gap:48px;align-items:flex-end">
<div><div class="l" style="color:#FF8A3D;font-weight:700">Watch next</div><div style="width:600px;height:338px;border:3px dashed #fff5;margin-top:12px;display:flex;align-items:center;justify-content:center" class="l">YouTube end-screen video</div></div>
<div><div class="l" style="color:#FF8A3D;font-weight:700">Best for you</div><div style="width:600px;height:338px;border:3px dashed #fff5;margin-top:12px;display:flex;align-items:center;justify-content:center" class="l">YouTube end-screen video</div></div>
<div style="width:220px;height:220px;border-radius:50%;border:3px dashed #fff5;display:flex;align-items:center;justify-content:center" class="l">Subscribe</div></div>""", bg="#0C0C0D")
