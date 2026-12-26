const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');
const OUT = path.resolve(__dirname, '..', 'shots');

const targets = [
  { name: 'desktop', width: 1440, height: 900, dsf: 1, mobile: false },
  { name: 'phone', width: 390, height: 844, dsf: 2, mobile: true },
];

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await puppeteer.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: 'new',
    args: ['--no-sandbox', '--font-render-hinting=none', '--force-color-profile=srgb', '--hide-scrollbars', '--disable-lcd-text'],
  });

  for (const t of targets) {
    const page = await browser.newPage();
    await page.setViewport({ width: t.width, height: t.height, deviceScaleFactor: 1, isMobile: t.mobile, hasTouch: t.mobile });
    await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
    await page.goto(URL, { waitUntil: 'networkidle0' });
    await page.evaluate(async () => {
      await document.fonts.ready;
      document.querySelectorAll('img[loading="lazy"]').forEach(i => (i.loading = 'eager'));
      await Promise.all(Array.from(document.images).map(i => i.decode().catch(() => {})));
      await new Promise(r => setTimeout(r, 300));
    });
    const h = await page.evaluate(() => document.documentElement.scrollHeight);
    // capture with a viewport as tall as the page, at the target pixel density
    await page.setViewport({ width: t.width, height: h, deviceScaleFactor: t.dsf, isMobile: t.mobile, hasTouch: t.mobile });
    await new Promise(r => setTimeout(r, 600));
    await page.screenshot({ path: path.join(OUT, `${t.name}-full.png`) });
    console.log(t.name, 'full', t.width, h);

    // first screen only
    await page.setViewport({ width: t.width, height: t.height, deviceScaleFactor: t.dsf, isMobile: t.mobile, hasTouch: t.mobile });
    await new Promise(r => setTimeout(r, 300));
    await page.screenshot({ path: path.join(OUT, `${t.name}-hero.png`) });
    await page.close();
  }
  await browser.close();
})();
