// Renders an HTML file to PDF with the sandbox Chromium installed by
// scripts/browser/setup.sh. Used by scripts/report/build.py.
//
//   node scripts/report/render-pdf.cjs <browser-dir> <input.html> <output.pdf>
const path = require("path");
const base = process.argv[2];
const req = (name) => require(require.resolve(name, { paths: [base] }));
const { chromium } = req("playwright-core");
const sparticuz = req("@sparticuz/chromium");

(async () => {
  const browser = await chromium.launch({ executablePath: await sparticuz.executablePath(), args: sparticuz.args, headless: true });
  const page = await browser.newPage();
  await page.goto("file://" + path.resolve(process.argv[3]), { waitUntil: "load" });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.pdf({
    path: process.argv[4],
    format: "A4",
    printBackground: true,
    preferCSSPageSize: true,
    margin: { top: 0, right: 0, bottom: 0, left: 0 },
  });
  await browser.close();
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
