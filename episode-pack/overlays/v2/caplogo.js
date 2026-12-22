const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/logo.html');await p.waitForFunction(()=>document.getElementById('lg').complete);
await p.evaluate(()=>{window.DUR=90});fs.mkdirSync('f_logo',{recursive:true});
const sh=async(t,n)=>{await p.evaluate(t=>render(t),t);await p.screenshot({path:'f_logo/'+n+'.png',omitBackground:true});};
for(let i=0;i<30;i++) await sh(i/30,'in'+String(i).padStart(3,'0'));
await sh(1.2,'hold');
for(let i=0;i<18;i++) await sh(89.4+i/30,'out'+String(i).padStart(3,'0'));
await b.close();})();
