import re,json,sys
root='/home/user/design-soul/evals/site-reviews/arxiv/'
h=open(root+'after/index.html').read()
day=json.load(open(root+'design-soul-2/work/day.json'))
order=['astro-ph','cond-mat','gr-qc','hep-ex','hep-lat','hep-ph','hep-th','math-ph','nlin','nucl-ex','nucl-th','physics','quant-ph','math','cs','q-bio','q-fin','stat','eess','econ']
label={'cs':'CoRR'}
total=sum(day[c]['new'] for c in order)
DATE='Wednesday, 9&nbsp;December 2026'
lines=h.split('\n')
head='\n'.join(lines[:33])  # through </header>
head=head.replace('<link rel="stylesheet" href="style.css">','<link rel="stylesheet" href="style.css">\n<meta property="og:title" content="arXiv.org e-Print archive">')
# sections 50-57 (1-based) and about 58-65
fields='\n'.join(lines[49:57])
about='\n'.join(lines[57:65])
form=re.search(r'<form name="home-adv-search".*?</form>',h,re.S).group(0)
jump=lines[46].strip()
foot='\n'.join(lines[67:])
# counts beside "new" in the index
def addcount(m):
    code=m.group(2); n=day[code]['new']
    return f'{m.group(1)}>new <span class="cnt">{n}</span></a>'
fields=re.sub(r'(<a id="new-[^"]*" aria-labelledby="[^"]*" href="https://arxiv.org/list/([a-z-]+)/new")>new</a>',addcount,fields)
assert fields.count('class="cnt"')==20, fields.count('class="cnt"')
tiles=''.join(f'<li><a href="https://arxiv.org/list/{c}/new" aria-label="{label.get(c,c)}: {day[c]["new"]} new submissions"><span class="t-code">{label.get(c,c)}</span><span class="t-n">{day[c]["new"]:,}</span></a></li>' for c in order)
daysec=f'''<main id="content">
<section class="day" aria-labelledby="h-day">
  <div class="container day-in">
    <p class="lede">arXiv is a free distribution service and an open-access archive for more than 3.2&nbsp;million scholarly articles in the fields of physics, mathematics, computer science, quantitative biology, quantitative finance, statistics, electrical engineering and systems science, and economics. <span class="note">Materials on this site are not peer-reviewed by arXiv.</span></p>
    <h1 id="h-day"><span class="h-line">New listings for Wednesday,</span> <span class="h-line">9&nbsp;December&nbsp;2026</span></h1>
    <p class="day-sum">{total:,} new submissions across twenty archives. <a href="https://arxiv.org/catchup">Catchup</a></p>
    <ol class="tiles">{tiles}</ol>
  </div>
</section>
<section class="browse" aria-labelledby="h-browse">
  <div class="container browse-in">
    <h2 id="h-browse">Subject search and browse</h2>
    {form}
    {jump}
  </div>
</section>
<div class="container index">
{fields}
{about}
</div>
</main>'''
foot=foot.replace('<p class="ack">','<p class="source">Counts from each archive&rsquo;s new listing for '+DATE+'.</p>\n    <p class="ack">')
out=head+'\n'+daysec+'\n'+foot
open(root+'after2/index.html','w').write(out)
print(total, len(out))
