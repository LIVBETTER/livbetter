const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:390},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/env_anim.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const N=46,T=4600;for(let i=0;i<N;i++){const t=i*T/N;await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),t);
await p.screenshot({path:`frames2/f${String(i).padStart(3,'0')}.png`,clip:{x:0,y:0,width:600,height:390}});}
await b.close();})();
