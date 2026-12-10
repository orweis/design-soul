import html, re, sys, os

HERO_ONLY = os.environ.get("HERO_ONLY") == "1"
OUT = "/home/user/design-soul/evals/site-reviews/opa/after/index.html"
PLAY = "https://play.openpolicyagent.org/"

def st(s):  # playground state links, verbatim from the site
    return PLAY + "?state=" + s

S_API = "eyJpIjoie1xuICBcInJvbGVcIjogXCJzdGFmZlwiLFxuICBcIm93bmVyXCI6IFwiYm9iQGV4YW1wbGUuY29tXCIsXG4gIFwicGF0aFwiOiBbXG4gICAgXCJwZXRzXCIsXG4gICAgXCJwZXQxMTMtOTg3XCJcbiAgXSxcbiAgXCJ1c2VyXCI6IFwiYWxpY2VAZXhhbXBsZS5jb21cIlxufSIsImQiOiJ7fSIsInAiOiJwYWNrYWdlIGFwcGxpY2F0aW9uLmF1dGh6XG5cbiMgT25seSBvd25lciBjYW4gdXBkYXRlIHRoZSBwZXQncyBpbmZvcm1hdGlvbi4gT3duZXJzaGlwXG4jIGluZm9ybWF0aW9uIGlzIHByb3ZpZGVkIGFzIHBhcnQgb2YgdGhlIHJlcXVlc3QgZGF0YSBmcm9tXG4jIHRoZSBhcHBsaWNhdGlvbi5cbmRlZmF1bHQgYWxsb3cgOj0gZmFsc2VcblxuYWxsb3cgaWYge1xuXHRpbnB1dC5tZXRob2QgPT0gXCJQVVRcIlxuXHRzb21lIHBldGlkXG5cdGlucHV0LnBhdGggPSBbXCJwZXRzXCIsIHBldGlkXVxuXHRpbnB1dC51c2VyID09IGlucHV0Lm93bmVyXG59XG4ifQ=="
import base64, json, pathlib
home = pathlib.Path("/home/user/design-soul/evals/site-reviews/opa/design-soul/captures/subject/home.html").read_text()
states = sorted(set(re.findall(r'state=([A-Za-z0-9+/=]+)', home)))
EX = {}
for s in states:
    d = json.loads(base64.b64decode(s))
    pkg = d["p"].split("\n")[0].split()[1]
    EX[pkg] = dict(state=s, p=d["p"].rstrip("\n").replace("\t", "    "), i=d["i"])

KW = r"\b(package|default|if|some|contains|not|in|import)\b"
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
                e = html.escape(p)
                e = re.sub(KW, r'<span class="k">\1</span>', e)
                seg.append(e)
        out.append("".join(seg))
    return "\n".join(out)

def js(src):
    return re.sub(r'(&quot;(?:[^&]|&(?!quot;))*?&quot;)', r'<span class="s">\1</span>', html.escape(src))

def strip_comments(p):
    return '\n'.join(l for l in p.split('\n') if not l.lstrip().startswith('#'))

api = EX["application.authz"]; agent = EX["coding.tools"]; envoy = EX["envoy.http.public"]; k8s = EX["kubernetes.validating.existence"]
assert api["state"] == S_API

logos = ["allstate","atlassian","bankdata","bloomberg","bny","capital-one","cisco","goldman-sachs","intuit","marsh-mclennan","pinterest","sugarcrm","t-mobile","tripadvisor","vodafone","zalando"]
names = {"allstate":"Allstate","atlassian":"Atlassian","bankdata":"bankdata","bloomberg":"Bloomberg","bny":"BNY","capital-one":"Capital One","cisco":"Cisco","goldman-sachs":"Goldman Sachs","intuit":"Intuit","marsh-mclennan":"Marsh McLennan","pinterest":"Pinterest","sugarcrm":"SugarCRM","t-mobile":"T-Mobile","tripadvisor":"Tripadvisor","vodafone":"Vodafone","zalando":"Zalando"}

B = "https://www.openpolicyagent.org"
head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Open Policy Agent: policy decisions, decoupled from your software</title>
<meta name="description" content="Open Policy Agent (OPA) is a general-purpose policy engine. Your software queries OPA with JSON and gets a decision back.">
<link rel="icon" href="assets/opa-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Besley:wght@600&family=IBM+Plex+Mono:wght@400;500&family=Public+Sans:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div class="banner" id="banner" role="region" aria-label="Announcement">
  <p>The 2026 OPA Community Survey is open. <a href="https://opa-survey.cncf.io/">We need your input</a></p>
  <button type="button" class="banner-close" aria-label="Close announcement" hidden>Close</button>
</div>
<header class="nav">
  <div class="container nav-row">
    <a class="wordmark" href="{B}/" aria-label="Open Policy Agent home"><img src="assets/opa-logo.png" width="32" height="32" alt=""><span>Open Policy Agent</span></a>
    <nav aria-label="Main" class="nav-links">
      <a href="{B}/docs">Docs</a>
      <details class="menu"><summary>Resources</summary><ul>
        <li><a href="{B}/blog">Blog</a></li><li><a href="{B}/community">Community</a></li><li><a href="{B}/security">Security</a></li><li><a href="{B}/support">Support</a></li><li><a href="{B}/survey">Survey</a></li></ul></details>
      <details class="menu"><summary>Projects</summary><ul>
        <li><a href="{B}/projects/regal">Regal</a></li><li><a href="https://open-policy-agent.github.io/gatekeeper/website/">OPA Gatekeeper</a></li><li><a href="https://www.conftest.dev">Conftest</a></li></ul></details>
      <a href="{B}/ecosystem">Ecosystem</a>
      <a href="{PLAY}">Play <span class="visually-hidden">(opens the Rego Playground)</span></a>
      <a href="https://github.com/open-policy-agent">GitHub</a>
      <a href="https://slack.openpolicyagent.org/">Slack</a>
    </nav>
    <details class="menu nav-mobile"><summary>Menu</summary><ul>
      <li><a href="{B}/docs">Docs</a></li><li><a href="{B}/blog">Blog</a></li><li><a href="{B}/community">Community</a></li><li><a href="{B}/projects/regal">Regal</a></li><li><a href="https://open-policy-agent.github.io/gatekeeper/website/">OPA Gatekeeper</a></li><li><a href="https://www.conftest.dev">Conftest</a></li><li><a href="{B}/ecosystem">Ecosystem</a></li><li><a href="{PLAY}">Play</a></li><li><a href="https://github.com/open-policy-agent">GitHub</a></li><li><a href="https://slack.openpolicyagent.org/">Slack</a></li></ul></details>
  </div>
</header>
<main id="main">
'''

hero = f'''<section class="hero" aria-labelledby="hero-h">
  <div class="container">
    <div class="hero-head">
      <h1 id="hero-h">OPA decides; your software enforces.</h1>
      <div class="hero-side">
        <p class="lede">Your software queries OPA with JSON and gets a decision back.</p>
        <div class="actions">
          <a class="btn" href="{st(api['state'])}">Try it in the Playground</a>
          <a class="btn btn--quiet" href="{B}/docs">Read the docs</a>
        </div>
      </div>
    </div>
    <div class="strip" role="group" aria-label="One request and the decision OPA returns">
      <figure class="panel panel--input"><figcaption>input.json</figcaption><pre><code>{js(api['i'])}</code></pre></figure>
      <figure class="panel panel--policy"><figcaption>policy.rego, comments omitted</figcaption><pre><code>{rego(strip_comments(api['p']))}</code></pre></figure>
      <figure class="panel panel--decision"><figcaption>decision</figcaption><pre class="decision"><code>{{"allow": false}}</code></pre></figure>
    </div>
  </div>
</section>
'''

blocks = agent['p'].split('\n\n')
agent_excerpt = '\n\n'.join([blocks[0], blocks[1], blocks[2], [b for b in blocks if b.startswith('_disallowed_tools')][0]])
agent_out = '[\n  "Tool Bash is not allowed",\n  "WebFetch can only load from HTTPS URLs"\n]'
rest = f'''
<section class="band" aria-labelledby="agent-h">
  <div class="container band-grid">
    <div class="band-text">
      <h2 id="agent-h">Decisions are not only yes or no.</h2>
      <p>OPA lets you enforce policies over which tools an AI agent can call and what parameters are permitted.</p>
      <p class="links"><a href="{B}/docs/agent-tool-calling">Learn more about agent tool calling policy</a><a href="{st(agent['state'])}">Open in OPA Playground</a></p>
    </div>
    <figure class="band-decision"><figcaption>decision</figcaption><pre><code>{js(agent_out)}</code></pre></figure>
    <details class="band-work"><summary>Show the input and the policy behind this decision</summary><div class="band-work-inner">
      <figure class="panel panel--input"><figcaption>input.json</figcaption><pre><code>{js(agent['i'])}</code></pre></figure>
      <figure class="panel panel--policy"><figcaption>policy.rego, the two rules that fired</figcaption><pre><code>{rego(agent_excerpt)}</code></pre></figure>
    </div></details>
  </div>
</section>

<section class="pair" aria-labelledby="pair-h">
  <div class="container">
    <h2 id="pair-h">The same Rego at the proxy and the cluster.</h2>
    <article class="pair-row">
      <div>
        <h3>Envoy</h3>
        <p>OPA has a <a href="{B}/docs/envoy">native integration</a> with the Envoy External Authorization API.</p>
        <p class="links"><a href="{st(envoy['state'])}">Open in OPA Playground</a><a href="{PLAY}?example-group=envoy">Envoy Examples</a></p>
      </div>
      <figure class="panel panel--policy"><figcaption>policy.rego</figcaption><pre><code>{rego(envoy['p'])}</code></pre></figure>
    </article>
    <article class="pair-row">
      <div>
        <h3>Kubernetes</h3>
        <p>OPA can control which Kubernetes resources can be created in a given cluster.</p>
        <p class="links"><a href="{st(k8s['state'])}">Open in OPA Playground</a><a href="{PLAY}?example-group=kubernetes">Kubernetes Examples</a></p>
      </div>
      <figure class="panel panel--policy"><figcaption>policy.rego</figcaption><pre><code>{rego(k8s['p'])}</code></pre></figure>
    </article>
  </div>
</section>

<section class="rules" aria-labelledby="rules-h">
  <div class="container rules-grid">
    <div>
      <h2 id="rules-h">Almost any kind of rule.</h2>
      <p>OPA is a general-purpose policy engine that unifies policy enforcement across the stack. Examples from the documentation:</p>
      <p class="links"><a href="{B}/docs">Read the introduction</a></p>
    </div>
    <ol class="questions">
      <li>What roles must a user have to access a particular resource</li>
      <li>Which network ranges egress traffic is allowed to</li>
      <li>Allowed registries to source container images</li>
      <li>When during the day the system can be accessed</li>
      <li>The system calls a binary in a container can make</li>
    </ol>
  </div>
</section>

<section class="values" aria-labelledby="values-h">
  <div class="container">
    <h2 id="values-h">Context-aware, Expressive, Fast, Portable</h2>
    <div class="values-grid">
      <p><strong>Developer Productivity.</strong> OPA decouples policy from application logic. Security and platform teams centrally manage shared policies; developer teams extend them as needed.</p>
      <p><strong>Performance.</strong> Rego, our domain-specific policy language, is built for speed. Operating on pre-loaded, in-memory data, OPA acts as a fast policy decision point.</p>
      <p><strong>Audit &amp; Compliance.</strong> OPA generates comprehensive audit trails for every policy decision, so decisions can be replayed for analysis or debugging.</p>
    </div>
    <p class="talk">Interested to see more? Watch the <a href="https://www.youtube.com/watch?v=XtA-NKoJDaI">Maintainer Track Session</a> from KubeCon.</p>
  </div>
</section>

<section class="adopters" aria-labelledby="adopters-h">
  <div class="container">
    <h2 id="adopters-h" class="visually-hidden">Organisations shown on the OPA site</h2>
    <ul class="logos">
{chr(10).join(f'      <li><img src="assets/adopters/{l}.svg" alt="{names[l]}" width="120" height="32" loading="lazy"></li>' for l in logos)}
    </ul>
    <p class="cncf">Open Policy Agent is a <a href="https://www.cncf.io/">Cloud Native Computing Foundation</a> Graduated project.</p>
  </div>
</section>

<section class="start" aria-labelledby="start-h">
  <div class="container">
    <h2 id="start-h">Write your first Rego policy.</h2>
    <ul class="doors">
      <li class="door door--play"><a href="{PLAY}">Play with Rego</a><span>Rego Playground</span></li>
      <li class="door"><a href="https://slack.openpolicyagent.org/">Join us on Slack</a><span>Talk to other users and maintainers</span></li>
      <li class="door"><a href="{B}/docs/contributing">Get involved</a><span>Contribute to OPA</span></li>
    </ul>
    <p class="event">OPA at KubeCon + CloudNativeCon North America 2026. <a href="{B}/events/2026-kubecon-na">See the schedule</a></p>
  </div>
</section>
'''

foot = f'''</main>
<footer class="foot">
  <div class="container foot-grid">
    <a class="wordmark" href="{B}/" aria-label="Open Policy Agent home"><img src="assets/opa-logo.png" width="32" height="32" alt=""><span>Open Policy Agent</span></a>
    <ul class="foot-links">
      <li><a href="{B}/docs">Docs</a></li><li><a href="{B}/blog">Blog</a></li><li><a href="{B}/community">Community</a></li><li><a href="{B}/security">Security</a></li><li><a href="{B}/support">Support</a></li><li><a href="{B}/docs/rest-api">REST API</a></li><li><a href="{B}/ecosystem">SDKs</a></li><li><a href="https://github.com/open-policy-agent">GitHub</a></li>
    </ul>
    <div class="legal">
      <p>&copy; 2026 Open Policy Agent contributors. <a href="https://github.com/open-policy-agent/opa/blob/main/LICENSE">Licensed under the Apache License, Version 2.0</a>. See the <a href="{B}/docs/contributing">contributing documentation</a> for information about contributing.</p>
      <p>Copyright Open Policy Agent a Series of LF Projects, LLC. For website terms of use, trademark policy and other project policies please see <a href="https://lfprojects.org/policies/">lfprojects.org/policies/</a></p>
    </div>
    <img class="cncf-mark" src="assets/cncf-light.svg" alt="Cloud Native Computing Foundation" width="180" height="36">
  </div>
</footer>
<script>
(function () {{
  var b = document.getElementById('banner'); if (!b) return;
  var c = b.querySelector('.banner-close'); c.hidden = false;
  c.addEventListener('click', function () {{ b.hidden = true; }});
}})();
</script>
</body>
</html>
'''

page = head + hero + ("" if HERO_ONLY else rest) + foot
pathlib.Path(OUT).write_text(page)
print("wrote", OUT, "hero only" if HERO_ONLY else "full")
