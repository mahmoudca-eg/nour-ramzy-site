const puppeteer=require('puppeteer-core');
(async()=>{const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--hide-scrollbars']});
for(const [w,u] of [[390,'file:///tmp/v2/nour-site/index.html'],[1440,'file:///tmp/v2/nour-site/index.html']]){
 const p=await b.newPage();await p.setViewport({width:w,height:w<500?844:900,isMobile:w<500,hasTouch:w<500});
 let bytes=0;
 p.on('response',async r=>{try{const h=r.headers()['content-length'];const n=h?+h:(await r.buffer().catch(()=>Buffer.alloc(0))).length;bytes+=n;}catch(e){}});
 await p.goto(u,{waitUntil:'networkidle0'});await new Promise(r=>setTimeout(r,400));
 console.log('V2',w,(bytes/1024).toFixed(0)+'KB');await p.close();}
await b.close();})();
