const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:400},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/env.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const N=+process.argv[2];for(let i=0;i<N;i++){await p.evaluate(v=>setp(v),i/(N-1));await p.screenshot({path:process.argv[3]+'/f'+String(i).padStart(2,'0')+'.png'});}
await b.close();})();
