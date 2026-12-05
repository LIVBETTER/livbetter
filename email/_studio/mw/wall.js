const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1560,height:1140}});
await p.goto('file://'+process.cwd()+'/xmas_wall.html');await p.waitForTimeout(500);await p.screenshot({path:'assets/wallpaper_xmas.png'});await b.close()})();
