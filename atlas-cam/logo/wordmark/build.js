// Renders the Atlas Cam wordmark (Michroma + Lexend Exa) to transparent PNGs. Run: node build.js
const {chromium}=require('playwright');const path=require('path');
const variants=[["white","#F4F2EC","#B9C4D6"],["dark","#0F1A2C","#475266"]];
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
for(const lock of [false,true])for(const [n,ink,tag] of variants){
const mark=lock?`<img src="data:image/png;base64,${require('fs').readFileSync(path.resolve(__dirname,'..','atlas-cam-hud-'+n+'.png')).toString('base64')}" style="width:560px;display:block;margin:0 auto 12px">`:'';
await p.setContent(`<html><head><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Michroma&family=Lexend+Exa:wght@300&display=swap"></head><body style="margin:0;background:transparent">
<div id=w style="display:inline-block;padding:24px;text-align:center">${mark}
<div style="font:56px Michroma;letter-spacing:2px;white-space:nowrap;color:${ink}">ATLAS&nbsp;&nbsp;<span style="color:#E8661C">CAM</span></div>
<div style="font:300 24px 'Lexend Exa';letter-spacing:6px;white-space:nowrap;color:${tag};margin-top:16px"><span style="color:#FF3B30">●</span> PARAGLIDING DASH CAM</div></div></body></html>`);
await p.waitForTimeout(1500);await (await p.$('#w')).screenshot({path:`atlas-cam-${lock?'lockup':'wordmark'}-${n}.png`,omitBackground:true});}
await b.close()})();
