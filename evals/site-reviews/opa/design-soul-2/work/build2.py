import html, re, json, base64, pathlib

ROOT = pathlib.Path("/home/user/design-soul/evals/site-reviews/opa")
OUT = ROOT / "after2" / "index.html"
home = (ROOT / "design-soul/captures/subject/home.html").read_text()
B = "https://www.openpolicyagent.org"
PLAY = "https://play.openpolicyagent.org/"

# Examples, verbatim from the site's Playground state links (policy, input).
EX = {}
for s in sorted(set(re.findall(r'state=([A-Za-z0-9+/=]+)', home))):
    d = json.loads(base64.b64decode(s))
    pkg = d["p"].split("\n")[0].split()[1]
    EX[pkg] = dict(state=s, p=d["p"].rstrip("\n").replace("\t", "    "), i=d["i"])
assert set(EX) == {"application.authz", "envoy.http.public", "kubernetes.validating.existence", "coding.tools"}

# Outputs exactly as printed on the site.
OUTS = {
    "application.authz": '{\n  "allow": false\n}',
    "envoy.http.public": "true",
    "kubernetes.validating.existence": '[\n  "Costcenter must start `cccode-`; found `engineering`"\n]',
    "coding.tools": '[\n  "Tool Bash is not allowed",\n  "WebFetch can only load from HTTPS URLs"\n]',
}

# Hero snippet and its input, verbatim from the site.
PAY_P = '''# Run your first Rego policy!
package payments

default allow := false

allow if {
    input.account.state == "open"
    input.user.risk_score in ["low", "medium"]
    input.transaction.amount <= 1000
}

# Open in the Rego Playground to see the full example.'''
PAY_I = '''{
  "account": {
    "state": "open"
  },
  "user": {
    "risk_score": "low"
  },
  "transaction": {
    "amount": 950
  }
}'''

KW = r"\b(package|default|if|some|contains|not|in|import|true|false)\b"

def rego(src):
    out = []
    for line in src.split("\n"):
        if line.lstrip().startswith("#"):
            out.append('<span class="c">' + html.escape(line) + "</span>"); continue
        parts = re.split(r'(\$?"(?:[^"\\]|\\.)*")', line)
        seg = []
        for i, p in enumerate(parts):
            if i % 2:
                seg.append('<span class="s">' + html.escape(p) + "</span>")
            else:
                seg.append(re.sub(KW, r'<span class="k">\1</span>', html.escape(p)))
        out.append("".join(seg))
    return "\n".join(out)

def js(src):
    e = html.escape(src, quote=False)
    return re.sub(r'("(?:[^"\\]|\\.)*")(\s*:)', r'<span class="key">\1</span>\2', e)

def plain(src):
    return html.escape(src, quote=False)

LOGOS = [("allstate","Allstate"),("atlassian","Atlassian"),("bankdata","bankdata"),("bloomberg","Bloomberg"),("bny","BNY"),("capital-one","Capital One"),("cisco","Cisco"),("goldman-sachs","Goldman Sachs"),("intuit","Intuit"),("marsh-mclennan","Marsh McLennan"),("pinterest","Pinterest"),("sugarcrm","SugarCRM"),("t-mobile","T-Mobile"),("tripadvisor","Tripadvisor"),("vodafone","Vodafone"),("zalando","Zalando")]

TABS = [
    ("api", "API", "application.authz",
     f'Applications can directly integrate with OPA using the <a href="{B}/ecosystem">SDKs</a> or <a href="{B}/docs/rest-api">REST API</a>. This is great when your application needs to make domain specific runtime decisions.',
     ""),
    ("envoy", "Envoy", "envoy.http.public",
     f'OPA has a <a href="{B}/docs/envoy">native integration</a> with the Envoy External Authorization API. This example shows a simple policy using the input document supplied from that API to authorize requests.',
     f'Browse more <a href="{PLAY}?example-group=envoy">Envoy Examples</a> on the playground.'),
    ("kubernetes", "Kubernetes", "kubernetes.validating.existence",
     "OPA can be used to control which Kubernetes resources can be created in a given cluster. By configuring the Kubernetes API to send admission requests to OPA, you can create custom policies to enforce your organization’s rules.",
     f'Browse more <a href="{PLAY}?example-group=kubernetes">Kubernetes Examples</a> on the playground.'),
    ("agents", "Agent Tool Calling", "coding.tools",
     "OPA lets you enforce fine-grained policies over which tools an AI agent can call, what parameters are permitted, and how those tools can be used.",
     f'<a href="{B}/docs/agent-tool-calling">Learn more about agent tool calling policy</a>'),
]

def tab_panel(i, t):
    slug, label, pkg, desc, more = t
    ex = EX[pkg]
    more_html = f'<p class="ex-more">{more}</p>' if more else ""
    return f'''<section class="ex" id="ex-{slug}" role="tabpanel" aria-labelledby="tab-{slug}" data-panel="{slug}">
      <h3 class="ex-title">{label}</h3>
      <p class="ex-desc">{desc}</p>
      <div class="ex-grid">
        <figure class="code code--policy"><figcaption>policy.rego</figcaption><pre tabindex="0"><code>{rego(ex["p"])}</code></pre></figure>
        <div class="ex-side">
          <figure class="code code--input"><figcaption>input.json</figcaption><pre tabindex="0"><code>{js(ex["i"])}</code></pre></figure>
          <figure class="code code--output"><figcaption>Output</figcaption><pre tabindex="0"><code>{plain(OUTS[pkg])}</code></pre></figure>
        </div>
      </div>
      <p class="ex-links"><a href="{PLAY}?state={ex["state"]}">Open in OPA Playground</a></p>
      {more_html}
    </section>'''

tabs_btns = "".join(
    f'<button type="button" role="tab" id="tab-{t[0]}" aria-controls="ex-{t[0]}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{t[1]}</button>'
    for i, t in enumerate(TABS))
panels = "\n".join(tab_panel(i, t) for i, t in enumerate(TABS))
logos = "\n".join(f'<li><img src="assets/adopters/{s}.svg" alt="{n}" width="140" height="40" loading="lazy"></li>' for s, n in LOGOS)

NAV = f'''<nav class="nav" aria-label="Main">
    <a class="wordmark" href="{B}/"><img src="assets/opa-logo.png" alt="" width="34" height="34">Open Policy Agent</a>
    <button type="button" class="nav-toggle" aria-expanded="false" aria-controls="nav-links">Menu</button>
    <ul class="nav-links" id="nav-links">
      <li><a href="{B}/docs">Docs</a></li>
      <li><details class="menu"><summary>Resources</summary><ul>
        <li><a href="{B}/security">Security</a></li><li><a href="{B}/support">Support</a></li><li><a href="{B}/community">Community</a></li><li><a href="{B}/survey">Survey</a></li><li><a href="{B}/blog">Blog</a></li></ul></details></li>
      <li><details class="menu"><summary>Projects</summary><ul>
        <li><a href="{B}/docs">OPA</a></li><li><a href="{B}/projects/regal">Regal</a></li><li><a href="https://open-policy-agent.github.io/gatekeeper/website/">OPA Gatekeeper</a></li><li><a href="https://www.conftest.dev">Conftest</a></li></ul></details></li>
      <li><a href="{B}/ecosystem">Ecosystem</a></li>
      <li><a href="{PLAY}">Play</a></li>
      <li><a href="https://github.com/open-policy-agent">GitHub</a></li>
      <li><a href="https://slack.openpolicyagent.org/">Slack</a></li>
    </ul>
  </nav>'''

page = f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Open Policy Agent - Homepage | Open Policy Agent</title>
<meta name="description" content="OPA is a policy engine that streamlines policy management across your stack for improved development, security and audit capability.">
<meta property="og:title" content="Open Policy Agent">
<meta property="og:image" content="assets/fjord-wide.webp">
<meta name="theme-color" content="#1d2c35">
<link rel="icon" href="assets/opa-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alegreya:wght@500;700&family=Hanken+Grotesk:wght@400;600&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="assets/fjord-wide.webp" media="(min-width: 44.0625rem)">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div class="notice" id="survey" role="region" aria-label="Announcement">
  <p>The 2026 OPA Community Survey is open - <a href="https://opa-survey.cncf.io/">We need your input</a></p>
  <button type="button" class="notice-close" aria-label="Close announcement" data-close="survey">Close</button>
</div>

<header class="hero">
  <picture class="hero-scene">
    <source media="(max-width: 44rem)" srcset="assets/fjord-tall.webp" width="900" height="1350">
    <img src="assets/fjord-wide.webp" width="1536" height="1024" alt="Illustration: a fjord at dusk, the mountains split into a light and a dark half like the OPA helmet, and a longhouse on the shore with every window lit.">
  </picture>
  {NAV}
  <div class="hero-body">
    <img class="hero-mark" src="assets/opa-logo.png" width="1024" height="1024" alt="The OPA helmet">
    <div class="hero-copy">
      <h1>Open Policy Agent</h1>
      <p class="lede">OPA is a policy engine that streamlines policy management across your stack for improved development, security and audit capability.</p>
      <div class="actions">
        <a class="btn btn--primary" href="{PLAY}">Play with Rego</a>
        <a class="btn btn--quiet" href="{B}/docs">Read the docs</a>
      </div>
    </div>
  </div>
</header>

<main id="main">
  <section class="first" aria-labelledby="first-h">
    <div class="container">
      <h2 id="first-h">Run your first Rego policy!</h2>
      <div class="split">
        <figure class="code code--input split-l"><figcaption>input.json</figcaption><pre tabindex="0"><code>{js(PAY_I)}</code></pre></figure>
        <figure class="code code--policy split-r"><figcaption>policy.rego</figcaption><pre tabindex="0"><code>{rego(PAY_P)}</code></pre></figure>
      </div>
      <p class="first-link"><a href="{PLAY}">Open in the Rego Playground to see the full example.</a></p>
    </div>
  </section>

  <section class="trust" aria-labelledby="trust-h">
    <div class="container">
      <p class="event">OPA at KubeCon + CloudNativeCon North America 2026 - <a href="{B}/events/2026-kubecon-na">See the schedule</a></p>
      <h2 id="trust-h">Open Policy Agent is a <a href="https://www.cncf.io/">Cloud Native Computing Foundation</a> Graduated project.</h2>
      <ul class="register" aria-label="Organisations shown on the Open Policy Agent site">
        {logos}
      </ul>
    </div>
  </section>

  <section class="values" aria-labelledby="values-h">
    <div class="values-grid">
      <div class="values-text">
        <h2 id="values-h" class="visually-hidden">Why OPA</h2>
        <p><strong>Developer Productivity:</strong> OPA helps teams focus on delivering business value by decoupling policy from application logic. Security &amp; platform teams centrally manage shared policies, while developer teams extend them as needed within the policy system.</p>
        <p><strong>Performance:</strong> Rego, our domain-specific policy language, is built for speed. By operating on pre-loaded, in-memory data, OPA acts as a fast policy decision point for your applications.</p>
        <p><strong>Audit &amp; Compliance:</strong> OPA generates comprehensive audit trails for every policy decision. This detailed history supports auditing and compliance efforts and enables decisions to be replayed for analysis or debugging.</p>
        <p class="video">Interested to see more? Checkout the <a href="https://www.youtube.com/watch?v=XtA-NKoJDaI">Maintainer Track Session</a> from KubeCon.</p>
      </div>
      <figure class="values-scene">
        <img src="assets/stones.webp" width="1400" height="933" loading="lazy" alt="Illustration: a row of standing stones along a shore at dusk, each split into a light and a dark half, carved with plain grooves.">
      </figure>
    </div>
  </section>

  <section class="examples" aria-labelledby="ex-h">
    <div class="container">
      <h2 id="ex-h">Context-aware, Expressive, Fast, Portable</h2>
      <p class="ex-intro">OPA is a general-purpose policy engine that unifies policy enforcement across the stack. OPA provides a high-level declarative language that lets you specify policy for a wide range of use cases. You can use OPA to enforce policies in applications, proxies, Kubernetes, CI/CD pipelines, API gateways, and more.</p>
      <div class="tabs" role="tablist" aria-label="Examples" hidden>{tabs_btns}</div>
      <div class="panels">
{panels}
      </div>
    </div>
  </section>

  <section class="hall" aria-labelledby="hall-h">
    <img class="hall-scene" src="assets/hall.webp" width="1536" height="1024" loading="lazy" alt="Illustration: the inside of a longhouse at night, a long table with empty benches, a hearth, shields on the walls and the door open onto the fjord.">
    <div class="container hall-doors">
      <h2 id="hall-h" class="visually-hidden">Community</h2>
      <a class="door" href="{PLAY}"><img src="assets/opa-logo.png" alt="" width="28" height="28"><b>Rego Playground</b><span>Write your first Rego Policy</span><em>Play with Rego</em></a>
      <a class="door" href="https://slack.openpolicyagent.org/"><b>OPA Slack Community</b><span>Talk to other users and maintainers</span><em>Join us on Slack</em></a>
      <a class="door" href="{B}/docs/contributing"><b>Contribute to OPA</b><span>Get involved with our project</span><em>Get started</em></a>
    </div>
  </section>
</main>

<footer class="footer">
  <div class="container">
    <img class="footer-mark" src="assets/opa-logo.png" alt="" width="72" height="72">
    <ul class="footer-links">
      <li><a href="{B}/docs">Docs</a></li><li><a href="{B}/ecosystem">Ecosystem</a></li><li><a href="{PLAY}">Play</a></li><li><a href="{B}/blog">Blog</a></li><li><a href="{B}/community">Community</a></li><li><a href="{B}/security">Security</a></li><li><a href="{B}/support">Support</a></li><li><a href="https://github.com/open-policy-agent">GitHub</a></li><li><a href="https://slack.openpolicyagent.org/">Slack</a></li>
    </ul>
    <p class="footer-cncf">Open Policy Agent is a <a href="https://www.cncf.io/">Cloud Native Computing Foundation</a> Graduated project. <img src="assets/cncf-dark.svg" alt="Cloud Native Computing Foundation" width="150" height="24"></p>
    <p class="legal">&copy; 2026 Open Policy Agent contributors. <a href="https://github.com/open-policy-agent/opa/blob/main/LICENSE">Licensed under the Apache License, Version 2.0</a>. See the <a href="{B}/docs/contributing">contributing documentation</a> for information about contributing.</p>
    <p class="legal">Copyright Open Policy Agent a Series of LF Projects, LLC. For website terms of use, trademark policy and other project policies please see <a href="https://lfprojects.org/policies/">lfprojects.org/policies/</a></p>
  </div>
</footer>

<script>
(() => {{
  document.documentElement.classList.replace('no-js', 'js');
  const nt = document.querySelector('.nav-toggle');
  nt.addEventListener('click', () => {{ const o = nt.getAttribute('aria-expanded') !== 'true'; nt.setAttribute('aria-expanded', o); nt.closest('.nav').classList.toggle('is-open', o); }});
  document.querySelectorAll('[data-close]').forEach((b) => b.addEventListener('click', () => {{ document.getElementById(b.dataset.close).hidden = true; }}));
  const list = document.querySelector('.tabs');
  const tabs = [...list.querySelectorAll('[role=tab]')];
  const panels = [...document.querySelectorAll('[data-panel]')];
  const ex = document.querySelector('.examples');
  list.hidden = false; ex.classList.add('is-tabbed');
  const show = (t, focus) => {{
    tabs.forEach((x) => {{ const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; }});
    panels.forEach((p) => {{ p.hidden = p.id !== t.getAttribute('aria-controls'); }});
    const out = document.querySelector('#' + t.getAttribute('aria-controls') + ' .code--output');
    out.classList.remove('is-in'); requestAnimationFrame(() => requestAnimationFrame(() => out.classList.add('is-in')));
    if (focus) t.focus();
  }};
  tabs.forEach((t, i) => {{
    t.addEventListener('click', () => show(t));
    t.addEventListener('keydown', (e) => {{
      const k = {{ArrowRight: 1, ArrowLeft: -1}}[e.key];
      if (k) {{ e.preventDefault(); show(tabs[(i + k + tabs.length) % tabs.length], true); }}
      if (e.key === 'Home') {{ e.preventDefault(); show(tabs[0], true); }}
      if (e.key === 'End') {{ e.preventDefault(); show(tabs[tabs.length - 1], true); }}
    }});
  }});
  panels.forEach((p, i) => {{ p.hidden = i !== 0; }});
  const first = panels[0].querySelector('.code--output');
  if ('IntersectionObserver' in window) {{
    first.classList.add('is-waiting');
    new IntersectionObserver((es, o) => es.forEach((e) => {{ if (e.isIntersecting) {{ first.classList.add('is-in'); o.disconnect(); }} }}), {{threshold: 0.4}}).observe(first);
  }}
  document.querySelectorAll('details.menu').forEach((d) => d.addEventListener('keydown', (e) => {{ if (e.key === 'Escape') {{ d.open = false; d.querySelector('summary').focus(); }} }}));
}})();
</script>
</body>
</html>
'''
OUT.write_text(page)
print("wrote", OUT, len(page))
