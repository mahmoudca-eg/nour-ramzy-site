const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const ROOT = path.resolve(__dirname, '..');
const OUT = path.join(ROOT, 'shots');
const pages = [
  ['index', 'index.html', [390, 1440]],
  ['blog-index', 'blog/index.html', [390, 1440]],
  ['seer-metr-al-naqqasha', 'blog/seer-metr-al-naqqasha.html', [390, 1440]],
  ['wesh-nazafa-wala-tasis', 'blog/wesh-nazafa-wala-tasis.html', [390, 1440]],
  ['dahanaat-decorative', 'blog/dahanaat-decorative.html', [390, 1440]],
  ['rasm-saqf-bil-eid', 'blog/rasm-saqf-bil-eid.html', [390, 1440]],
  ['badeel-el-rakham', 'blog/badeel-el-rakham.html', [390]],
  ['alwan-ghoraf-el-noom-2026', 'blog/alwan-ghoraf-el-noom-2026.html', [390]],
  ['alwan-dahanaat-el-sala', 'blog/alwan-dahanaat-el-sala.html', [390]],
  ['plastik-wala-zeity', 'blog/plastik-wala-zeity.html', [390]],
  ['banuhat-hawaet', 'blog/banuhat-hawaet.html', [390]],
  ['dahan-abwab-el-khashab', 'blog/dahan-abwab-el-khashab.html', [390]],
];

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await puppeteer.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: 'new',
    args: ['--no-sandbox', '--font-render-hinting=none', '--force-color-profile=srgb', '--hide-scrollbars', '--disable-lcd-text'],
  });
  const report = [];

  for (const [name, rel, widths] of pages) {
    for (const width of widths) {
      const page = await browser.newPage();
      const mobile = width < 500;
      await page.setViewport({ width, height: mobile ? 844 : 900, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile });
      await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
      const failed = [];
      page.on('requestfailed', r => failed.push(r.url()));
      page.on('response', r => { if (r.status() >= 400) failed.push(r.status() + ' ' + r.url()); });
      await page.goto('file://' + path.join(ROOT, rel), { waitUntil: 'networkidle0' });
      const info = await page.evaluate(async () => {
        await document.fonts.ready;
        document.querySelectorAll('img[loading="lazy"]').forEach(i => (i.loading = 'eager'));
        await Promise.all(Array.from(document.images).map(i => i.decode().catch(() => {})));
        await new Promise(r => setTimeout(r, 300));
        const de = document.documentElement;
        const over = [];
        document.querySelectorAll('body *').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.width && (r.right > de.clientWidth + 1 || r.left < -1)) {
            over.push(el.tagName + '.' + (el.className || '') + ' [' + Math.round(r.left) + ',' + Math.round(r.right) + ']');
          }
        });
        return {
          scrollW: de.scrollWidth, clientW: de.clientWidth, h: de.scrollHeight,
          over: over.slice(0, 6),
          brokenImg: Array.from(document.images).filter(i => !i.naturalWidth).map(i => i.currentSrc || i.src),
        };
      });
      await page.setViewport({ width, height: info.h, deviceScaleFactor: mobile ? 2 : 1, isMobile: mobile, hasTouch: mobile });
      await new Promise(r => setTimeout(r, 500));
      const file = `${name}-${width}.png`;
      await page.screenshot({ path: path.join(OUT, file) });
      report.push({ page: rel, width, height: info.h, overflow: info.scrollW > info.clientW + 1, scrollW: info.scrollW, clientW: info.clientW, over: info.over, brokenImg: info.brokenImg, failed });
      await page.close();
    }
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'report.json'), JSON.stringify(report, null, 1));
  console.log(JSON.stringify(report.map(r => ({ p: r.page, w: r.width, h: r.height, ov: r.overflow, over: r.over, bad: r.brokenImg.concat(r.failed).slice(0, 3) })), null, 1));
})();
