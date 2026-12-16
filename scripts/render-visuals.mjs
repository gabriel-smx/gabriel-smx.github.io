import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { chromium } from '../../hashforge/node_modules/playwright-core/index.mjs'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const root = path.resolve(__dirname, '..')
const outDir = 'C:/Users/gabri/AppData/Local/Temp/opencode/pf'
fs.mkdirSync(outDir, { recursive: true })

const executablePath = [
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
].find((p) => fs.existsSync(p))

const browser = await chromium.launch({ executablePath, headless: true })

const jobs = [
  { html: 'scripts/visuals/pipeline-licitaciones-cover.html', out: path.join(outDir, 'pipeline-licitaciones-cover.png'), w: 1440, h: 900 },
  { html: 'scripts/visuals/pipeline-licitaciones-report.html', out: path.join(outDir, 'pipeline-licitaciones-report.png'), w: 1440, h: 1000 },
  { html: 'scripts/visuals/medview3d-cover.html', out: path.join(outDir, 'medview3d-cover.png'), w: 1440, h: 900 },
  { html: 'scripts/visuals/og-cover.html', out: path.join(root, 'assets', 'og-cover.png'), w: 1200, h: 630 },
  { html: 'scripts/visuals/pathowatch-cover.html', out: path.join(outDir, 'pathowatch-cover.png'), w: 1440, h: 900 },
]

for (const job of jobs) {
  const ctx = await browser.newContext({ viewport: { width: job.w, height: job.h }, deviceScaleFactor: 1 })
  const page = await ctx.newPage()
  await page.goto(pathToFileURL(path.join(root, job.html)).href, { waitUntil: 'load' })
  await page.evaluate(() => document.fonts.ready)
  await page.waitForTimeout(350)
  await page.screenshot({ path: job.out })
  console.log('rendered', job.html)
  await ctx.close()
}
await browser.close()
