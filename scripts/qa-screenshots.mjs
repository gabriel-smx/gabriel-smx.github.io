import fs from 'node:fs'
import path from 'node:path'
import { chromium } from '../../hashforge/node_modules/playwright-core/index.mjs'

const BASE = process.env.BASE_URL || 'http://127.0.0.1:8090'
const OUT = 'C:/Users/gabri/AppData/Local/Temp/opencode/pf/qa'
fs.mkdirSync(OUT, { recursive: true })

const executablePath = [
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
].find((p) => fs.existsSync(p))

const browser = await chromium.launch({ executablePath, headless: true })

async function prepare(page, url) {
  await page.goto(url, { waitUntil: 'networkidle' })
  await page.evaluate(() => document.fonts.ready)
  await page.waitForTimeout(500)
}

async function autoScroll(page) {
  // Desactiva el scroll suave durante la auditoría: si no, el scrollTo(0, 0)
  // puede no terminar antes de la captura fullPage y la imagen sale repetida.
  await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto' })
  const height = await page.evaluate(() => document.body.scrollHeight)
  for (let y = 0; y < height; y += 500) {
    await page.evaluate((pos) => window.scrollTo(0, pos), y)
    await page.waitForTimeout(110)
  }
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
  await page.waitForTimeout(500)
  await page.evaluate(() => window.scrollTo(0, 0))
  await page.waitForTimeout(450)
}

async function audit(browser, name, opts) {
  const ctx = await browser.newContext({ viewport: opts.viewport, deviceScaleFactor: opts.dpr ?? 1, isMobile: !!opts.mobile, hasTouch: !!opts.mobile })
  const page = await ctx.newPage()
  const errors = []
  page.on('console', (m) => { if (m.type() === 'error') errors.push('console: ' + m.text()) })
  page.on('pageerror', (e) => errors.push('pageerror: ' + e.message))
  page.on('requestfailed', (r) => errors.push('requestfailed: ' + r.url()))
  await prepare(page, opts.url)
  if (opts.dark) {
    await page.evaluate(() => { localStorage.setItem('gb-theme', 'dark'); document.documentElement.setAttribute('data-theme', 'dark') })
    await page.waitForTimeout(300)
  }
  await autoScroll(page)
  const info = await page.evaluate(() => ({
    title: document.title,
    scrollW: document.documentElement.scrollWidth,
    innerW: window.innerWidth,
    height: document.body.scrollHeight,
    brokenImages: Array.from(document.images).filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.currentSrc || i.src),
  }))
  if (opts.menu) {
    await page.click('[data-menu-toggle]')
    await page.waitForTimeout(400)
    await page.screenshot({ path: path.join(OUT, `${name}-menu.png`) })
    await page.click('[data-menu-toggle]')
    await page.waitForTimeout(300)
  }
  await page.screenshot({ path: path.join(OUT, `${name}-top.png`) })
  await page.screenshot({ path: path.join(OUT, `${name}-full.png`), fullPage: true })
  console.log(name, JSON.stringify({ ...info, errors }))
  await ctx.close()
}

const desktop = { width: 1440, height: 900 }
await audit(browser, 'home-desktop', { url: BASE + '/', viewport: desktop })
await audit(browser, 'home-dark', { url: BASE + '/', viewport: desktop, dark: true })
await audit(browser, 'home-mobile', { url: BASE + '/', viewport: { width: 390, height: 844 }, dpr: 2, mobile: true, menu: true })
await audit(browser, 'home-tablet', { url: BASE + '/', viewport: { width: 820, height: 1100 } })
for (const slug of ['pipeline-licitaciones-publicas', 'hashforge', 'revuelta', 'medview3d', 'pathowatch']) {
  await audit(browser, `case-${slug}`, { url: `${BASE}/proyectos/${slug}.html`, viewport: desktop })
}
await audit(browser, 'case-revuelta-mobile', { url: `${BASE}/proyectos/revuelta.html`, viewport: { width: 390, height: 844 }, dpr: 2, mobile: true })
await audit(browser, 'case-pathowatch-mobile', { url: `${BASE}/proyectos/pathowatch.html`, viewport: { width: 390, height: 844 }, dpr: 2, mobile: true })
await audit(browser, 'case-hashforge-dark', { url: `${BASE}/proyectos/hashforge.html`, viewport: desktop, dark: true })
await audit(browser, 'case-pathowatch-dark', { url: `${BASE}/proyectos/pathowatch.html`, viewport: desktop, dark: true })

await browser.close()
