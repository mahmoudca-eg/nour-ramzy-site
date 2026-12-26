const puppeteer=require('puppeteer-core');const path=require('path');
const URL='file://'+path.resolve('/tmp/nour/nour-site','index.html');
(async()=>{
const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--hide-scrollbars','--font-render-hinting=none']});
for (const t of [{n:'c-phone',w:390,h:844,dsf:2,m:true},{n:'c-desk',w:1440,h:900,dsf:1,m:false}]){
 const p=await b.newPage();
 await p.setViewport({width:t.w,height:t.h,deviceScaleFactor:t.dsf,isMobile:t.m,hasTouch:t.m});
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);
 await p.goto(URL,{waitUntil:'networkidle0'});
 await p.evaluate(async()=>{await document.fonts.ready;document.querySelectorAll('img[loading="lazy"]').forEach(i=>i.loading='eager');await Promise.all(Array.from(document.images).map(i=>i.decode().catch(()=>{})));});
 const box=await p.evaluate(()=>{const c=document.querySelector('.contact');const r=c.getBoundingClientRect();return {y:r.top+window.scrollY-140,h:r.height+280};});
 await p.setViewport({width:t.w,height:Math.ceil(box.h),deviceScaleFactor:t.dsf,isMobile:t.m,hasTouch:t.m});
 await p.evaluate(y=>window.scrollTo(0,y),Math.max(0,box.y));
 await new Promise(r=>setTimeout(r,500));
 await p.screenshot({path:`/tmp/${t.n}.png`});
 console.log(t.n,'box',JSON.stringify(box));
 await p.close();
}
await b.close();})();
