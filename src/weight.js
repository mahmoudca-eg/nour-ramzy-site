const puppeteer=require('puppeteer-core');const path=require('path');
(async()=>{const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--hide-scrollbars']});
for(const [w,rel] of [[390,'index.html'],[390,'blog/index.html'],[390,'blog/seer-metr-al-naqqasha.html'],[1440,'index.html']]){
 const p=await b.newPage();await p.setViewport({width:w,height:w<500?844:900,isMobile:w<500,hasTouch:w<500});
 let bytes=0;const byType={};
 p.on('response',async r=>{try{const h=r.headers()['content-length'];const buf=r.request().resourceType();const n=h?+h:(await r.buffer().catch(()=>Buffer.alloc(0))).length;bytes+=n;byType[buf]=(byType[buf]||0)+n;}catch(e){}});
 await p.goto('file://'+path.resolve(rel),{waitUntil:'networkidle0'});
 await new Promise(r=>setTimeout(r,500));
 console.log(w,rel,(bytes/1024).toFixed(0)+'KB',JSON.stringify(Object.fromEntries(Object.entries(byType).map(([k,v])=>[k,Math.round(v/1024)]))));
 await p.close();}
await b.close();})();
