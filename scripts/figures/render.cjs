#!/usr/bin/env node
// Renders the report figures in scripts/figures/src/*.js to docs/figures/
// as PNG (2x, palette-optimised when Pillow is installed) and PDF (vector,
// fonts embedded) using the headless Chromium that scripts/browser/setup.sh
// installs under .cache/browser. Set FIGURE_SVG=1 to also write editable SVGs.
//
//   bash scripts/browser/setup.sh                      # once per machine
//   export LD_LIBRARY_PATH="$PWD/.cache/browser/libs/lib:/tmp"
//   node scripts/figures/render.cjs                    # every figure
//   node scripts/figures/render.cjs block-diagram-system tracking-pipeline
//
// Each source file assigns window.FIGURE = { width, height, draw(stage, lib) }.
// lib.js supplies two drawing vocabularies: a clean technical one (boxes,
// orthogonal arrows, Overpass) and a hand-sketch one built on rough.js with
// Balsamiq Sans for the wireframes.
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const ROOT = path.resolve(__dirname, "..", "..");
const BROWSER = path.join(ROOT, ".cache", "browser");
const FIG_MODULES = path.join(ROOT, ".cache", "figures", "node_modules");
const OUT_DIR = path.join(ROOT, "docs", "figures");
const SRC_DIR = path.join(__dirname, "src");
const SCALE = Number(process.env.FIGURE_SCALE || 2);

function requireFrom(base, name) {
  return require(require.resolve(name, { paths: [base] }));
}

function dataUri(file) {
  return `url(data:font/woff2;base64,${fs.readFileSync(file).toString("base64")}) format("woff2")`;
}

function fontCss() {
  const balsamiq = path.join(FIG_MODULES, "@fontsource", "balsamiq-sans", "files");
  const overpass = path.join(ROOT, "app", "fonts", "overpass-latin-wght-normal.woff2");
  return [
    `@font-face{font-family:"Sketch";font-weight:400;src:${dataUri(path.join(balsamiq, "balsamiq-sans-latin-400-normal.woff2"))};}`,
    `@font-face{font-family:"Sketch";font-weight:700;src:${dataUri(path.join(balsamiq, "balsamiq-sans-latin-700-normal.woff2"))};}`,
    `@font-face{font-family:"Tech";font-weight:100 900;src:${dataUri(overpass)};}`,
    `text{font-kerning:normal;}`,
  ].join("\n");
}

function pageHtml(figureSource, css) {
  const rough = fs.readFileSync(path.join(FIG_MODULES, "roughjs", "bundled", "rough.js"), "utf8");
  const lib = fs.readFileSync(path.join(__dirname, "lib.js"), "utf8");
  return `<!doctype html><html><head><meta charset="utf-8"><style>
${css}
html,body{margin:0;background:#ffffff;}
svg{display:block;}
</style></head><body>
<script>${rough}</script>
<script>${lib}</script>
<script>${figureSource}</script>
<script>
  const figure = window.FIGURE;
  const stage = FigureLib.makeStage(figure.width, figure.height);
  document.body.appendChild(stage);
  figure.draw(stage, FigureLib);
</script>
</body></html>`;
}

async function main() {
  const wanted = process.argv.slice(2);
  const sources = fs
    .readdirSync(SRC_DIR)
    .filter((f) => f.endsWith(".js"))
    .map((f) => f.replace(/\.js$/, ""))
    .filter((name) => wanted.length === 0 || wanted.includes(name));
  if (sources.length === 0) {
    console.error("No figure sources matched", wanted);
    process.exit(1);
  }
  if (!process.env.LD_LIBRARY_PATH) {
    process.env.LD_LIBRARY_PATH = `${path.join(BROWSER, "libs", "lib")}:/tmp`;
  }
  const { chromium } = requireFrom(BROWSER, "playwright-core");
  const sparticuz = requireFrom(BROWSER, "@sparticuz/chromium");
  const executablePath = await sparticuz.executablePath();
  fs.mkdirSync(OUT_DIR, { recursive: true });
  const css = fontCss();

  // One browser per figure: the sandboxed Chromium occasionally dies between
  // pages, and a fresh launch costs well under a second.
  async function renderOne(name) {
    const source = fs.readFileSync(path.join(SRC_DIR, `${name}.js`), "utf8");
    const browser = await chromium.launch({ executablePath, args: sparticuz.args, headless: true });
    try {
      const context = await browser.newContext({ deviceScaleFactor: SCALE, viewport: { width: 1200, height: 800 } });
      const page = await context.newPage();
      const errors = [];
      page.on("pageerror", (error) => errors.push(error.message));
      page.on("console", (message) => {
        if (message.type() === "error") errors.push(message.text());
      });
      await page.setContent(pageHtml(source, css), { waitUntil: "load" });
      const size = await page.evaluate(() => ({ width: window.FIGURE.width, height: window.FIGURE.height }));
      await page.setViewportSize(size);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(100);
      if (errors.length) {
        console.error(`[${name}] page errors:\n  ${errors.join("\n  ")}`);
        process.exitCode = 1;
      }
      const png = path.join(OUT_DIR, `${name}.png`);
      await page.locator("#stage").screenshot({ path: png, omitBackground: false });
      await page.pdf({
        path: path.join(OUT_DIR, `${name}.pdf`),
        width: `${size.width}px`,
        height: `${size.height}px`,
        printBackground: true,
        pageRanges: "1",
        margin: { top: 0, right: 0, bottom: 0, left: 0 },
      });
      if (process.env.FIGURE_SVG) {
        const svg = await page.evaluate(() => new XMLSerializer().serializeToString(document.getElementById("stage")));
        const styled = svg.replace(/^(<svg[^>]*>)/, `$1<style><![CDATA[\n${css}\n]]></style>`);
        fs.writeFileSync(path.join(OUT_DIR, `${name}.svg`), `<?xml version="1.0" encoding="UTF-8"?>\n${styled}\n`);
      }
      const kb = Math.round(fs.statSync(png).size / 1024);
      console.log(`${name}: ${size.width}x${size.height} @${SCALE}x -> ${path.relative(ROOT, png)} (${kb} kB) + .pdf`);
      return png;
    } finally {
      await browser.close().catch(() => {});
    }
  }

  const pngs = [];
  for (const name of sources) {
    try {
      pngs.push(await renderOne(name));
    } catch (error) {
      console.warn(`[${name}] retrying after: ${error.message.split("\n")[0]}`);
      pngs.push(await renderOne(name));
    }
  }
  const optimise = spawnSync("python3", [path.join(__dirname, "optimize.py"), ...pngs], { stdio: "inherit" });
  if (optimise.status !== 0) console.warn("PNG optimisation skipped (python3 with Pillow not available).");
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
