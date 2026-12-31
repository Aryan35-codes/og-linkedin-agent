#!/usr/bin/env node
// Usage: node tools/render_carousel.js <slides.json> <out-prefix>
// Writes <out-prefix>.pdf (for LinkedIn) and <out-prefix>-01.png ... previews.
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const W = 1080, H = 1350;
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function image(file, base) {
  const p = path.resolve(base, file);
  if (!fs.existsSync(p)) throw new Error(`Image not found: ${p}`);
  const ext = path.extname(p).slice(1).toLowerCase().replace('jpg', 'jpeg').replace('svg', 'svg+xml');
  return `data:image/${ext};base64,${fs.readFileSync(p).toString('base64')}`;
}

function body(s, base) {
  const label = s.label ? `<div class="label">${esc(s.label)}</div>` : '';
  const title = s.title ? `<h1>${esc(s.title)}</h1>` : '';
  const text = s.text ? `<p>${esc(s.text)}</p>` : '';
  switch (s.type) {
    case 'cover': case 'text': case 'close': return label + title + text;
    case 'list': return label + title + `<ul>${(s.items || []).map(i => `<li>${esc(i)}</li>`).join('')}</ul>`;
    case 'photo': return `<img class="full" src="${image(s.image, base)}"><div class="caption">${title}${text}</div>`;
    default: throw new Error(`Unknown slide type: ${s.type}`);
  }
}

function page(deck, theme, base, root) {
  const n = deck.slides.length;
  const logo = theme.logo ? `<img class="logo" src="${image(theme.logo, root)}">` : '';
  const slides = deck.slides.map((s, i) => {
    const dark = ['cover', 'close', 'photo'].includes(s.type);
    return `<section class="${esc(s.type)} ${dark ? 'dark' : 'light'}"><main>${body(s, base)}</main>
      <footer><span>${esc([theme.name, theme.footer].filter(Boolean).join(' · '))}</span>${logo}<span>${i + 1} / ${n}</span></footer></section>`;
  }).join('');
  return `<!doctype html><meta charset="utf-8"><style>
  @page{size:${W}px ${H}px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
  body{font-family:${theme.fontFamily};-webkit-print-color-adjust:exact}
  section{width:${W}px;height:${H}px;padding:96px 88px 72px;display:flex;flex-direction:column;position:relative;overflow:hidden;break-after:page}
  section:last-child{break-after:auto}
  .dark{background:${theme.background};color:${theme.textOnDark}}.light{background:${theme.panel};color:${theme.textOnLight}}
  main{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center}
  h1{font-size:76px;line-height:1.12;letter-spacing:-.02em;font-weight:700;text-wrap:balance;white-space:pre-line}
  .cover h1{font-size:118px;line-height:1.04}
  p{font-size:44px;line-height:1.42;margin-top:40px;text-wrap:pretty}
  .label{font-size:34px;font-weight:600;margin-bottom:32px;padding-left:22px;border-left:8px solid ${theme.accent}}
  ul{list-style:none;margin-top:48px}li{font-size:44px;line-height:1.35;padding:28px 0;border-top:2px solid currentColor}
  footer{display:flex;justify-content:space-between;align-items:center;font-size:26px;opacity:.75;z-index:1}.logo{height:48px}
  .full{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .photo main{justify-content:flex-end}.caption{position:relative;background:${theme.background};padding:40px;margin-bottom:40px}
  </style>${slides}`;
}

(async () => {
  const [, , input, out] = process.argv;
  if (!input || !out) { console.error('Usage: node tools/render_carousel.js <slides.json> <out-prefix>'); process.exit(2); }
  const root = [process.env.LI_PROFILE, 'profile', path.join(__dirname, '../profile'), path.join(__dirname, '../templates/profile')]
    .find(p => p && fs.existsSync(path.join(p, 'theme.json')));
  const deck = JSON.parse(fs.readFileSync(input, 'utf8'));
  const theme = JSON.parse(fs.readFileSync(path.join(root, 'theme.json'), 'utf8'));
  fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
  const html = path.resolve(`${out}.html`);
  fs.writeFileSync(html, page(deck, theme, path.dirname(path.resolve(input)), root));
  const browser = await chromium.launch();
  try {
    const pg = await browser.newPage({ viewport: { width: W, height: H } });
    await pg.goto(pathToFileURL(html).href);
    const over = await pg.$$eval('main', ms => ms.flatMap((m, i) => m.scrollHeight > m.clientHeight + 1 || m.scrollWidth > m.clientWidth + 1 || [...m.children].some(c => !c.matches('.full') && c.getBoundingClientRect().top < m.getBoundingClientRect().top - 1) ? [i + 1] : []));
    if (over.length) { console.error(`Text doesn't fit on slide(s): ${over.join(', ')}. Cut words.`); process.exitCode = 1; return; }
    const secs = await pg.$$('section');
    for (let i = 0; i < secs.length; i++) await secs[i].screenshot({ path: `${out}-${String(i + 1).padStart(2, '0')}.png` });
    await pg.pdf({ path: `${out}.pdf`, width: `${W}px`, height: `${H}px`, printBackground: true });
    console.log(`${secs.length} slides -> ${out}.pdf`);
  } finally { await browser.close(); fs.unlinkSync(html); }
})().catch(e => { console.error(e.message); process.exit(1); });
