const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(process.argv[2]);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [page,out,dur] of jobs){fs.mkdirSync(out,{recursive:true});
await p.goto('file://'+process.cwd()+'/'+page);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
const N=Math.round(dur*30);
for(let i=0;i<N;i++){const t=i/30*1000;await p.evaluate(t=>document.getAnimations().forEach(a=>{a.currentTime=t}),t);
await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.png`,omitBackground:true});}}
await b.close();})();
