// The "Try it live" prompt: runs the real SQLite 3.55.0 WebAssembly build (sqlite-wasm-3550000.zip from sqlite.org,
// SHA3-256 68eef3b3...a013b6a) inside the page. Nothing loads until the visitor presses Run.
// The .wasm is carried as base64 in sqlite3-wasm.js so the page also works opened from disk.
(function () {
  document.documentElement.classList.add('js');
  var form = document.getElementById('shell');
  if (!form) return;
  var out = document.getElementById('shell-out');
  var sql = document.getElementById('shell-sql');
  var btn = document.getElementById('shell-run');
  var db = null, loading = null;

  function load(src) {
    return new Promise(function (ok, fail) {
      var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = fail; document.head.appendChild(s);
    });
  }
  function engine() {
    if (db) return Promise.resolve(db);
    if (loading) return loading;
    out.textContent = 'Loading SQLite 3.55.0 for WebAssembly…';
    loading = load('assets/sqlite3-wasm.js').then(function () {
      var bin = Uint8Array.from(atob(window.SQLITE_WASM_B64), function (c) { return c.charCodeAt(0); });
      var realFetch = window.fetch;
      window.fetch = function (u, o) {
        if (String(u).indexOf('sqlite3.wasm') !== -1) return Promise.resolve(new Response(bin, { headers: { 'Content-Type': 'application/wasm' } }));
        return realFetch.apply(this, arguments);
      };
      return load('assets/sqlite3.js').then(function () { return window.sqlite3InitModule({ print: function () {}, printErr: function () {} }); })
        .then(function (sqlite3) { window.fetch = realFetch; db = new sqlite3.oo1.DB(':memory:', 'c'); return db; });
    });
    return loading;
  }
  function esc(v) { return v === null ? 'NULL' : String(v); }
  function show(rows, cols) {
    out.textContent = '';
    if (!cols.length) { out.textContent = 'Done.'; return; }
    if (!rows.length) { out.textContent = 'No rows.'; return; }
    var t = document.createElement('table'), h = t.insertRow();
    cols.forEach(function (c) { var th = document.createElement('th'); th.scope = 'col'; th.textContent = c; h.appendChild(th); });
    rows.slice(0, 50).forEach(function (r) { var tr = t.insertRow(); r.forEach(function (v) { tr.insertCell().textContent = esc(v); }); });
    out.appendChild(t);
    if (rows.length > 50) { var m = document.createElement('p'); m.textContent = (rows.length - 50) + ' more rows not shown.'; out.appendChild(m); }
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    btn.setAttribute('aria-disabled', 'true'); btn.disabled = true;
    engine().then(function (d) {
      var rows = [], cols = [];
      d.exec({ sql: sql.value, rowMode: 'array', resultRows: rows, columnNames: cols });
      show(rows, cols);
    }).catch(function (err) {
      out.textContent = '';
      var p = document.createElement('span'); p.className = 'err';
      p.textContent = (err && err.message) ? 'Error: ' + err.message.replace(/^SQLITE_ERROR: sqlite3 result code \d+: /, '') : 'The engine could not load here. Try it in SQLite Fiddle.';
      out.appendChild(p);
    }).then(function () { btn.disabled = false; btn.removeAttribute('aria-disabled'); });
  });
  sql.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); form.requestSubmit(); }
  });
})();

// Sponsors appear in a different order on each visit, as on sqlite.org.
(function () {
  var ul = document.getElementById('sponsor-logos'); if (!ul) return;
  var items = Array.prototype.slice.call(ul.children);
  items.map(function (li) { return [Math.random(), li]; }).sort(function (a, b) { return a[0] - b[0]; }).forEach(function (p) { ul.appendChild(p[1]); });
})();
