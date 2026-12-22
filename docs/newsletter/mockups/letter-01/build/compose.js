// Renders the big-word hero layers (run from this folder: node compose.js).
// img/<id>-big.png  : still (base photo + shade + giant word + wing/pilot cut-out), saved to ../img/<id>-big.jpg by animate.py
// img/<id>-over.png : the middle layer only (shade gradient + giant word + caption) on a transparent background,
//                     so animate.py can move the ground behind it and the wing in front of it (parallax).
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1600}});
await p.goto('file://'+process.cwd()+'/compose.html');await p.waitForTimeout(2500);
for(const id of ['tap','ind']){const e=await p.$('#'+id);await e.screenshot({path:'img/'+id+'-big.png'});}
await p.evaluate(()=>{document.body.style.background='transparent';for(const id of ['tap','ind']){const f=document.getElementById(id);f.style.background='transparent';f.querySelectorAll('img').forEach(i=>i.style.display='none');}});
await p.waitForTimeout(300);
for(const id of ['tap','ind']){const e=await p.$('#'+id);await e.screenshot({path:'img/'+id+'-over.png',omitBackground:true});}
await b.close()})()
