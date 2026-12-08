const {chromium}=require('playwright');
(async()=>{const [,,f,out]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:400},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await (await p.$('#s')).screenshot({path:out,omitBackground:true});await b.close();})();
