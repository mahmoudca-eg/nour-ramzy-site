const puppeteer=require('puppeteer-core');const path=require('path');
(async()=>{const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--hide-scrollbars']});
for(const w of [360,390,414,768,900,919,921,1024,1280]){
 for(const rel of ['index.html','blog/index.html','blog/seer-metr-al-naqqasha.html']){
  const p=await b.newPage();await p.setViewport({width:w,height:800});
  await p.goto('file://'+path.resolve(rel),{waitUntil:'networkidle0'});
  const r=await p.evaluate(()=>{const h=document.querySelector('.head-inner');const n=document.querySelector('.nav');
   const kids=[...h.children].map(c=>({c:c.className||c.tagName,w:Math.round(c.getBoundingClientRect().width),l:Math.round(c.getBoundingClientRect().left),r:Math.round(c.getBoundingClientRect().right)}));
   return {sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,navDisplay:getComputedStyle(n).display,navW:Math.round(n.getBoundingClientRect().width),kids};});
  const bad = r.sw>r.cw+1 || (r.navDisplay!=='none' && (r.kids[0].r>r.kids[1].l && r.kids[1].r>r.kids[0].l));
  console.log(w, rel, 'scroll',r.sw+'/'+r.cw,'nav',r.navDisplay,r.navW, JSON.stringify(r.kids.map(k=>k.c+':'+k.w)));
  await p.close();}}
await b.close();})();
