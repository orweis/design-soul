"""Build the six-version review page. Usage: python3 build5.py <out-dir>
Reads scores-round-3.json, scores-round-4.json, scores-round-5.json, the per-site summaries and review-page/notes5.json.
Images are made first with images.py into <out-dir>/img."""
import json, html, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
OUT = sys.argv[1]
e = html.escape

SITES = [
    ('permit', 'Permit.io', 'permit.io'), ('phean', 'Phean', 'phean.ai'), ('cerbos', 'Cerbos', 'cerbos.dev'),
    ('okta', 'Okta', 'okta.com'), ('opa', 'Open Policy Agent', 'openpolicyagent.org'),
    ('casbin', 'Apache Casbin', 'casbin.apache.org'), ('keycloak', 'Keycloak', 'keycloak.org'),
    ('openfga', 'OpenFGA', 'openfga.dev'), ('authzed', 'AuthZed', 'authzed.com'), ('descope', 'Descope', 'descope.com'),
    ('sqlite', 'SQLite', 'sqlite.org'), ('arxiv', 'arXiv', 'arxiv.org'), ('hackernews', 'Hacker News', 'news.ycombinator.com'),
    ('berkshire', 'Berkshire Hathaway', 'berkshirehathaway.com'), ('lingscars', 'LINGsCARS', 'lingscars.com'),
    ('gutenberg', 'Project Gutenberg', 'gutenberg.org'), ('archive', 'Internet Archive', 'archive.org'),
    ('craigslist', 'craigslist', 'sfbay.craigslist.org'),
]
VERS = [('b', 'Before', 'live site'), ('r1', 'Round 1', 'skill v1'), ('r2', 'Round 2', 'skill v1.1'),
        ('r3', 'Round 3', 'skill v2'), ('r4', 'Round 4', 'skill v2.1'), ('r5', 'Wondel.ai', 'other skills')]
DIMS = ['Idea', 'Reach of the idea', 'Empty space', 'Grouping', 'Tempo', 'Ending', 'Pictures', 'Finish', 'Overall']

s3 = json.load(open(f'{R}/scores-round-3.json'))
s4 = json.load(open(f'{R}/scores-round-4.json'))
s5 = json.load(open(f'{R}/scores-round-5.json'))
notes = json.load(open(f'{HERE}/notes5.json'))


def load(slug, n):
    p = f'{R}/{slug}/summary{n}.json'
    return json.load(open(p)) if os.path.exists(p) else {}


def mean(d, i):
    v = [x['s'][i] for x in d.values() if x.get('s')]
    return sum(v) / len(v) if v else None


def fmt(x):
    return '–' if x is None else f'{x:.1f}'


rows = ''
for i, name in enumerate(DIMS):
    a, b, c = mean(s3['final'], i), mean(s4['final'], i), mean(s5['final'], i)
    cls = 'all' if name == 'Overall' else ''
    w = [0 if x is None else x * 10 for x in (a, b, c)]
    rows += (f'<tr class="{cls}"><td>{name}</td><td>{fmt(a)}</td><td>{fmt(b)}</td><td>{fmt(c)}</td>'
             f'<td class="bar"><div class="track"><i class="a" style="width:{w[0]:.0f}%"></i><i class="b" style="width:{w[1]:.0f}%"></i><i class="c" style="width:{w[2]:.0f}%"></i></div></td></tr>')
scores = ('<table class="scores"><thead><tr><th scope="col">What the critic scored</th><th scope="col">Round 3</th>'
          '<th scope="col">Round 4</th><th scope="col">Wondel.ai</th><th scope="col"><span hidden>Bars</span></th></tr></thead>'
          f'<tbody>{rows}</tbody></table>')


def chip(a, b):
    if a is None or b is None:
        return ''
    d = b - a
    cls = 'up' if d > 0 else 'down' if d < 0 else ''
    return f'<span class="chip {cls}">overall {a} → {b}</span>'


def chip5(c):
    return '' if c is None else f'<span class="chip">Wondel.ai {c}</span>'


secs, nav = [], []
for slug, name, host in SITES:
    have = [v for v in VERS if os.path.exists(f'{OUT}/img/{slug}-{v[0]}-d.jpg')]
    cols = ''
    for k, (ver, lab, sub) in enumerate(have):
        cls = 'ver' + (' first' if ver == 'b' else '') + (' latest' if k == len(have) - 1 else '')
        cols += (f'<figure class="{cls}"><figcaption><b>{lab}</b><span>{sub}</span></figcaption>'
                 f'<button class="shot" data-slug="{slug}" data-ver="{ver}" aria-label="Enlarge {e(name)}, {lab.lower()}">'
                 f'<img loading="lazy" alt="{e(name)} home page, {lab.lower()}" src="img/{slug}-{ver}-d.jpg"></button></figure>')
    f3, f4, f5 = s3['final'].get(slug, {}), s4['final'].get(slug, {}), s5['final'].get(slug, {})
    a3, a4, a5 = load(slug, 3), load(slug, 4), load(slug, 5)
    o5 = f5['s'][8] if f5.get('s') else None
    sig = a5.get('signature_moment', '')
    sig = sig if len(sig) < 260 else sig[:sig.rfind('. ', 0, 260) + 1] or sig[:257] + '…'
    o3 = f3['s'][8] if f3.get('s') else None
    o4 = f4['s'][8] if f4.get('s') else None
    mini = ''.join(
        f'<tr><td>{DIMS[i]}</td><td>{f3["s"][i] if f3.get("s") else "–"}</td><td>{f4["s"][i] if f4.get("s") else "–"}</td><td class="hi">{f5["s"][i] if f5.get("s") else "–"}</td></tr>'
        for i in range(9))
    mini += (f'<tr><td>Critic\'s word</td><td>{e(f3.get("word", "–"))}</td><td>{e(f4.get("word", "–"))}</td><td class="hi">{e(f5.get("word", "–"))}</td></tr>'
             f'<tr><td>Against the live page</td><td>{e(f3.get("vs_old", "–"))}</td><td>{e(f4.get("vs_old", "–"))}</td><td class="hi">{e(f5.get("vs_old", "–"))}</td></tr>')
    n = notes.get(slug, {})
    asked = ''.join(f'<li>{e(c)}</li>' for c in f4.get('changes', []))
    asked5 = ''.join(f'<li>{e(c)}</li>' for c in f5.get('changes', []))
    nav.append(f'<a href="#{slug}">{e(name)}</a>')
    secs.append(f'''<section class="site" id="{slug}">
<header><h2>{e(name)}</h2><span class="host">{host}</span><span class="verdict">{chip(o3, o4)} {chip5(o5)}</span></header>
<div class="strip">{cols}</div>
<div class="notes">
<div class="n"><h3>The idea each round ran on</h3><p class="idea"><b>Round 3.</b> {e(a3.get("idea", ""))}</p><p class="idea"><b>Round 4.</b> {e(a4.get("idea", ""))}</p><p class="idea"><b>Wondel.ai.</b> {e(sig)}</p>{"<p>" + e(n["note"]) + "</p>" if n.get("note") else ""}</div>
<div class="n"><h3>Final critic's scores</h3><table class="mini"><thead><tr><th scope="col"><span hidden>Measure</span></th><th scope="col">R3</th><th scope="col">R4</th><th scope="col">W</th></tr></thead><tbody>{mini}</tbody></table></div>
<div class="n"><h3>What the critics would still change</h3><p class="idea"><b>Round 4</b></p>{"<ol>" + asked + "</ol>" if asked else "<p>Not recorded.</p>"}<p class="idea"><b>Wondel.ai</b></p>{"<ol>" + asked5 + "</ol>" if asked5 else "<p>Not recorded.</p>"}</div>
</div></section>''')

top = notes['_page']
page = open(f'{HERE}/tpl5.html').read()
for key, val in (('{{LEDE}}', e(top['lede'])), ('{{SCORES}}', scores),
                 ('{{FINDINGS}}', ''.join(f'<h3>{e(h)}</h3><ul>' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>' for h, items in top['findings'])),
                 ('{{METHOD}}', ''.join(f'<li>{e(x)}</li>' for x in top['method'])),
                 ('{{LIMITS}}', ''.join(f'<li>{e(x)}</li>' for x in top['limits'])),
                 ('{{NAV}}', ''.join(nav)), ('{{SECTIONS}}', '\n'.join(secs))):
    page = page.replace(key, val)
open(f'{OUT}/index.html', 'w').write(page)
print(len(page), 'bytes;', len(os.listdir(f'{OUT}/img')), 'images')
