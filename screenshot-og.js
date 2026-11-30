const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width: 1200, height: 630 },
  });
  await page.goto(`file:///${process.cwd()}/public/og-image.html`);
  await page.screenshot({
    path: `${process.cwd()}/public/og-image.png`,
    clip: { x: 0, y: 0, width: 1200, height: 630 },
  });
  await browser.close();
  console.log('OG image screenshot saved successfully.');
})();