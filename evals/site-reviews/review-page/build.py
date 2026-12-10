import json,html,os
R='/home/user/design-soul/evals/site-reviews'; O='/tmp/claude-0/s/639764481071/scratchpad/art'
rb=json.load(open(R+'/readback-round-2.json'))
S=[('permit','Permit.io','permit.io','Round 1 put a white page and an "Allow" card where the Akita and its castle had been. Round 2 brings the world back and gives the dog a job: it guards the town gate while people and glowing agents queue. The product is acted out in the picture.','The dog is smaller than on the live site. The hero is generated and needs approval; one lower scene shows five dogs for four checkpoints.','better','best'),
('phean','Phean','phean.ai','Round 1 had the right idea, a real request you can answer, on a flat beige band. Round 2 sets that request in the clay hill world, above the figures, and answering it plays one of two endings.','The figures shrank to make room for the card. Six generated scenes need approval. Some panels and a consent banner were dropped.','mixed','better'),
('cerbos','Cerbos','cerbos.dev','Round 1 was already the strongest authorization page. Round 2 drops the split: the headline runs full width and a yellow band cuts it in two, with Cerbie in a gateway and identities passing through. All sixteen cut sections are back.','The gateway is generated. A tall empty gap in the "Why Cerbos?" band at desktop width.','better','best'),
('okta','Okta','okta.com','Round 1 removed the generated people and left a white page with a blue box. Round 2 takes the headline literally: a dark room, one beam of light, and "Bring agents out of the shadows" half lit. The owner\'s wording is restored.','The room is generated. The middle of the page is competent and quiet. The dim half of the headline trades legibility for the idea.','flat','better'),
('opa','Open Policy Agent','openpolicyagent.org','Round 1 was clear and grey. Round 2 builds a dusk fjord scene from the helmet\'s two-tone split, with all the trimmed code restored below.','The reviewer is least sure of this one. A Viking scene is more world than the project ever claimed, and the first screen now shows no code, no logos and no CNCF line.','flat','risky'),
('casbin','Apache Casbin','casbin.apache.org','Round 1 set the model file as small type on lavender. Round 2 makes the file the architecture: four bracketed section names at full width on the site\'s own violet, with a switch that adds a fifth for RBAC. Search, theme and language controls are back.','At desktop width the code lines sit far from their section names. The generated backdrop is close to stock, as the original is.','flat','better'),
('keycloak','Keycloak','keycloak.org','Round 1 showed the real sign-in screen beside a condensed headline. Round 2 turns the faceted banner into a dawn landscape with the mark rising behind the hills and the owner\'s headline restored.','The one site where the independent reader preferred the original on care: the product screenshot left the first screen and the mark is clipped in the corner. Round 1 may be the better page.','better','mixed'),
('openfga','OpenFGA','openfga.dev','Round 1 swapped the dot-grid artwork for a white page and a green box. Round 2 brings the field back, drawn by code from real relationship tuples in the docs, with a permission check lighting a path through it. It now works on phones.','The lower half of the page is long and quiet. A dark page with a glowing graph is itself a common look.','worse','best'),
('sqlite','SQLite','sqlite.org','Round 1 found the idea: the tagline large in the site\'s teal with a working prompt. Round 2 fixes the composition, restores the link index beside the intro, and adds the syntax diagram from SQLite\'s own docs lower down.','The first screen is close to round 1 in what a stranger would remember. No pictures were generated, by choice.','better','better'),
('arxiv','arXiv','arxiv.org','Round 1 was a tidy index with no moment. Round 2 opens on arXiv\'s red with the date of the latest announcement and all twenty archive codes, each with that day\'s count of new papers.','The counts are a dated snapshot. The idea only holds if arXiv serves them live.','better','best'),
('hackernews','Hacker News','news.ycombinator.com','Restraint both times. Round 2 measured it: the desktop first screen is pixel-identical to the original, and the phone row that round 1\'s fixes had cost is restored.','Nothing visible changed, which is the point. The value is in contrast, focus and tap targets.','right','right'),
('berkshire','Berkshire Hathaway','berkshirehathaway.com','Round 1\'s "restraint" added a navy block, a web font and a bigger wordmark. Round 2 withdrew all of it and kept the page word for word, fixing only the phone layout, tap targets and contrast.','On desktop the change is nearly invisible.','mixed','right'),
('lingscars','LINGsCARS','lingscars.com','Round 1 tidied the loudest site in Britain into a dark product list. Round 2 goes the other way: paisley edge to edge, a shouting headline, tilted deal posters with the face in the car, and a search that still works on a phone.','It is the live site\'s layout made louder, not a new frame. The page is heavy. New offer cars have no face in the window, because a real person\'s face was not pasted onto new pictures.','worse','better'),
('gutenberg','Project Gutenberg','gutenberg.org','Round 1 found a good device (eBook No. 1 beside the newest number) in an uneasy colour. Round 2 sets it in an engraved reading hall drawn like the logo, with a shelf of real covers from No. 1 to No. 80012.','The hall is generated, on a site that has never used a picture. First screen is heavier than targeted.','mixed','best')]
LAB={'best':('Clear gain','good'),'better':('Better','good'),'mixed':('Mixed','warn'),'flat':('Flatter than original','bad'),'worse':('Worse than original','bad'),'right':('Right to leave alone','neutral'),'risky':('Striking, unproven','warn')}
e=html.escape
def chip(k): t,c=LAB[k]; return f'<span class="chip {c}">{t}</span>'
def rd(v): return {'new':'Round 2','old':'Original','tie':'Tie'}[v]
secs=[];nav=[]
for slug,name,host,story,miss,v1,v2 in S:
    a=json.load(open(f'{R}/{slug}/summary.json')); b=json.load(open(f'{R}/{slug}/summary2.json')); r=rb[slug]
    gen=b.get('generated_images',[]) or []
    cols=''
    for ver,lab,sub in (('b','Before','Live site, 9 Dec 2026'),('r1','Round 1','First version of the skill'),('r2','Round 2','Revised skill')):
        cols+=f'''<figure class="ver"><figcaption><b>{lab}</b><span>{sub}</span></figcaption>
<button class="shot" data-slug="{slug}" data-ver="{ver}" aria-label="Enlarge {e(name)}, {lab}"><img loading="lazy" alt="{e(name)} home page, {lab.lower()}" src="img/{slug}-{ver}-d.jpg"></button></figure>'''
    ctrl=''
    if slug in ('permit','sqlite','gutenberg'):
        ctrl=f'<details class="ctrl"><summary>Control: Hallmark alone on this site</summary><img loading="lazy" alt="{e(name)}, built by Hallmark alone" src="img/{slug}-c-d.jpg"><p>The same site given to Hallmark with no Design Soul direction. It deals a theme: more finish at first glance, less of the subject.</p></details>'
    nav.append(f'<a href="#{slug}">{e(name)}</a>')
    secs.append(f'''<section class="site" id="{slug}">
<header><h2>{e(name)}</h2><span class="host">{host}</span></header>
<div class="row">{cols}</div>
<div class="notes">
<div class="n"><h3>What changed</h3><p>{e(story)}</p><p class="idea"><b>Round 1 idea.</b> {e(a.get("idea",""))}</p><p class="idea"><b>Round 2 idea.</b> {e(b.get("idea",""))}</p></div>
<div class="n"><h3>Reviewer's call</h3><p class="calls"><span>Round 1 {chip(v1)}</span><span>Round 2 {chip(v2)}</span></p><p><b>Weak points.</b> {e(miss)}</p><p class="small">{len(gen)} generated image{"" if len(gen)==1 else "s"} in round 2{", for the owner to approve" if gen else ""}.</p></div>
<div class="n"><h3>Independent reader</h3><dl><dt>Made with more care</dt><dd>{rd(r["care_r"])}</dd><dt>Would remember tomorrow</dt><dd>{rd(r["remember_r"])}</dd><dt>Looks more like other sites</dt><dd>{rd(r["generic_r"])}</dd></dl><blockquote>{e(r["remember_what"])}</blockquote></div>
</div>{ctrl}</section>''')
page=open('/tmp/claude-0/s/639764481071/scratchpad/work/tpl.html').read().replace('{{NAV}}',''.join(nav)).replace('{{SECTIONS}}','\n'.join(secs))
open(O+'/index.html','w').write(page); print(len(page))
