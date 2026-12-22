const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const n of ['a1-guest','a2-section','a3-patreon']){fs.mkdirSync('f_'+n,{recursive:true});
await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<180;i++){const t=i/30*1000;await p.evaluate(t=>document.getAnimations().forEach(a=>{a.currentTime=t}),t);
await p.screenshot({path:`f_${n}/${String(i).padStart(4,'0')}.png`,omitBackground:true});}}
await b.close();})();
