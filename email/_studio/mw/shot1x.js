const {chromium}=require('playwright');
(async()=>{const [,,f,out,sel]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:800},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await (await p.$(sel)).screenshot({path:out});await b.close();})();
