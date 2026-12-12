"""Build the seven-version review page (adds round 6, the Ultimate skill). Usage: python3 build6.py <out-dir>
Reads scores-round-2..6.json, scores-extra.json, per-site summaries, round-6 final reviews and notes6.json.
Images are made first with images.py into <out-dir>/img (versions b r1 r2 r3 r4 r5 r6)."""
import json, html, os, re, sys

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
        ('r3', 'Round 3', 'skill v2'), ('r4', 'Round 4', 'skill v2.1'), ('r5', 'Wondel.ai', 'other skills'),
        ('r6', 'Ultimate', 'round 6')]
DIMS = ['Idea', 'Reach of the idea', 'Empty space', 'Grouping', 'Tempo', 'Ending', 'Pictures', 'Finish', 'Overall']
XK = ['novelty', 'wow', 'cohesion', 'compelling']
XN = ['Novelty', 'Wow effect', 'Cohesion (one story)', 'Compelling']
RN = ['2', '3', '4', '5', '6']
RL = ['R2', 'R3', 'R4', 'W', 'R6']
S = {r: json.load(open(f'{R}/scores-round-{r}.json'))['final'] for r in RN}
X = json.load(open(f'{R}/scores-extra.json'))['rounds']
notes = json.load(open(f'{HERE}/notes6.json'))


def load(slug, n):
    p = f'{R}/{slug}/summary{n}.json'
    return json.load(open(p)) if os.path.exists(p) else {}


def avg(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def fmt(x):
    return '–' if x is None else f'{x:.1f}'


def num(x):
    return '–' if x is None else f'{x:g}'


def bars(vals):
    return '<div class="track">' + ''.join(
        f'<i class="r{k}" style="width:{(v or 0) * 10:.0f}%"></i>' for k, v in zip(RN, vals)) + '</div>'


head = ''.join(f'<th scope="col">{h}</th>' for h in ['Round 2', 'Round 3', 'Round 4', 'Wondel.ai', 'Ultimate'])
rows = ''
for i, name in enumerate(DIMS):
    vals = [avg([x['s'][i] for x in S[r].values() if x.get('s') and x['s'][i] is not None]) for r in RN]
    rows += (f'<tr class="{"all" if name == "Overall" else ""}"><td>{name}</td>' + ''.join(f'<td>{fmt(v)}</td>' for v in vals)
             + f'<td class="bar">{bars(vals)}</td></tr>')
scores = (f'<table class="scores"><thead><tr><th scope="col">What the critic scored</th>{head}'
          f'<th scope="col"><span hidden>Bars</span></th></tr></thead><tbody>{rows}</tbody></table>')
rows = ''
for k, name in zip(XK, XN):
    vals = [avg([x['new'][k] for x in X[r].values()]) for r in RN]
    live = avg([x['before'][k] for x in X['6'].values()])
    rows += (f'<tr><td>{name}</td>' + ''.join(f'<td>{fmt(v)}</td>' for v in vals) + f'<td>{fmt(live)}</td><td class="bar">{bars(vals)}</td></tr>')
extra = (f'<table class="scores"><thead><tr><th scope="col">The four new measures</th>{head}<th scope="col">Live page</th>'
         f'<th scope="col"><span hidden>Bars</span></th></tr></thead><tbody>{rows}</tbody></table>')


def changes6(slug):
    p = f'{R}/{slug}/ultimate-6/final/review.md'
    if not os.path.exists(p):
        return []
    t = open(p).read()
    m = re.search(r'(?:#+\s*|\*\*)Three changes[^\n]*\n(.*?)(\n#|\n\*\*One thing|\Z)', t, re.S)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        mm = re.match(r'\s*\d+\.\s*(\*\*(.+?)\*\*|(.+))', line)
        if mm:
            s = (mm.group(2) or mm.group(3)).strip()
            if not mm.group(2):
                s = re.split(r'(?<=[.:])\s', s)[0]
            out.append(s.rstrip('.:') + '.')
    return out[:3]


secs, nav = [], []
for slug, name, host in SITES:
    have = [v for v in VERS if os.path.exists(f'{OUT}/img/{slug}-{v[0]}-d.jpg')]
    cols = ''
    for k, (ver, lab, sub) in enumerate(have):
        cls = 'ver' + (' first' if ver == 'b' else '') + (' latest' if k == len(have) - 1 else '')
        cols += (f'<figure class="{cls}"><figcaption><b>{lab}</b><span>{sub}</span></figcaption>'
                 f'<button class="shot" data-slug="{slug}" data-ver="{ver}" aria-label="Enlarge {e(name)}, {lab.lower()}">'
                 f'<img loading="lazy" alt="{e(name)} home page, {lab.lower()}" src="img/{slug}-{ver}-d.jpg"></button></figure>')
    F = {r: S[r].get(slug, {}) for r in RN}
    XS = {r: X.get(r, {}).get(slug) for r in RN}

    def cell(r, i):
        s = F[r].get('s')
        return num(s[i]) if s and s[i] is not None else '–'
    mini = ''.join('<tr><td>' + DIMS[i] + '</td>' + ''.join(
        f'<td{" class=hi" if r == "6" else ""}>{cell(r, i)}</td>' for r in RN) + '</tr>' for i in range(9))
    mini += ''.join('<tr><td>' + n + '</td>' + ''.join(
        f'<td{" class=hi" if r == "6" else ""}>{num(XS[r]["new"][k]) if XS[r] else "–"}</td>' for r in RN) + '</tr>'
        for k, n in zip(XK, XN))
    mini += ('<tr><td>Critic\'s word</td>' + ''.join(f'<td{" class=hi" if r == "6" else ""}>{e(F[r].get("word", "–"))}</td>' for r in RN) + '</tr>'
             '<tr><td>Against the live page</td>' + ''.join(f'<td{" class=hi" if r == "6" else ""}>{e(F[r].get("vs_old", "–"))}</td>' for r in RN) + '</tr>')
    a6 = load(slug, 6)
    idea6 = a6.get('idea', '').replace(' -> ', ' → ')
    o = [F[r]['s'][8] if F[r].get('s') else None for r in RN]
    chip = '<span class="chip">' + ' → '.join(num(x) for x in o if x is not None) + '</span>'
    ch = ''.join(f'<li>{e(c)}</li>' for c in changes6(slug))
    n = notes.get(slug, '')
    nav.append(f'<a href="#{slug}">{e(name)}</a>')
    secs.append(f'''<section class="site" id="{slug}">
<header><h2>{e(name)}</h2><span class="host">{host}</span><span class="verdict">overall by round {chip}</span></header>
<div class="strip">{cols}</div>
<div class="notes">
<div class="n"><h3>The Ultimate round's idea</h3><p>{e(idea6)}</p>{"<p>" + e(n) + "</p>" if n else ""}</div>
<div class="n"><h3>Final critic's scores</h3><table class="mini"><thead><tr><th scope="col"><span hidden>Measure</span></th>{"".join(f"<th scope=col>{h}</th>" for h in RL)}</tr></thead><tbody>{mini}</tbody></table></div>
<div class="n"><h3>What the round 6 critic would still change</h3>{"<ol>" + ch + "</ol>" if ch else "<p>Not recorded.</p>"}</div>
</div></section>''')

top = notes['_page']
page = open(f'{HERE}/tpl6.html').read()
for key, val in (('{{LEDE}}', e(top['lede'])), ('{{SCORES}}', scores), ('{{EXTRA}}', extra),
                 ('{{FINDINGS}}', ''.join(f'<h3>{e(h)}</h3><ul>' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>' for h, items in top['findings'])),
                 ('{{METHOD}}', ''.join(f'<li>{e(x)}</li>' for x in top['method'])),
                 ('{{LIMITS}}', ''.join(f'<li>{e(x)}</li>' for x in top['limits'])),
                 ('{{NAV}}', ''.join(nav)), ('{{SECTIONS}}', '\n'.join(secs))):
    page = page.replace(key, val)
open(f'{OUT}/index.html', 'w').write(page)
print(len(page), 'bytes;', len(os.listdir(f'{OUT}/img')), 'images')
