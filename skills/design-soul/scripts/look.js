#!/usr/bin/env node
// look.js: capture a page and take readings of its space, grouping and tempo.
//
//   node look.js <url | file path> <outPrefix>
//
// Writes:
//   <prefix>-fold.png      first screen, 1440x900
//   <prefix>-full.png      whole page, 1440 wide (capped at 12000 px)
//   <prefix>-mobile.png    first screen, 390x844
//   <prefix>-squint.png    first screen, grey and blurred: what is the one figure?
//   <prefix>-strip.png     the whole page as a row of small frames: does it move?
//   <prefix>-text.txt      visible text
//   <prefix>-readings.json every number below
// and prints the readings with the ranges measured on reference sites.
//
// The readings are instruments, not verdicts. A page can pass all of them and be dull.
// Needs only Playwright with Chromium.

const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const W = 1440, H = 900, CAP = 12000, TILE = 24;

function domReadings() {
  const vw = innerWidth, vh = innerHeight;
  const pageH = Math.max(document.documentElement.scrollHeight, document.body.scrollHeight);
  const vis = (el) => {
    const s = getComputedStyle(el);
    if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.05) return null;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return null;
    return { s, r, top: r.top + scrollY, left: r.left + scrollX };
  };

  // ---- text blocks: elements that own real text
  const blocks = [];
  const seen = new Map();
  const walk = (root) => {            // text nodes, including those inside open shadow roots
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (n.nodeType === 1) { if (n.shadowRoot) walk(n.shadowRoot); continue; }
      const t = n.nodeValue.replace(/\s+/g, ' ').trim();
      if (!t) continue;
      const el = n.parentElement;
      if (!el || ['SCRIPT', 'STYLE', 'NOSCRIPT', 'TITLE'].includes(el.tagName)) continue;
      seen.set(el, (seen.get(el) || '') + ' ' + t);
    }
  };
  walk(document.body);
  for (const [el, text] of seen) {
    const v = vis(el);
    if (!v) continue;
    if (v.left + v.r.width < 0 || v.left > vw) continue;
    blocks.push({
      chars: text.trim().length, size: Math.round(parseFloat(v.s.fontSize)),
      family: v.s.fontFamily.split(',')[0].replace(/["']/g, '').trim().toLowerCase(),
      align: v.s.textAlign, top: v.top, left: Math.round(v.left), w: v.r.width, h: v.r.height,
      lh: parseFloat(v.s.lineHeight) || parseFloat(v.s.fontSize) * 1.3, tag: el.tagName,
      code: !!el.closest('pre, code, textarea'),
    });
  }
  const totalChars = blocks.reduce((a, b) => a + b.chars, 0) || 1;
  const bySize = {};
  for (const b of blocks) bySize[b.size] = (bySize[b.size] || 0) + b.chars;
  const long = blocks.filter((b) => b.chars >= 80);
  const bodyTally = {};
  for (const b of (long.length ? long : blocks)) bodyTally[b.size] = (bodyTally[b.size] || 0) + b.chars;
  const body = +((Object.entries(bodyTally).sort((a, b) => b[1] - a[1])[0] || [16])[0]);
  const fold = blocks.filter((b) => b.top < vh && b.top + b.h > 0);
  const foldSizes = [...new Set(fold.filter((b) => b.chars >= 3).map((b) => b.size))].sort((a, b) => a - b);
  const largestFold = fold.length ? Math.max(...fold.map((b) => b.size)) : 0;
  const largestPage = blocks.length ? Math.max(...blocks.map((b) => b.size)) : 0;
  const pageSizes = Object.entries(bySize).filter(([, c]) => c >= 12).map(([s]) => +s).sort((a, b) => a - b);
  const famTally = {};
  for (const b of blocks) famTally[b.family] = (famTally[b.family] || 0) + b.chars;
  const families = Object.entries(famTally).filter(([, c]) => c / totalChars > 0.01).map(([f]) => f);

  // headline: largest text in the first screen
  const head = fold.filter((b) => b.size === largestFold).sort((a, b) => b.chars - a.chars)[0];
  const headOffset = head ? ((head.left + head.w / 2) - vw / 2) / vw : 0;
  const centredShare = blocks.filter((b) => b.align === 'center' && b.chars >= 20).reduce((a, b) => a + b.chars, 0) / totalChars;

  // measure: characters per line in running text
  const paras = blocks.filter((b) => b.chars >= 140);
  const cpl = paras.map((b) => b.chars / Math.max(1, Math.round(b.h / b.lh))).sort((a, b) => a - b);
  const measure = cpl.length ? Math.round(cpl[Math.floor(cpl.length / 2)]) : null;

  // left edges per screen: how many different left edges does text start from
  const edgesPerScreen = [];
  for (let y = 0; y < pageH; y += vh) {
    if (pageH - y < vh / 3) break;
    const xs = blocks.filter((b) => !b.code && b.top >= y && b.top < y + vh && (b.chars >= 40 || b.size >= body * 1.3) && b.align !== 'center' && b.align !== 'right')
      .map((b) => b.left).sort((a, b) => a - b);
    const clusters = [];
    for (const x of xs) { if (!clusters.length || x - clusters[clusters.length - 1] > 10) clusters.push(x); }
    edgesPerScreen.push(clusters.length);
  }
  const worstEdges = edgesPerScreen.length ? Math.max(...edgesPerScreen) : 0;

  // dead gaps: vertical bands of a third of a screen or more with no text and no picture in them
  const spans = blocks.map((b) => [b.top, b.top + b.h]);
  for (const el of document.querySelectorAll('img, svg, video, canvas, picture, iframe, input, select, button')) {
    const v = vis(el); if (v && v.r.width >= 24 && v.r.height >= 24) spans.push([v.top, v.top + v.r.height]);
  }
  spans.sort((a, b) => a[0] - b[0]);
  const deadGaps = []; let reach = 0;
  for (const [a, z] of spans) {
    if (a - reach >= vh / 3 && reach > 0) deadGaps.push({ frame: Math.floor(reach / vh) + 1, from_px: Math.round(reach), height_px: Math.round(a - reach) });
    reach = Math.max(reach, z);
  }

  // ruled rows: lists where every row carries its own hairline
  let ruledLists = 0, ruledRows = 0;
  for (const el of document.querySelectorAll('body *')) {
    const kids = [...el.children]; if (kids.length < 4) continue;
    let ruled = 0;
    for (const k of kids) {
      const c = k.tagName === 'TR' && k.firstElementChild ? k.firstElementChild : k;
      const ks = getComputedStyle(c);
      if (parseFloat(ks.borderBottomWidth) >= 1 && ks.borderBottomStyle !== 'none' || parseFloat(ks.borderTopWidth) >= 1 && ks.borderTopStyle !== 'none') ruled++;
    }
    if (ruled >= 4 && ruled / kids.length >= 0.8) { ruledLists++; ruledRows += ruled; }
  }

  // fonts that were asked for and did not load
  const notLoaded = [];
  for (const f of families) { try { if (!document.fonts.check(`16px "${f}"`)) notLoaded.push(f); } catch (e) {} }

  // ---- boxes: things drawn as containers (border, shadow, or own fill)
  const bgOf = (el) => {
    let e = el.parentElement;
    while (e) { const c = getComputedStyle(e).backgroundColor; if (c && !/rgba\(0, 0, 0, 0\)|transparent/.test(c)) return c; e = e.parentElement; }
    return 'rgb(255, 255, 255)';
  };
  const boxes = [];
  for (const el of document.body.querySelectorAll('*')) {
    const v = vis(el);
    if (!v) continue;
    const { s, r } = v;
    if (r.width < 90 || r.height < 44) continue;
    if (r.width > vw * 0.92) continue; // full-width bands are counted from pixels
    const border = ['Top', 'Right', 'Bottom', 'Left'].filter((k) => parseFloat(s['border' + k + 'Width']) > 0 && !/rgba\(0, 0, 0, 0\)|transparent/.test(s['border' + k + 'Color'])).length;
    const shadow = s.boxShadow && s.boxShadow !== 'none';
    const fill = s.backgroundColor && !/rgba\(0, 0, 0, 0\)|transparent/.test(s.backgroundColor) && s.backgroundColor !== bgOf(el);
    if (border >= 3 || shadow || fill) {
      const control = ['A', 'BUTTON', 'INPUT', 'SELECT', 'TEXTAREA'].includes(el.tagName) && r.height < 72;
      boxes.push({ top: v.top, control, w: Math.round(r.width), h: Math.round(r.height) });
    }
  }
  const cont = boxes.filter((b) => !b.control);
  const boxesFirstTwo = cont.filter((b) => b.top < vh * 2).length;
  const boxesPerScreen = +(cont.length / Math.max(1, pageH / vh)).toFixed(1);

  // ---- equal-weight rows: three or more siblings of the same width on one line
  const grids = [];
  for (const el of document.body.querySelectorAll('*')) {
    if (el.closest('footer, nav')) continue;
    const kids = [...el.children].map((k) => ({ k, v: vis(k) })).filter((x) => x.v && x.v.r.width >= 160 && x.v.r.height >= 140);
    if (kids.length < 3) continue;
    const rows = {};
    for (const x of kids) { const key = Math.round(x.v.top / 6); (rows[key] = rows[key] || []).push(x.v.r.width); }
    for (const ws of Object.values(rows)) {
      if (ws.length >= 3 && Math.max(...ws) / Math.min(...ws) < 1.06) { grids.push({ n: kids.length, across: ws.length, top: Math.round(kids[0].v.top) }); break; }
    }
  }

  // ---- sections: the page's top-level bands
  let host = document.body;
  for (let i = 0; i < 8; i++) {
    const big = [...host.children].map((k) => ({ k, v: vis(k) })).filter((x) => x.v && x.v.r.height > 80)
      .sort((a, b) => b.v.r.height - a.v.r.height);
    if (big.length && big[0].v.r.height > pageH * 0.6 && big[0].k.children.length > 0) host = big[0].k; else break;
  }
  const sections = [...host.children].map((k) => ({ k, v: vis(k) })).filter((x) => x.v && x.v.r.height >= 120 && x.v.r.width > vw * 0.5)
    .map((x) => ({ top: Math.round(x.v.top), h: Math.round(x.v.r.height) }));
  const hs = sections.map((s) => s.h);
  const mean = hs.reduce((a, b) => a + b, 0) / (hs.length || 1);
  const cv = hs.length > 1 ? Math.sqrt(hs.reduce((a, b) => a + (b - mean) ** 2, 0) / hs.length) / mean : 0;

  return {
    page_height: pageH, screens: +(pageH / vh).toFixed(1),
    type: {
      body_px: body, largest_first_screen_px: largestFold, largest_page_px: largestPage,
      display_to_body: +(largestFold / body).toFixed(1), headline_vw: +(100 * largestFold / vw).toFixed(1),
      sizes_first_screen: foldSizes, sizes_page: pageSizes, families,
      measure_chars: measure, centred_text_share: +centredShare.toFixed(2), headline_offset: +headOffset.toFixed(2),
    },
    edges_per_screen: edgesPerScreen, edges_worst: { count: worstEdges, frame: edgesPerScreen.indexOf(worstEdges) + 1 },
    dead_gaps: deadGaps, ruled: { lists: ruledLists, rows: ruledRows }, fonts_not_loaded: notLoaded,
    boxes: { first_two_screens: boxesFirstTwo, per_screen: boxesPerScreen },
    equal_rows: grids.length, equal_rows_detail: grids.slice(0, 12),
    sections: { count: sections.length, heights: hs, height_cv: +cv.toFixed(2) },
  };
}

// runs in a blank page with the screenshots drawn to a canvas
async function pixelReadings(page, foldB64, fullB64) {
  return page.evaluate(async ({ foldB64, fullB64, TILE, W, H }) => {
    const load = (b64) => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = 'data:image/png;base64,' + b64; });
    const tiles = (img) => {
      const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
      const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0);
      const cols = Math.floor(img.width / TILE), rows = Math.floor(img.height / TILE);
      const out = [];
      for (let r = 0; r < rows; r++) {
        const d = g.getImageData(0, r * TILE, cols * TILE, TILE).data; const row = [];
        for (let col = 0; col < cols; col++) {
          let s = 0, s2 = 0, n = 0;
          for (let y = 0; y < TILE; y += 2) for (let x = 0; x < TILE; x += 2) {
            const k = 4 * (y * cols * TILE + col * TILE + x);
            const l = 0.2126 * d[k] + 0.7152 * d[k + 1] + 0.0722 * d[k + 2]; s += l; s2 += l * l; n++;
          }
          const m = s / n; row.push({ m, sd: Math.sqrt(Math.max(0, s2 / n - m * m)) });
        }
        out.push(row);
      }
      return { cols, rows, t: out };
    };
    const largestRect = (grid, rows, cols) => { // maximal rectangle of true cells
      const h = new Array(cols).fill(0); let best = 0, rect = null;
      for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) h[c] = grid[r][c] ? h[c] + 1 : 0;
        const st = [];
        for (let c = 0; c <= cols; c++) {
          const cur = c < cols ? h[c] : 0;
          while (st.length && h[st[st.length - 1]] >= cur) {
            const top = st.pop(); const left = st.length ? st[st.length - 1] + 1 : 0; const area = h[top] * (c - left);
            if (area > best) { best = area; rect = { x: left, y: r - h[top] + 1, w: c - left, h: h[top] }; }
          }
          st.push(c);
        }
      }
      return { best, rect };
    };
    const comps = (grid, rows, cols, min) => {
      const seen = grid.map((r) => r.map(() => false)); let n = 0;
      for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
        if (!grid[r][c] || seen[r][c]) continue;
        let size = 0; const q = [[r, c]]; seen[r][c] = true;
        while (q.length) { const [y, x] = q.pop(); size++;
          for (const [dy, dx] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const yy = y + dy, xx = x + dx;
            if (yy >= 0 && yy < rows && xx >= 0 && xx < cols && grid[yy][xx] && !seen[yy][xx]) { seen[yy][xx] = true; q.push([yy, xx]); } } }
        if (size >= min) n++;
      }
      return n;
    };
    const QUIET = 8; // flat colour or a plain photographic backdrop counts as ground

    // ---- first screen
    const fi = await load(foldB64); const f = tiles(fi);
    const quiet = f.t.map((r) => r.map((x) => x.sd < QUIET));
    const nq = quiet.flat().filter(Boolean).length, all = f.rows * f.cols;
    const lr = largestRect(quiet, f.rows, f.cols);
    const busy = quiet.map((r) => r.map((x) => !x));
    let sx = 0, nb = 0; busy.forEach((r) => r.forEach((b, c) => { if (b) { sx += c + 0.5; nb++; } }));
    const fold = {
      empty_share: +(nq / all).toFixed(2),
      largest_quiet_rect: +(lr.best / all).toFixed(2),
      quiet_rect_at: lr.rect ? { x: lr.rect.x * TILE, y: lr.rect.y * TILE, w: lr.rect.w * TILE, h: lr.rect.h * TILE } : null,
      consolidation: +(nq ? lr.best / nq : 0).toFixed(2),
      masses: comps(busy.map((r, y) => r.map((b, x) => b || (x > 0 && r[x - 1]) || (x < f.cols - 1 && r[x + 1]) || (y > 0 && busy[y - 1][x]) || (y < f.rows - 1 && busy[y + 1][x]))), f.rows, f.cols, 14),
      centroid_x: +(nb ? sx / nb / f.cols : 0.5).toFixed(2),
    };

    // ---- whole page
    const pi = await load(fullB64); const p = tiles(pi);
    const perScreen = Math.round(H / TILE); const frames = [];
    for (let r0 = 0; r0 < p.rows; r0 += perScreen) {
      const rows = p.t.slice(r0, r0 + perScreen); if (rows.length < perScreen / 3) break;
      const flat = rows.flat();
      const med = flat.map((x) => x.m).sort((a, b) => a - b)[Math.floor(flat.length / 2)];
      frames.push({ value: +(med / 255).toFixed(2), density: +(flat.filter((x) => x.sd >= QUIET).length / flat.length).toFixed(2) });
    }
    const rng = (a) => +(Math.max(...a) - Math.min(...a)).toFixed(2);
    // quiet horizontal bands = the pauses between things
    const rowQuiet = p.t.map((r) => r.filter((x) => x.sd < QUIET).length / r.length >= 0.97);
    const gaps = []; let run = 0;
    for (let r = 0; r <= p.rows; r++) { if (r < p.rows && rowQuiet[r]) run++; else { if (run * TILE >= 48) gaps.push(run * TILE); run = 0; } }
    const sorted = [...gaps].sort((a, b) => a - b); const med = sorted.length ? sorted[Math.floor(sorted.length / 2)] : 0;
    const gm = gaps.reduce((a, b) => a + b, 0) / (gaps.length || 1);
    const gcv = gaps.length > 1 ? Math.sqrt(gaps.reduce((a, b) => a + (b - gm) ** 2, 0) / gaps.length) / gm : 0;
    // ground changes: how often the page's background value jumps
    const rowBg = p.t.map((r) => { const e = [r[0], r[1], r[r.length - 2], r[r.length - 1]].filter((x) => x.sd < QUIET); return e.length ? e.reduce((a, x) => a + x.m, 0) / e.length : null; });
    for (let r = 1; r < p.rows; r++) if (rowBg[r] == null) rowBg[r] = rowBg[r - 1]; if (rowBg[0] == null) rowBg[0] = rowBg.find((x) => x != null) ?? 255;
    let bands = 0, cur = rowBg[0], held = 0;
    for (let r = 1; r < p.rows; r++) {
      if (Math.abs(rowBg[r] - cur) > 18) { held++; if (held * TILE >= 120) { bands++; cur = rowBg[r]; held = 0; } } else held = 0;
    }
    const pageR = {
      frames, value_range: rng(frames.map((x) => x.value)), density_range: rng(frames.map((x) => x.density)),
      pauses_px: gaps, pause_cv: +gcv.toFixed(2), pause_max_over_median: med ? +(Math.max(...gaps) / med).toFixed(1) : 0,
      ground_changes: bands,
    };

    // ---- pictures for the eye: squint and strip
    const sq = document.createElement('canvas'); sq.width = W / 2; sq.height = H / 2; sq.id = 'squint';
    const sg = sq.getContext('2d'); sg.filter = 'grayscale(1) blur(6px)'; sg.drawImage(fi, 0, 0, W / 2, H / 2);
    const n = Math.max(1, Math.ceil((pi.height - H / 3) / H)), fw = 288, fh = 180, pad = 10, per = 8;
    const st = document.createElement('canvas'); st.id = 'strip';
    st.width = pad + Math.min(n, per) * (fw + pad); st.height = pad + Math.ceil(n / per) * (fh + pad + 16);
    const g2 = st.getContext('2d'); g2.fillStyle = '#777'; g2.fillRect(0, 0, st.width, st.height); g2.font = '12px sans-serif';
    for (let i = 0; i < n; i++) {
      const x = pad + (i % per) * (fw + pad), y = pad + Math.floor(i / per) * (fh + pad + 16);
      const sh = Math.min(H, pi.height - i * H);
      g2.fillStyle = '#555'; g2.fillRect(x, y, fw, fh);
      g2.drawImage(pi, 0, i * H, W, sh, x, y, fw, fh * sh / H);
      g2.fillStyle = '#fff'; g2.fillText(String(i + 1), x + 2, y + fh + 13);
    }
    document.body.style.margin = '0'; document.body.append(sq, st);
    return { fold, page: pageR };
  }, { foldB64, fullB64, TILE, W, H });
}

// What each reading is for, with ranges seen on reference pages (references/readings.md).
const REF = {
  'fold.empty_share': 'how much is quiet; says little alone',
  'fold.largest_quiet_rect': 'composed first screens: 0.17-0.45 of the screen; centred stacks: 0.08-0.14',
  'fold.consolidation': 'composed: 0.25-0.45; centred stacks: 0.13-0.18',
  'fold.masses': 'lumps after merging near things; check against the squint',
  'fold.centroid_x': '0.45-0.55 is centred',
  'type.display_to_body': 'a stance: 1 (one size), 3-6 (calm headline), 10+ (two sizes far apart)',
  'type.sizes_first_screen': 'two to five on the pages studied; fewer is stronger',
  'type.headline_offset': '0 is a centred headline; -0.2 hangs left',
  'boxes.first_two_screens': 'for each, ask whether distance alone would group it',
  'equal_rows': 'rows of three or more equal items; true peers only',
  'page.value_range': 'light-to-dark travel of the ground',
  'page.density_range': 'open-to-dense travel; under 0.15 is one texture throughout',
  'page.pause_max_over_median': 'under 1.7 every gap is the same; verify big gaps by eye',
  'page.ground_changes': 'reference pages: 0-5; each change is a place to stop reading',
  'sections.height_cv': 'under 0.3 the sections are near-equal heights',
  'edges_per_screen': 'two or three on most screens',
  'edges_worst': 'five or more: go to that frame',
  'ruled': 'rows on an even pitch rarely need a rule each',
  'type.centred_text_share': 'share of text set centred',
};

(async () => {
  let [target, out] = process.argv.slice(2);
  if (!target || !out) { console.error('usage: node look.js <url | file> <outPrefix>'); process.exit(2); }
  if (!/^[a-z]+:\/\//i.test(target)) target = 'file://' + path.resolve(target);
  const ua = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';
  const b = await chromium.launch();
  const open = async (vp, dsf) => {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: dsf, userAgent: ua, reducedMotion: 'reduce' });
    const p = await ctx.newPage();
    try { await p.goto(target, { waitUntil: 'load', timeout: 45000 }); } catch (e) { console.error('goto:', e.message.split('\n')[0]); }
    await p.waitForTimeout(2500);
    for (const t of ['Accept all', 'Accept All', 'Accept', 'I agree', 'Got it', 'Allow all', 'OK']) {
      try { const el = p.getByRole('button', { name: t, exact: true }).first(); if (await el.isVisible({ timeout: 250 })) { await el.click({ timeout: 1000 }); break; } } catch {}
    }
    await p.waitForTimeout(500);
    return { ctx, p };
  };

  const d = await open({ width: W, height: H }, 1);
  const foldBuf = await d.p.screenshot({ path: `${out}-fold.png` });
  await d.p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight && y < 14000; y += 700) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 120)); } scrollTo(0, 0); });
  await d.p.waitForTimeout(600);
  const dom = await d.p.evaluate(domReadings);
  const h = Math.min(dom.page_height, CAP);
  const fullBuf = await d.p.screenshot({ path: `${out}-full.png`, fullPage: true, clip: { x: 0, y: 0, width: W, height: h } });
  fs.writeFileSync(`${out}-text.txt`, (await d.p.title()) + '\n' + d.p.url() + '\n\n' + (await d.p.evaluate(() => document.body.innerText.slice(0, 30000))));
  await d.ctx.close();

  const m = await open({ width: 390, height: 844 }, 2);
  await m.p.screenshot({ path: `${out}-mobile.png` });
  const overflow = await m.p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  const phone = await m.p.evaluate(() => {
    const shown = (el) => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 2 && r.height > 2 && s.visibility !== 'hidden' && s.display !== 'none' && r.top < innerHeight && r.left < innerWidth && r.right > 0; };
    const head = document.querySelector('header, [role=banner]') || document.querySelector('nav');
    if (!head) return { header_px: null, links_visible: 0, menu_control: false };
    let bottom = head.getBoundingClientRect().bottom;
    const prev = head.previousElementSibling; // an announcement bar above the header counts
    const top = prev && shown(prev) ? Math.min(prev.getBoundingClientRect().top, head.getBoundingClientRect().top) : head.getBoundingClientRect().top;
    const links = [...head.querySelectorAll('a')].filter(shown).length;
    const menu = [...head.querySelectorAll('button, summary, [aria-expanded], [role=button]')].filter(shown)
      .some((el) => /menu|nav|more/i.test((el.getAttribute('aria-label') || '') + ' ' + el.textContent) || el.hasAttribute('aria-expanded') || el.tagName === 'SUMMARY');
    const nav = head.matches('nav') ? head : head.querySelector('nav');
    const scrolls = !!nav && nav.scrollWidth > nav.clientWidth + 8 && /auto|scroll/.test(getComputedStyle(nav).overflowX);
    return { header_px: Math.round(bottom - top), links_visible: links, menu_control: menu || scrolls };
  });
  await m.ctx.close();

  const lab = await (await b.newContext({ viewport: { width: 2400, height: 1200 } })).newPage();
  await lab.setContent('<body></body>');
  const px = await pixelReadings(lab, foldBuf.toString('base64'), fullBuf.toString('base64'));
  await lab.locator('#squint').screenshot({ path: `${out}-squint.png` });
  await lab.locator('#strip').screenshot({ path: `${out}-strip.png` });
  await b.close();

  const readings = { target, ...dom, fold: px.fold, page: px.page, mobile_overflow_px: overflow, phone, capture_cut_at_px: dom.page_height > CAP ? CAP : null };
  fs.writeFileSync(`${out}-readings.json`, JSON.stringify(readings, null, 1));

  const get = (k) => k.split('.').reduce((o, x) => (o == null ? o : o[x]), readings);
  const line = (k, label) => console.log(`  ${label.padEnd(34)} ${String(JSON.stringify(get(k))).padEnd(22)} ${REF[k] ? '· ' + REF[k] : ''}`);
  console.log(`\n${target}\n  ${readings.screens} screens, ${readings.sections.count} sections\n\nFIRST SCREEN (look at ${path.basename(out)}-squint.png)`);
  line('fold.empty_share', 'empty share');
  line('fold.largest_quiet_rect', 'largest quiet rectangle');
  line('fold.consolidation', 'consolidation');
  line('fold.masses', 'masses');
  line('fold.centroid_x', 'centre of mass, x');
  line('type.display_to_body', 'display : body');
  line('type.sizes_first_screen', 'type sizes');
  line('type.headline_offset', 'headline offset from centre');
  console.log(`\nWHOLE PAGE (look at ${path.basename(out)}-strip.png)`);
  console.log(`  value by frame                     ${readings.page.frames.map((f) => f.value.toFixed(1)).join(' ')}`);
  console.log(`  density by frame                   ${readings.page.frames.map((f) => f.density.toFixed(1)).join(' ')}`);
  line('page.value_range', 'value range');
  line('page.density_range', 'density range');
  line('page.pause_max_over_median', 'longest pause : median pause');
  line('page.ground_changes', 'ground changes');
  line('sections.height_cv', 'section height variation');
  console.log('\nGROUPING');
  line('boxes.first_two_screens', 'boxes, first two screens');
  line('boxes.per_screen', 'boxes per screen');
  line('equal_rows', 'rows of equal items');
  line('edges_per_screen', 'left edges per screen');
  line('edges_worst', 'most left edges in one frame');
  line('ruled', 'lists with a rule on every row');
  line('type.centred_text_share', 'centred text share');
  line('type.measure_chars', 'characters per line');
  line('type.families', 'type families');
  if (readings.fonts_not_loaded.length) console.log(`  FONTS NOT LOADED                   ${readings.fonts_not_loaded.join(', ')}`);
  console.log(`\nGAPS (bands of a third of a screen or more with nothing in them; name what each one frames)`);
  if (!readings.dead_gaps.length) console.log('  none');
  for (const g of readings.dead_gaps) console.log(`  frame ${g.frame}: ${g.height_px}px empty from ${g.from_px}px`);
  console.log(`\nPHONE (look at ${path.basename(out)}-mobile.png)`);
  console.log(`  sideways overflow                  ${overflow}px`);
  console.log(`  header height                      ${phone.header_px}px ${phone.header_px > 80 ? '· over 80: rebuild as one row' : ''}`);
  console.log(`  links shown / menu or scrolling row ${phone.links_visible} / ${phone.menu_control}`);
  if (readings.capture_cut_at_px) console.log(`\nNOTE: the page is ${readings.page_height}px tall; full capture and strip stop at ${CAP}px.`);
})();
