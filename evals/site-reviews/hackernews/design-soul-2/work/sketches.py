import json,html,os
D='/home/user/design-soul/evals/site-reviews/hackernews/design-soul-2'
S=json.load(open(D+'/work/stories.json'))
e=html.escape
TRI='../../../after2/assets/triangle.svg'; Y='../../../after2/assets/y18.svg'
NAV='<a href="#">new</a> | <a href="#">past</a> | <a href="#">comments</a> | <a href="#">ask</a> | <a href="#">show</a> | <a href="#">jobs</a> | <a href="#">submit</a>'
def site(s): return f' <span class="site">({e(s["site"])})</span>' if s['site'] else ''
def sub(s): return f'{s["score"]} points by {e(s["user"])} {e(s["age"])} | {e(s["comments"])}'
# A: list + discussion split
thread=open('/home/user/design-soul/evals/site-reviews/hackernews/design-soul/captures/subject/thread-text.txt').read()
comments=[("shirro","25 minutes ago","Can I go back to paying cash at a local shop, run by a local family, employing local kids. Meet up with people in the main street, sports, the pub?|Do we really need or benefit from all this e-commerce, cryptocurrency and social media crap? Life hasn't gotten any better for it.|Patching encryption is solving the wrong problem.",0),
("abustamam","10 minutes ago","I dunno about your town but there are plenty of stores nearby run and owned by a local family that accepts cash. Social media is a cancer but I still see people, both kids and adults, go to the library and other local events.",1),
("rao-v","1 minute ago","FWIW SF has plenty of cash only stores and bars!",2),
("_heimdall","20 minutes ago","I live in a pretty rural area these days, I have quite enjoyed the heavier focus on local. Cash is commonplace and always accepted, the town has a small main street area with local stores, and it seems like the town is starting to build back more local events.",1)]
rows=''.join(f'<li class="{"on" if s["rank"]==1 else ""}"><span class="r">{s["rank"]}.</span><span><a href="#">{e(s["title"])}</a>{site(s)}<br><small>{sub(s)}</small></span></li>' for s in S[:22])
com=''.join(f'<div class="c" style="margin-left:{d*28}px"><div class="h">{u} {a} | next [–]</div>'+''.join(f'<p>{e(p)}</p>' for p in t.split('|'))+'<div class="rep">reply</div></div>' for u,a,t,d in comments)
A=f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>A</title><style>
body{{margin:0;font-family:Verdana,Geneva,sans-serif;background:#f6f6ef;color:#707070}}a{{color:#000;text-decoration:none}}
.bar{{background:#ff6600;color:#000;padding:2px;font-size:10pt;display:flex;gap:4px;align-items:center}}.bar img{{border:1px solid #fff}}.bar b{{margin-right:5px}}
.wrap{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);height:calc(100vh - 22px)}}
ol{{list-style:none;margin:0;padding:10px 12px 0 0;overflow:hidden;border-right:1px solid #e0e0d6}}li{{display:flex;font-size:10pt;margin-bottom:6px;padding:2px 0}}li.on{{background:#ebebe0}}
.r{{width:2.4em;text-align:right;padding-right:4px;flex:none}}small{{font-size:7pt}}.site{{font-size:8pt}}
.t{{background:#1d1d1b;color:#a3a199;padding:18px 28px;overflow:hidden}}.t h1{{font-weight:normal;font-size:13pt;color:#e8e6df;margin:0 0 4px}}.t .m{{font-size:8pt;margin-bottom:18px}}
.c{{font-size:9pt;color:#e8e6df;margin-bottom:14px;border-left:1px solid #3a3a36;padding-left:10px}}.c .h{{font-size:8pt;color:#a3a199}}.c p{{margin:6px 0 0;line-height:1.4}}.rep{{font-size:7pt;text-decoration:underline;color:#a3a199;margin-top:4px}}
@media(max-width:750px){{.wrap{{grid-template-columns:1fr;grid-template-rows:auto 1fr}}ol{{max-height:240px;padding-right:6px}}li{{font-size:11pt}}small{{font-size:9pt}}}}
</style></head><body><div class="bar"><img src="{Y}" width="18" height="18" alt=""><b>Hacker News</b><span>{NAV}</span><span style="margin-left:auto;padding-right:4px">login</span></div>
<div class="wrap"><ol>{rows}</ol><section class="t"><h1>The internet needs new locks. Don't let NSA pick them <span style="font-size:8pt;color:#a3a199">(soghoian.net)</span></h1><div class="m">632 points by charlieok 5 hours ago | past | favorite | 211 comments</div>{com}</section></div></body></html>'''
# B: the bar as a field
rowsB=''.join(f'<tr><td class="r">{s["rank"]}.</td><td class="v"><img src="{TRI}" width="10" height="10" alt=""></td><td><a href="#">{e(s["title"])}</a>{site(s)}<div class="s">{sub(s)}</div></td></tr>' for s in S[:30])
B=f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>B</title><style>
body{{margin:0;font-family:Verdana,Geneva,sans-serif;background:#f6f6ef;color:#707070}}a{{color:#000;text-decoration:none}}
.field{{background:#ff6600;height:46vh;min-height:300px;display:flex;flex-direction:column;justify-content:space-between;padding:28px 40px 22px;box-sizing:border-box}}
.top{{display:flex;justify-content:space-between;font-size:10pt}}.top img{{border:1px solid #fff;width:54px;height:54px}}
.nav{{font-size:clamp(28px,5.4vw,84px);line-height:1.05;color:#222;letter-spacing:-0.01em}}.nav a{{color:#000}}.nav b{{display:block;font-size:.42em;margin-bottom:.3em;letter-spacing:0}}
table{{border-collapse:collapse;margin:10px 40px}}td{{font-size:10pt;vertical-align:top;padding:0 0 5px}}.r{{text-align:right;padding-right:2px}}.v{{width:14px;padding-top:3px}}.s{{font-size:7pt}}.site{{font-size:8pt}}
@media(max-width:750px){{.field{{padding:16px;height:40vh}}table{{margin:8px 4px}}td{{font-size:11pt}}.s{{font-size:9pt}}.top img{{width:36px;height:36px}}}}
</style></head><body><div class="field"><div class="top"><img src="{Y}" alt=""><a href="#">login</a></div><div class="nav"><b>Hacker News</b>{NAV}</div></div>
<table>{rowsB}</table></body></html>'''
# C: thirty on one board (single-line rows)
rowsC=''.join(f'<li><span class="r">{s["rank"]}.</span><img src="{TRI}" width="9" height="9" alt=""><span class="ti"><a href="#">{e(s["title"])}</a>{site(s)}</span><span class="n">{s["score"]}</span><span class="n">{s["comments"].replace(chr(160)," ").replace(" comments","")}</span><span class="a">{e(s["age"])}</span></li>' for s in S)
C=f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>C</title><style>
body{{margin:8px;font-family:Verdana,Geneva,sans-serif;color:#707070;background:#fff}}a{{color:#000;text-decoration:none}}
#m{{width:85%;margin:0 auto;background:#f6f6ef}}.bar{{background:#ff6600;color:#000;padding:2px;font-size:10pt;display:flex;gap:4px;align-items:center}}.bar img{{border:1px solid #fff}}.bar b{{margin-right:5px}}
.head,li{{display:grid;grid-template-columns:2.2em 14px minmax(0,1fr) 6em 6em 8em;align-items:baseline}}
.head{{font-size:7pt;padding:8px 0 3px;border-bottom:1px solid #e0e0d6}}.head span{{text-align:right}}
ol{{list-style:none;margin:0;padding:0 0 10px}}li{{font-size:9.5pt;line-height:24px;border-bottom:1px solid #ecece2}}
.r{{text-align:right;padding-right:3px}}.ti{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.n{{text-align:right;font-variant-numeric:tabular-nums}}.a{{text-align:right;font-size:7.5pt;padding-right:6px}}.site{{font-size:7.5pt}}
.more{{padding:6px 0 10px calc(2.2em + 14px);font-size:10pt}}
@media(max-width:750px){{body{{margin:0}}#m{{width:100%}}.head,li{{grid-template-columns:2em 13px minmax(0,1fr) 3.2em 3.2em}}.a{{display:none}}li{{font-size:10pt;line-height:30px}}.head span.a{{display:none}}}}
</style></head><body><div id="m"><div class="bar"><img src="{Y}" width="18" height="18" alt=""><b>Hacker News</b><span>{NAV}</span><span style="margin-left:auto;padding-right:4px">login</span></div>
<div class="head"><span></span><span></span><span style="text-align:left"></span><span>points</span><span>comments</span><span class="a">age</span></div><ol>{rowsC}</ol><div class="more"><a href="#">More</a></div></div></body></html>'''
for k,v in (('A',A),('B',B),('C',C)): open(f'{D}/directions/{k}/index.html','w').write(v)
