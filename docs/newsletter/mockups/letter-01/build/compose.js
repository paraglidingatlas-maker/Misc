// Renders the big-word hero images.
// img/<id>-big.png  : still (base photo + shade + giant word + wing/pilot cut-out)
// img/<id>-bg.png   : same, but on the wing-free clean plate and without the cut-out (for the animated GIF; see animate.py)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1600}});
await p.goto('file://'+process.cwd()+'/compose.html');await p.waitForTimeout(2500);
for(const id of ['tap','ind']){const e=await p.$('#'+id);await e.screenshot({path:'img/'+id+'-big.png'});}
await p.evaluate(()=>{for(const id of ['tap','ind']){const f=document.getElementById(id);const im=f.querySelectorAll('img');im[0].src='img/'+id+'-clean.jpg';im[1].style.display='none';}});
await p.waitForTimeout(800);
for(const id of ['tap','ind']){const e=await p.$('#'+id);await e.screenshot({path:'img/'+id+'-bg.png'});}
await b.close()})()
