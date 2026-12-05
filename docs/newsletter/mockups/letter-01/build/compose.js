const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1600}});
await p.goto('file://'+process.cwd()+'/compose.html');await p.waitForTimeout(2500);
for(const id of ['tap','ind']){const e=await p.$('#'+id);await e.screenshot({path:'img/'+id+'-big.png'});}
await b.close()})()
