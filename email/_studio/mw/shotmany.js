const {chromium}=require('playwright');
(async()=>{const [,,f,outdir,...ids]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:800},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(const id of ids){await (await p.$('#'+id)).screenshot({path:outdir+'/'+id+'.png'});}
await b.close();})();
