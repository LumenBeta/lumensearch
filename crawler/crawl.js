const { chromium } = require('playwright');

async function fetchPage(url) {
  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage']
  });
  const page = await browser.newPage();
  await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
  const html = await page.content();
  await browser.close();
  return html;
}

module.exports = { fetchPage };
