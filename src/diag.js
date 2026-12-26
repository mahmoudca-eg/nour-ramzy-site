const puppeteer = require('puppeteer-core');
const path = require('path');
const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');

(async () => {
  const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await page.goto(URL, { waitUntil: 'networkidle0' });
  const report = await page.evaluate(async () => {
    document.querySelectorAll('img[loading="lazy"]').forEach(i => (i.loading = 'eager'));
    await new Promise(r => setTimeout(r, 1200));
    return Array.from(document.images).map(i => {
      const r = i.getBoundingClientRect();
      const cs = getComputedStyle(i);
      return {
        src: i.currentSrc.split('/').pop(),
        complete: i.complete,
        nw: i.naturalWidth,
        nh: i.naturalHeight,
        box: [Math.round(r.width), Math.round(r.height)],
        ar: cs.aspectRatio,
        of: cs.objectFit,
      };
    });
  });
  console.log(JSON.stringify(report, null, 1));
  await browser.close();
})();
