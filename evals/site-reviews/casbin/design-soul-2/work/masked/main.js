// Apache Casbin home concept. Everything here is progressive: without it the page shows ACL, Golang and "applications".
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // The rotating word, as on casbin.apache.org (words from the site's own script).
  const rotor = document.getElementById('rotor');
  const words = ['applications', 'clouds', 'web apps', 'AI gateway', 'MCP'];
  if (rotor && !reduce) {
    let w = 0;
    const caret = '<span class="caret" aria-hidden="true"></span>';
    const type = (text, i = 0) => { rotor.innerHTML = text.slice(0, i) + caret; if (i < text.length) setTimeout(() => type(text, i + 1), 70); else setTimeout(next, 2200); };
    const next = () => { w = (w + 1) % words.length; type(words[w]); };
    setTimeout(next, 2600);
  }

  // ACL / RBAC: the model file gains or loses its role storey (models verbatim from How It Works and Model Syntax).
  const role = document.getElementById('role'), matcher = document.getElementById('matcher'), src = document.getElementById('model-src');
  const models = {
    acl: { m: 'm = r.sub == p.sub && r.obj == p.obj && r.act == p.act', src: 'The minimal ACL model, from <a href="https://casbin.apache.org/docs/how-it-works/">How It Works</a>' },
    rbac: { m: 'm = g(r.sub, p.sub) && r.obj == p.obj && r.act == p.act', src: 'The RBAC model, from <a href="https://casbin.apache.org/docs/syntax-for-models/">Model Syntax</a>' },
  };
  document.querySelectorAll('input[name="model"]').forEach((r) => r.addEventListener('change', () => {
    const k = r.value; matcher.textContent = models[k].m; src.innerHTML = models[k].src;
    if (k === 'rbac') { role.hidden = false; role.classList.remove('rise'); void role.offsetWidth; role.classList.add('rise'); }
    else { role.hidden = true; }
  }));

  // Use Apache Casbin with ___: the real NewEnforcer line from Get Started for the nine languages that publish one.
  const calls = {
    go: 'e, err := productx.NewEnforcer("§", "path/to/policy.csv")',
    java: 'Enforcer e = new Enforcer("§", "path/to/policy.csv");',
    node: "const e = await newEnforcer('§', 'path/to/policy.csv');",
    php: '$e = new Enforcer("§", "path/to/policy.csv");',
    python: 'e = productx.Enforcer("§", "path/to/policy.csv")',
    dotnet: 'var e = new Enforcer("§", "path/to/policy.csv");',
    cpp: 'productx::Enforcer e("§", "path/to/policy.csv");',
    rust: 'let mut e = Enforcer::new("§", "path/to/policy.csv").await?;',
    lua: 'local e = Enforcer:new("§", "path/to/policy.csv")',
  };
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const fill = document.getElementById('lang-fill'), code = document.getElementById('call-code'), repo = document.getElementById('call-repo'), csrc = document.getElementById('call-src');
  const pick = (b) => {
    document.querySelectorAll('.marks button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    const name = b.dataset.name, line = calls[b.dataset.lang];
    fill.textContent = name;
    repo.href = b.dataset.href; repo.textContent = `Open the ${name} repository`;
    if (line) {
      code.innerHTML = '<code>' + esc(line).replace('§', '<mark>path/to/model.conf</mark>') + '</code>';
      csrc.hidden = false;
    } else {
      code.innerHTML = `<span class="none">The ${esc(name)} implementation is in its repository.</span>`;
      csrc.hidden = true;
    }
  };
  document.querySelectorAll('.marks button').forEach((b) => { b.addEventListener('click', () => pick(b)); b.addEventListener('mouseenter', () => pick(b)); });

  // Theme: system, then the visitor's choice, kept.
  const root = document.documentElement, tbtn = document.getElementById('theme');
  const label = () => tbtn.setAttribute('aria-label', `Switch between dark and light mode (currently ${root.dataset.theme || 'system'} mode)`);
  tbtn.addEventListener('click', () => {
    const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    root.dataset.theme = dark ? 'light' : 'dark';
    try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
    label();
  });
  label();

  // Search: Ctrl K / Cmd K focuses it, as on the live site.
  const q = document.getElementById('q');
  addEventListener('keydown', (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); q.closest('.search').classList.add('expand'); q.focus(); } });
  q.closest('.search').addEventListener('click', () => { q.closest('.search').classList.add('expand'); q.focus(); });

  // Small-screen menu.
  const menu = document.getElementById('menu'), nav = document.querySelector('.nav');
  menu.addEventListener('click', () => { const o = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', String(o)); });

  // The owner's original hero picture in the same slot: add ?orig to the URL.
  if (location.search.includes('orig')) { const i = document.getElementById('hero-img'); i.closest('picture').querySelector('source').remove(); i.src = 'assets/orig/background.png'; }
})();
