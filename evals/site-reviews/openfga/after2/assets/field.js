/* The field: OpenFGA's dot-and-link pattern, drawn from data.
   Unlabelled dots and links are generative (new seed per load), as on openfga.dev.
   Labelled dots and links are relationship tuples quoted from the OpenFGA docs. */
(function () {
  var NS = 'http://www.w3.org/2000/svg';

  function rng(seed) {
    var s = seed >>> 0 || 1;
    return function () { s ^= s << 13; s >>>= 0; s ^= s >> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
  }
  function hex(c) { c = c.trim().replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(c.substr(i, 2), 16); }); }
  function mix(a, b, t) { return 'rgb(' + a.map(function (v, i) { return Math.round(v + (b[i] - v) * t); }).join(',') + ')'; }
  function el(name, attrs, parent) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }

  function Field(svg, opts) {
    this.svg = svg; this.o = opts; this.timer = null; this.paused = false;
    this.reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    this.draw();
  }

  Field.prototype.draw = function () {
    var svg = this.svg, o = this.o;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var box = svg.getBoundingClientRect();
    var W = Math.round(box.width), H = Math.round(box.height);
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    var narrow = W < 700;
    var p = narrow ? (o.pitchNarrow || 34) : (o.pitch || 54);
    var r = p * 0.31, lw = p * 0.3;
    var cols = Math.floor((W - p * 0.2) / p), rows = Math.floor((H - p * 0.2) / p);
    var ox = (W - (cols - 1) * p) / 2, oy = (H - (rows - 1) * p) / 2;
    var cs = getComputedStyle(svg);
    var A = hex(cs.getPropertyValue('--field-a') || '#79ed83');
    var B = hex(cs.getPropertyValue('--field-b') || '#20f1f5');
    var G = hex(cs.getPropertyValue('--field-ground') || '#272b33');
    var dim = parseFloat(cs.getPropertyValue('--field-dim')) || 0;
    var rand = rng(o.seed != null ? o.seed : (Date.now() & 0xffffffff));
    var self = this;
    this.geo = { p: p, r: r, cols: cols, rows: rows, ox: ox, oy: oy, W: W, H: H };

    function cx(c) { return ox + c * p; }
    function cy(rw) { return oy + rw * p; }
    function lerp(a, b, t) { return a.map(function (v, i) { return v + (b[i] - v) * t; }); }
    function colour(c, k) { return mix(lerp(A, B, cols > 1 ? c / (cols - 1) : 0), G, k || 0); }

    var removed = {}, used = {};
    var key = function (c, rw) { return c + ',' + rw; };
    var svgBox = box;
    function clearRect(x0, y0, x1, y1, pad) {
      pad = pad == null ? 6 : pad;
      for (var c = 0; c < cols; c++) for (var rw = 0; rw < rows; rw++) {
        var x = cx(c), y = cy(rw);
        if (x + r + pad > x0 && x - r - pad < x1 && y + r + pad > y0 && y - r - pad < y1) removed[key(c, rw)] = true;
      }
    }
    (o.clear || []).forEach(function (n) {
      if (!n || !n.getClientRects().length) return;
      var b = n.getBoundingClientRect();
      clearRect(b.left - svgBox.left, b.top - svgBox.top, b.right - svgBox.left, b.bottom - svgBox.top, 10);
    });

    var gDots = el('g', { class: 'f-dots' }, svg);
    var gDeco = el('g', { class: 'f-deco' }, svg);
    var gData = el('g', { class: 'f-data' }, svg);
    var gPath = el('g', { class: 'f-path' }, svg);
    var gText = el('g', { class: 'f-text' }, svg);

    // data nodes
    var layout = narrow ? (o.nodesNarrow || o.nodes) : o.nodes;
    var nodes = {};
    (layout || []).forEach(function (n) {
      var c = Math.max(0, Math.min(cols - 1, Math.round((n.fx * W - ox) / p)));
      var rw = Math.max(0, Math.min(rows - 1, Math.round((n.fy * H - oy) / p)));
      nodes[n.id] = { c: c, r: rw, n: n };
    });
    function route(a, b) {
      var cells = [[a.c, a.r]], c = a.c, rw = a.r;
      while (c !== b.c || rw !== b.r) {
        var dc = Math.sign(b.c - c), dr = Math.sign(b.r - rw);
        var adx = Math.abs(b.c - c), ady = Math.abs(b.r - rw);
        if (adx > ady) dr = (adx - ady) > 0 && ady === 0 ? 0 : dr;
        if (ady > adx) dc = adx === 0 ? 0 : dc;
        if (adx > ady && ady > 0 && cells.length > 1 && (cells.length % 2)) dr = 0;
        c += dc; rw += dr; cells.push([c, rw]);
      }
      return cells;
    }
    var edges = (o.edges || []).filter(function (e) { return nodes[e.from] && nodes[e.to]; });
    edges.forEach(function (e) {
      e.cells = route(nodes[e.from], nodes[e.to]);
      e.cells.forEach(function (q) { used[key(q[0], q[1])] = 'data'; delete removed[key(q[0], q[1])]; });
    });

    // labels for nodes, then clear dots under them
    var labelEls = [];
    Object.keys(nodes).forEach(function (id) {
      var N = nodes[id], n = N.n, x = cx(N.c), y = cy(N.r);
      var side = n.side || 'r';
      var t = el('text', { class: 'f-label', x: side === 'r' ? x + r + 10 : x - r - 10, y: side === 'b' ? y + r + 22 : side === 't' ? y - r - 12 : y + 5, 'text-anchor': side === 'r' ? 'start' : side === 'l' ? 'end' : 'middle' }, gText);
      t.textContent = n.label || id;
      labelEls.push(t);
    });
    edges.forEach(function (e) {
      if (e.hideLabel) return;
      var m = e.cells[Math.floor((e.cells.length - 1) / 2)], m2 = e.cells[Math.min(e.cells.length - 1, Math.floor((e.cells.length - 1) / 2) + 1)];
      var x = (cx(m[0]) + cx(m2[0])) / 2, y = (cy(m[1]) + cy(m2[1])) / 2;
      var t = el('text', { class: 'f-rel', x: x + (e.dx || 0) * p, y: y + 5 + (e.dy || 0) * p, 'text-anchor': 'middle' }, gText);
      t.textContent = e.rel;
      e.labelEl = t;
      labelEls.push(t);
    });
    labelEls.forEach(function (t) {
      var b = t.getBBox();
      clearRect(b.x - 6, b.y - 4, b.x + b.width + 6, b.y + b.height + 4, 4);
    });
    // labels need their own ground so data links can pass under them
    labelEls.forEach(function (t) {
      var b = t.getBBox();
      var bg = el('rect', { class: 'f-label-ground', x: b.x - 6, y: b.y - 3, width: b.width + 12, height: b.height + 6, rx: 4 });
      gText.insertBefore(bg, t);
    });
    Object.keys(nodes).forEach(function (id) { delete removed[key(nodes[id].c, nodes[id].r)]; used[key(nodes[id].c, nodes[id].r)] = 'node'; });
    edges.forEach(function (e) { e.cells.forEach(function (q) { delete removed[key(q[0], q[1])]; }); });

    // dots
    var dotEls = {};
    for (var c = 0; c < cols; c++) for (var rw = 0; rw < rows; rw++) {
      var k = key(c, rw);
      if (removed[k]) continue;
      var isData = !!used[k];
      var d = el('circle', { cx: cx(c), cy: cy(rw), r: r, fill: colour(c, isData ? 0 : dim), class: isData ? 'f-dot is-data' : 'f-dot' }, gDots);
      d.style.setProperty('--d', ((c + rw) * 18) + 'ms');
      dotEls[k] = d;
    }
    // data links and node rings
    edges.forEach(function (e) {
      var pts = e.cells.map(function (q) { return cx(q[0]) + ',' + cy(q[1]); }).join(' ');
      e.line = el('polyline', { points: pts, class: 'f-link is-data', stroke: colour(Math.round((e.cells[0][0] + e.cells[e.cells.length - 1][0]) / 2), 0), 'stroke-width': lw, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, gData);
    });
    Object.keys(nodes).forEach(function (id) {
      var N = nodes[id];
      N.ring = el('circle', { cx: cx(N.c), cy: cy(N.r), r: r + 6, class: 'f-ring' }, gData);
    });

    // decorative links: short walks like the original pattern
    var dirs = [[1, 0], [0, 1], [1, 1], [-1, 1]];
    function free(c, rw) {
      var k = key(c, rw);
      if (!(c >= 0 && rw >= 0 && c < cols && rw < rows) || removed[k] || used[k]) return false;
      for (var i = -1; i <= 1; i++) for (var j = -1; j <= 1; j++) { var u = used[key(c + i, rw + j)]; if (u === 'data' || u === 'node') return false; }
      return true;
    }
    function addWalk(cls) {
      for (var tries = 0; tries < 40; tries++) {
        var c = Math.floor(rand() * cols), rw = Math.floor(rand() * rows);
        if (!free(c, rw)) continue;
        var len = 1 + Math.floor(rand() * 3), cells = [[c, rw]];
        for (var i = 0; i < len; i++) {
          var d = dirs[Math.floor(rand() * dirs.length)];
          var nc = cells[cells.length - 1][0] + d[0], nr = cells[cells.length - 1][1] + d[1];
          if (!free(nc, nr) || cells.some(function (q) { return q[0] === nc && q[1] === nr; })) break;
          cells.push([nc, nr]);
        }
        if (cells.length < 2) continue;
        cells.forEach(function (q) { used[key(q[0], q[1])] = 'deco'; });
        var pts = cells.map(function (q) { return cx(q[0]) + ',' + cy(q[1]); }).join(' ');
        var line = el('polyline', { points: pts, class: 'f-link ' + (cls || ''), stroke: colour(cells[0][0], dim), 'stroke-width': lw, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, gDeco);
        line._cells = cells;
        return line;
      }
      return null;
    }
    var n = Math.round(cols * rows * (o.density || 0.05));
    this.deco = [];
    for (var i = 0; i < n; i++) { var w = addWalk(); if (w) this.deco.push(w); }
    this.addWalk = addWalk; this.used = used; this.key = key;

    // the check path
    this.nodes = nodes; this.edges = edges; this.gPath = gPath; this.cx = cx; this.cy = cy;
    this.checks = narrow ? (o.checksNarrow || o.checks) : o.checks;
    svg.classList.add('is-drawn');
    if (this.checks && this.checks.length) this.showCheck(this.checkIndex || 0);
    this.live();
  };

  Field.prototype.showCheck = function (i) {
    var self = this, ch = this.checks[i % this.checks.length];
    this.checkIndex = i % this.checks.length;
    while (this.gPath.firstChild) this.gPath.removeChild(this.gPath.firstChild);
    this.edges.forEach(function (e) { e.line.classList.remove('is-lit'); if (e.labelEl) e.labelEl.classList.remove('is-lit'); });
    Object.keys(this.nodes).forEach(function (id) { self.nodes[id].ring.classList.remove('is-lit', 'is-end'); });
    var pts = [];
    (ch.path || []).forEach(function (ei, j) {
      var e = self.edges.filter(function (x) { return x.id === ei; })[0];
      if (!e) return;
      e.line.classList.add('is-lit'); if (e.labelEl) e.labelEl.classList.add('is-lit');
      e.cells.forEach(function (q, k) { if (j === 0 || k > 0) pts.push([self.cx(q[0]), self.cy(q[1])]); });
    });
    if (self.nodes[ch.user]) self.nodes[ch.user].ring.classList.add('is-lit');
    if (self.nodes[ch.object]) self.nodes[ch.object].ring.classList.add('is-lit', 'is-end');
    if (this.o.onCheck) this.o.onCheck(ch, this.checkIndex);
    if (pts.length > 1 && !this.reduce) {
      var pulse = el('circle', { r: this.geo.r * 0.55, class: 'f-pulse', cx: 0, cy: 0 }, this.gPath);
      var seg = [], total = 0;
      for (var k = 1; k < pts.length; k++) { var L = Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]); seg.push(L); total += L; }
      var t0 = null, dur = Math.max(1400, total * 4);
      var step = function (ts) {
        if (!pulse.isConnected) return;
        if (self.paused) { t0 = null; requestAnimationFrame(step); return; }
        if (t0 == null) t0 = ts;
        var d = ((ts - t0) % (dur + 900)) / dur; if (d > 1) d = 1;
        var at = d * total, k = 0;
        while (k < seg.length - 1 && at > seg[k]) { at -= seg[k]; k++; }
        var f = seg[k] ? Math.min(1, at / seg[k]) : 0;
        var x = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f, y = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f;
        pulse.setAttribute('transform', 'translate(' + x + ' ' + y + ')');
        requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }
  };

  // alive: one decorative link at a time dissolves and another forms elsewhere
  Field.prototype.live = function () {
    var self = this;
    clearInterval(this.timer);
    if (this.reduce) return;
    this.timer = setInterval(function () {
      if (self.paused || document.hidden || !self.deco.length) return;
      var i = Math.floor(Math.random() * self.deco.length), old = self.deco[i];
      old.classList.add('is-leaving');
      setTimeout(function () { if (old._cells) old._cells.forEach(function (q) { delete self.used[self.key(q[0], q[1])]; }); old.remove(); }, 700);
      var w = self.addWalk('is-arriving');
      if (w) { self.deco[i] = w; requestAnimationFrame(function () { requestAnimationFrame(function () { w.classList.remove('is-arriving'); }); }); }
    }, 900);
  };

  Field.prototype.pause = function (on) { this.paused = on; };

  window.OpenFGAField = Field;
})();
