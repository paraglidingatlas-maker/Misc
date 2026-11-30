const {chromium}=require('playwright');const fs=require('fs');
const ARC=fs.readFileSync('arc_path.txt','utf8');
function mark(line,k,w=618){
 const cx=309,cy=84,R=34;
 const ARCBAND=(x,y,r1,r2,a1,a2)=>{const p=(r,a)=>[(x+r*Math.sin(a*Math.PI/180)).toFixed(2),(y-r*Math.cos(a*Math.PI/180)).toFixed(2)];const [ax,ay]=p(r1,a1),[bx,by]=p(r1,a2),[cx2,cy2]=p(r2,a2),[dx,dy]=p(r2,a1);return `M${ax} ${ay} A${r1} ${r1} 0 0 1 ${bx} ${by} L${cx2} ${cy2} A${r2} ${r2} 0 0 0 ${dx} ${dy} Z`;};
 const P=(r,a)=>[(cx+r*Math.sin(a*Math.PI/180)).toFixed(2),(cy-r*Math.cos(a*Math.PI/180)).toFixed(2)];
 let seg='';let BLADES='';{const ro=R-9,ri=7;for(let i=0;i<6;i++){const a0=i*60;const q=(r,a)=>[(cx+r*Math.sin(a*Math.PI/180)).toFixed(2),(cy-r*Math.cos(a*Math.PI/180)).toFixed(2)];const [x1,y1]=q(ri,a0),[x2,y2]=q(ri,a0+60),[x3,y3]=q(ro,a0+95),[x4,y4]=q(ro,a0+20);BLADES+=`<path d="M${x1} ${y1} L${x2} ${y2} Q${q(ro*0.75,a0+80).join(' ')} ${x3} ${y3} A${ro} ${ro} 0 0 0 ${x4} ${y4} Q${q(ro*0.6,a0+10).join(' ')} ${x1} ${y1} Z" fill="url(#bl${k})" stroke="#3A424F" stroke-width="0.8"/>`;}}
 for(const side of [1,-1]){for(let i=0;i<11;i++){const a=side*(45+i*9);const [x1,y1]=P(R+8,a),[x2,y2]=P(R+15,a);const op=(0.35+0.65*Math.sin(Math.PI*i/10)).toFixed(2);
   seg+=`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${i==5?'#F28A3C':line}" stroke-width="3.2" stroke-opacity="${i==5?1:op}" stroke-linecap="butt"/>`;}}
 const arcPath=(r,a1,a2)=>{const [x1,y1]=P(r,a1),[x2,y2]=P(r,a2);return `M${x1} ${y1} A${r} ${r} 0 0 1 ${x2} ${y2}`;};
 const br=(x,y,dx,dy)=>`<path d="M${x} ${y+dy*6} V${y} H${x+dx*6}" fill="none" stroke="#DDE8F5" stroke-width="1.2" stroke-opacity="0.85"/>`;
 const wl=(sd)=>{const A=sd>0?[62,118]:[-118,-62];const [x1,y1]=P(R+25,A[0]),[x2,y2]=P(R+25,A[1]);const xo=cx+sd*(R+27);return `<path d="M${x1} ${y1} A${R+25} ${R+25} 0 0 1 ${x2} ${y2}" fill="none" stroke="${line}" stroke-width="3" stroke-linecap="round"/><path d="M${xo} ${cy-3} H${xo+sd*14} L${xo+sd*19} ${cy-8} M${xo} ${cy+3} H${xo+sd*14} L${xo+sd*19} ${cy+8}" fill="none" stroke="${line}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>`};
 return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${(w*140/618).toFixed(0)}" viewBox="0 0 618 140">
<defs>
<radialGradient id="g${k}" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="#1B2D4A" stop-opacity="0.9"/><stop offset="1" stop-color="#05090F" stop-opacity="0.95"/></radialGradient>
<linearGradient id="m${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9AA1AC"/><stop offset="0.35" stop-color="#3A3F48"/><stop offset="0.65" stop-color="#15181D"/><stop offset="1" stop-color="#6E7580"/></linearGradient>
<radialGradient id="gl${k}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#141B2E"/><stop offset="0.7" stop-color="#0A0E18"/><stop offset="1" stop-color="#030407"/></radialGradient>
<linearGradient id="c1${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B46CF0"/><stop offset="0.5" stop-color="#5B7CF0"/><stop offset="1" stop-color="#2FC4D6"/></linearGradient>
<linearGradient id="c2${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F2A03C"/><stop offset="1" stop-color="#E8661C" stop-opacity="0"/></linearGradient>
<linearGradient id="bl${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2A303A"/><stop offset="1" stop-color="#11141A"/></linearGradient>
<linearGradient id="a${k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFA257"/><stop offset="1" stop-color="#E8661C"/></linearGradient>
<filter id="s${k}" x="-5%" y="-30%" width="110%" height="180%"><feDropShadow dx="2" dy="4" stdDeviation="2.5" flood-color="#000" flood-opacity="0.35"/></filter>
<filter id="glow${k}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<path d="${ARC}" fill="url(#a${k})" filter="url(#s${k})"/>
<g filter="url(#glow${k})">
<path d="M150 ${cy} H${cx-R-50} M${cx+R+50} ${cy} H468" stroke="${line}" stroke-width="1.6" stroke-dasharray="1.5 4" stroke-linecap="round"/>
<path d="M150 ${cy-7} V${cy+7} M468 ${cy-7} V${cy+7}" stroke="${line}" stroke-width="1.6" stroke-linecap="round"/>
${seg}
<path d="${arcPath(R+19,50,130)} ${arcPath(R+19,-130,-50)}" fill="none" stroke="${line}" stroke-width="1" stroke-opacity="0.45"/>
${wl(-1)}${wl(1)}
<circle cx="${cx}" cy="${cy}" r="${R}" fill="url(#m${k})"/>
<circle cx="${cx}" cy="${cy}" r="${R-1.5}" fill="none" stroke="#D5DAE2" stroke-opacity="0.55" stroke-width="2" stroke-dasharray="0.7 1.3"/>
<circle cx="${cx}" cy="${cy}" r="${R-5}" fill="#07090D"/>
<circle cx="${cx}" cy="${cy}" r="${R-6.5}" fill="none" stroke="#3A404B" stroke-width="1.5"/>
<circle cx="${cx}" cy="${cy}" r="${R-9}" fill="url(#gl${k})"/>
${BLADES}
<circle cx="${cx}" cy="${cy}" r="${R-14}" fill="none" stroke="#2C3442" stroke-width="1"/>
<path d="${ARCBAND(cx,cy,R-11,R-17,-155,-70)}" fill="url(#c1${k})" fill-opacity="0.55"/>
<path d="${ARCBAND(cx,cy,R-12,R-16,40,110)}" fill="url(#c2${k})" fill-opacity="0.55"/>
<path d="${ARCBAND(cx,cy,R-19,R-22,-120,-40)}" fill="#2FC4D6" fill-opacity="0.35"/>
<ellipse cx="${cx-10}" cy="${cy-12}" rx="6" ry="3" fill="#FFFFFF" fill-opacity="0.85" transform="rotate(-35 ${cx-10} ${cy-12})"/>
<circle cx="${cx+9}" cy="${cy+10}" r="1.6" fill="#FFFFFF" fill-opacity="0.7"/>
<circle cx="${cx}" cy="${cy}" r="${R+4}" fill="none" stroke="#F28A3C" stroke-width="1.6" stroke-dasharray="2 5.12"/>
<circle cx="158" cy="${cy-18}" r="3.4" fill="#FF3B30"/>
</g>
</svg>`}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:560},deviceScaleFactor:2});
const D=mark('#DDE8F5','w',700),L=mark('#2A2F38','d',700);
await p.setContent(`<body style="margin:0;display:flex"><div style="width:800px;height:560px;background:#0F1A2C;display:flex;align-items:center;justify-content:center">${D}</div><div style="width:800px;height:560px;background:#F4F2EC;display:flex;align-items:center;justify-content:center">${L}</div></body>`);
await p.screenshot({path:'preview3.png'});
fs.writeFileSync('atlas-cam-hud-white.svg',mark('#DDE8F5','w'));fs.writeFileSync('atlas-cam-hud-dark.svg',mark('#2A2F38','d'));
for (const [n,h] of [['atlas-cam-hud-white.png',mark('#DDE8F5','w',1236)],['atlas-cam-hud-dark.png',mark('#2A2F38','d',1236)]]){await p.setContent(`<body style="margin:0;background:transparent"><div id=x style="display:inline-block;line-height:0">${h}</div></body>`);await (await p.$('#x')).screenshot({path:n,omitBackground:true});}
await b.close();})();
