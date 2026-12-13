import sys,json,html; sys.path.insert(0,'.')
from run import *
OUT=sys.argv[1]; L=json.load(open('links.json')); B='https://www.berkshirehathaway.com/'
e=html.escape
def wm(tag='div',cls='wm'): return f'<{tag} class="{cls}"><span class="wm-n"><b>B</b>erkshire <b>H</b>athaway <small>inc.</small></span></{tag}>'
ROWS=[('Dec. 1, 2026','Announcement of the Passing of Warren Buffett, and a Tribute from Greg Abel','news/dec0126.pdf',''),
('Notice','Fraudulent Claims Regarding Warren Buffett’s Endorsements of Investment Products and Political Candidates','webfraud.pdf',''),
('Archived','Archived: A Message from Warren Buffett','message.html',''),
('2001–2026','News Releases from Berkshire Hathaway (including archived releases from Warren Buffett)','news/2026news.html','Updated December 1, 2026'),
('1995–2026','Annual &amp; Interim Reports','reports.html','Updated November 7, 2026'),
('May 1, 2027','Annual Meeting Information','sharehold.html','Updated December 4, 2026'),
('sec.gov','Link to SEC Filings','http://www.sec.gov/cgi-bin/browse-edgar?company=berkshire+hathaway&match=&CIK=&filenum=&State=&Country=&SIC=&owner=exclude&Find=Find+Companies&action=getcompany',''),
('A to X','Links to Berkshire Operating Companies','subs/sublinks.html','70 companies'),
('2025','Greg Abel’s Letters to Berkshire Shareholders','letters/gealetters.html','Updated February 28, 2026'),
('2022–2026','Berkshire Hathaway Energy Investor Presentations','bhenergy/bhenergypresentations.html',''),
('1977–2024','Warren Buffett’s Letters to Berkshire Shareholders','letters/letters.html','Updated February 22, 2025'),
('Standing','Corporate Governance','govern/govern.html','9 documents'),
('2014','Berkshire’s 50th Anniversary Letters from Warren Buffett &amp; Charlie Munger: Past, Present and Future','SpecialLetters/WEBCTMLtr.html',''),
('A and B','Common Stock Information','brkshareholderinfo/brkshareholderinfo.html','2 documents'),
('1997–2009','Charlie Munger’s Letters to Wesco Shareholders','wesco/WescoHome.html',''),
('Standing','Sustainability','sustainability/sustainabilityintro.html','2 documents')]
def U(u): return e(u if u.startswith('http') else B+u)
rows=''.join(f'<li{" class=lead" if i==0 else ""}><span class="y">{y}</span><a href="{U(u)}">{t}</a>{f"<span class=n>{n}</span>" if n else ""}</li>' for i,(y,t,u,n) in enumerate(ROWS))
# table
def trow(d):
    y=d['y']; yl=f'<a href="{url(y)}">{y}</a>' if url(y) else str(y)
    cls=' class="new"' if y==2025 else ''; pc="%" if y in (1965,1986,2006) else ""
    lb=' class="loss"' if d['b']<0 else ''; ls=' class="loss"' if d['s']<0 else ''
    return f'<tr{cls}><th scope="row">{yl}</th><td class="ld" aria-hidden="true"></td><td{lb}>{fmt(d["b"])}{pc}</td><td{ls}>{fmt(d["s"])}{pc}</td></tr>'
def tcol(a,b,extra=''):
    return f'<table class="perf"><thead><tr><th scope="col">Year</th><td></td><th scope="col">Berkshire</th><th scope="col">S&amp;P 500</th></tr></thead><tbody>{"".join(trow(d) for d in D[a:b])}{extra}</tbody></table>'
tot='<tr class="tot"><th scope="row" colspan="2">Compounded Annual Gain – 1965-2025</th><td>19.7%</td><td>10.5%</td></tr><tr class="tot"><th scope="row" colspan="2">Overall Gain – 1964-2025</th><td>6,099,294%</td><td>46,061%</td></tr>'
table=tcol(0,21)+tcol(21,41)+tcol(41,61)
tots='<table class="perf tots"><tbody>'+tot.replace('colspan="2"','')+'</tbody></table>'
years=''.join(f'<a href="{url(y)}"{" class=new" if y==2025 else ""}>{y}</a> ' for y in range(1977,2026))
news=''.join(f'<li{" class=lead" if i==0 else ""}><span class="y">{d.replace(", 2026","")}</span><a href="{B}news/{u}">{e(t)}</a></li>' for i,(d,t,u) in enumerate(L['news']))
GV={'Wesco':'Wesco%20Form%208937%20Report%20of%20Organizational%20Actions%20Affecting%20Basis%20in%20Securitites.pdf'}
gov=''.join(f'<li><a href="{U(("govern/" if not u.startswith("http") else "")+GV.get(u,u).replace(chr(9),""))}">{e(t)}</a></li>' for u,t in L['gov'][1:])
subs=sorted(L['subs'],key=lambda x:x[1].lower())
new26={'OxyChem - Occidental Chemical Corp.':'2026','Taylor Morrison':'2026'}
comp=''.join(f'<li{" class=j" if t in new26 else ""}><a href="{e(u)}">{e(t)}</a>{" <span>joined 2026</span>" if t in new26 else ""}</li>' for u,t in subs)
bhe=' '.join(f'<a href="{B}bhenergy/BHE{y}InvestPresent.pdf">{y}</a>' for y in range(2026,2021,-1))
AST='<p class="ast" aria-hidden="true">* * * * * * * * * * * *</p>'
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Berkshire Hathaway Inc.</title>
<meta name="description" content="Berkshire Hathaway Inc., 3555 Farnam Street, Omaha, NE 68131. Official Home Page.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=STIX+Two+Text:ital,wght@0,400;0,700;1,400;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#list">Skip to the list</a>
<header class="mast">
  <div class="wrap mast-in">
    {wm('p')}
    <p class="addr">3555 Farnam Street <span aria-hidden="true">·</span> Omaha, NE 68131<br><strong>Official Home Page</strong></p>
    <details class="menu"><summary>Contents</summary>
      <nav aria-label="Contents"><a href="#list">The list</a><a href="#y2026">2026</a><a href="#letters">Letters</a><a href="#table">The table</a><a href="#standing">Standing documents</a><a href="#companies">Companies</a><a href="#next">The next row</a></nav>
    </details>
    <p class="upd">Updated December 4, 2026</p>
    <nav class="toc" aria-label="Contents"><a href="#y2026">2026</a><a href="#letters">Letters</a><a href="#table">The table</a><a href="#standing">Standing documents</a><a href="#companies">Companies</a></nav>
  </div>
</header>
<main>
<section class="open" aria-labelledby="h1">
  <div class="wrap">
    <div class="stage">
      <h1 id="h1">Every year since&nbsp;1965.</h1>
      <figure class="runfig">
        <div class="run-d">{run_svg(21.5,8.8,4.1)}</div>
        <a class="run-m" href="#table" aria-label="The table, 1965 to 2025">{run_svg(6,4.4,2.05,link=False,cls='run')}</a>
        <p class="ann a76" aria-hidden="true">1976 <i></i> 129.3</p>
        <p class="ann a74" aria-hidden="true">1974 <i></i> (48.7)</p>
        <figcaption>
          <p class="key"><b>From 1977 on, each year opens the letter written about it.</b> One dot is five percentage points of change in the per-share market value of Berkshire. Open dots are a year of loss. <span class="hands">1965–2024, Warren E. Buffett. 2025, Gregory E. Abel.</span></p>
          <p class="act"><span id="readout" class="readout"><b>2025</b><i aria-hidden="true"></i><span>10.9</span></span><a class="btn" id="cta" href="{B}letters/2025ltr.pdf">Read the 2025 letter</a></p>
        </figcaption>
      </figure>
    </div>
    <ul class="rows" id="list">{rows}</ul>
  </div>
</section>
{AST}
<section class="sec y26" id="y2026" aria-labelledby="h-26">
  <div class="wrap grid">
    <header class="sh"><p class="rh">2026</p><h2 id="h-26">The year still open.</h2><p class="lede">Fifteen news releases, three quarterly reports and two companies joined. The letter comes as part of the annual report.</p></header>
    <div class="newsc">
      <h3>News releases, 2026</h3>
      <ul class="rows one">{news}</ul>
      <p class="more"><a href="{B}news/2026news.html">All news releases, 2001–2026 and before</a></p>
    </div>
    <div class="repc">
      <h3>Reports</h3>
      <table class="rep"><thead><tr><th scope="col">Year</th><th scope="col">1st Quarter</th><th scope="col">2nd Quarter</th><th scope="col">3rd Quarter</th><th scope="col">Annual</th></tr></thead>
      <tbody><tr><th scope="row">2026</th><td><a href="{B}qtrly/links1stqtr26.html">1st</a></td><td><a href="{B}qtrly/links2ndqtr26.html">2nd</a></td><td><a href="{B}qtrly/links3rdqtr26.html">3rd</a></td><td class="nyw"><i>not yet</i></td></tr>
      <tr><th scope="row">2025</th><td><a href="{B}qtrly/links1stqtr25.html">1st</a></td><td><a href="{B}qtrly/links2ndqtr25.html">2nd</a></td><td><a href="{B}qtrly/links3rdqtr25.html">3rd</a></td><td><a href="{B}2025ar/linksannual25.html">Year</a></td></tr></tbody></table>
      <p class="more"><a href="{B}reports.html">Annual &amp; interim reports, 1995–2026</a></p>
      <figure class="cover"><a href="{B}2025ar/linksannual25.html"><img src="assets/annual-report-2025-cover.png" width="908" height="1183" alt="The cover of the 2025 Annual Report: a plain brown field with one white vertical rule and the name Berkshire Hathaway Inc."></a>
      <figcaption><p><b>2025 Annual Report.</b> The newest. The next one is where the 2026 letter will appear.</p>
      <ul class="facts"><li><span class="y">Jan. 2</span><span>OxyChem joined the operating companies.</span></li><li><span class="y">Jul. 24</span><span>Taylor Morrison joined them.</span></li><li><span class="y">May 1, 2027</span><span><a href="{B}sharehold.html">The 2027 Shareholder Meeting</a> will be held. More details to follow.</span></li></ul></figcaption></figure>
    </div>
  </div>
</section>
{AST}
<section class="sec let" id="letters" aria-labelledby="h-let">
  <div class="wrap grid">
    <header class="sh"><p class="rh">1977–2025</p><h2 id="h-let">Read it in the words it was written&nbsp;in.</h2><p class="lede">Forty-eight letters by Warren E. Buffett, 1977 to 2024. One, so far, by Gregory E. Abel.</p></header>
    <figure class="pg p24"><a href="{B}letters/2024ltr.pdf"><img src="assets/letter-2024-page-1.png" width="1100" height="889" loading="lazy" alt="The first page of the 2024 letter. It begins: To the Shareholders of Berkshire Hathaway Inc.: This letter comes to you as part of Berkshire’s annual report."></a>
      <figcaption><span class="y">2024</span><span><b>The last of forty-eight.</b> “At 94, it won’t be long before Greg Abel replaces me as CEO and will be writing the annual letters.” <a href="{B}letters/2024ltr.pdf">Read the 2024 letter</a></span></figcaption></figure>
    <figure class="pg p25"><a href="{B}letters/2025ltr.pdf"><img src="assets/letter-2025-page-1.png" width="1100" height="889" loading="lazy" alt="The first page of the 2025 letter. It begins: To My Fellow Berkshire Shareholders, Warren Buffett is arguably the greatest investor of all time."></a>
      <figcaption><span class="y new">2025</span><span><b>The first.</b> “I am honored by our Board’s decision to appoint me CEO of Berkshire and humbled to succeed Warren as I write my first annual letter to you.” <a href="{B}letters/2025ltr.pdf">Read the 2025 letter</a></span></figcaption></figure>
    <div class="also">
      <ul class="rows one">
        <li><span class="y">2014</span><span>Berkshire’s 50th anniversary letters: <a href="{B}SpecialLetters/WEB%20past%20present%20future%202014.pdf">Warren’s letter</a> and <a href="{B}SpecialLetters/CTM%20past%20present%20future%202014.pdf">Charlie’s letter</a></span></li>
        <li><span class="y">1997–2009</span><a href="{B}wesco/WescoHome.html">Charlie Munger’s Letters to Wesco Shareholders</a></li>
        <li><span class="y">1965–2024</span><span>A book compiles the full unedited versions of each of Warren Buffett’s letters. <a href="https://shop.ingramspark.com/b/084?params=RWMLgPMF5zpy6nosCqjAEDrnEGv4uQf6GDilKrIVWXt">It is for sale at this link</a></span></li>
        <li><span class="y">Archived</span><a href="{B}message.html">A Message from Warren Buffett</a></li>
        <li><span class="y">Notice</span><span>Seen his name on something else? <a href="{B}webfraud.pdf">Fraudulent Claims Regarding Warren Buffett’s Endorsements</a></span></li>
      </ul>
    </div>
    <aside class="mem"><p class="rh">Warren E. Buffett, 1930–2026</p><blockquote><p>“Asked once how he wished to be remembered, Warren chose the same word he used for his father: teacher.”</p></blockquote><p class="by">Greg Abel, December 1, 2026. <a href="{B}news/dec0126.pdf">Read the announcement and the tribute</a></p></aside>
    <nav class="yrs" aria-label="Letters by year"><p class="rh">Every letter, by year</p><p class="yl">{years}</p></nav>
  </div>
</section>
<section class="sec tab" id="table" aria-labelledby="h-tab">
  <div class="wrap">
    <header class="th"><p class="rh">1965–2025</p><h2 id="h-tab">Berkshire’s Performance vs. the S&amp;P 500</h2><p class="lede">The run at the top of this page, as the annual report prints it. Losses are in parentheses. From 1977 on, the year opens its letter.</p><p class="colh">Annual percentage change: in per-share market value of Berkshire, and in the S&amp;P 500 with dividends included.</p></header>
    <div class="perfs">{table}</div>
    {tots}
    <p class="note"><b>Note:</b> Data are for calendar years with these exceptions: 1965 and 1966, year ended 9/30; 1967, 15 months ended 12/31.</p>
    <p class="folio"><a href="{B}letters/2025ltr.pdf">2025 letter, pages 19 and 20</a></p>
  </div>
</section>
<section class="sec std" id="standing" aria-labelledby="h-std">
  <div class="wrap grid">
    <header class="sh"><p class="rh">No year</p><h2 id="h-std">What does not change with the&nbsp;year.</h2></header>
    <div class="docs">
      <h3><a href="{B}govern/govern.html">Corporate Governance</a></h3><ul class="plain lead1">{gov}</ul>
      <h3><a href="{B}brkshareholderinfo/brkshareholderinfo.html">Common Stock Information</a></h3><ul class="plain"><li><a href="{B}brkshareholderinfo/compab.pdf">Comparative Rights and Relative Prices of Class A and B Stock</a></li><li><a href="{B}brkshareholderinfo/transferagentinfo.pdf">Common stock and stock transfer agent information</a></li></ul>
      <h3><a href="{B}sustainability/sustainabilityintro.html">Sustainability</a></h3><ul class="plain"><li><a href="{B}sustainability/brkdiversity.html">Berkshire Hathaway EEO1-Data</a></li><li><a href="{B}sustainability/sustainability.html">Berkshire Hathaway Sustainability</a></li></ul>
      <h3>Elsewhere</h3><ul class="plain"><li><a href="{U(ROWS[6][2])}">Link to SEC Filings</a></li><li><a href="{B}bhenergy/bhenergypresentations.html">Berkshire Hathaway Energy Investor Presentations</a>: {bhe}</li></ul>
    </div>
    <div class="comp" id="companies">
      <h3><a href="{B}subs/sublinks.html">Berkshire Operating Companies</a></h3>
      <p class="cnt">Seventy, from Acme Brick Company to XTRA Corporation.</p>
      <ul class="cl">{comp}</ul>
    </div>
  </div>
</section>
{AST}
<section class="sec end" id="next" aria-labelledby="h-end">
  <div class="wrap">
    <h2 id="h-end" class="vh">The next row</h2>
    <div class="last" aria-hidden="true"><p><b>2023</b><i></i><span>15.8</span><span>26.3</span></p><p><b>2024</b><i></i><span>25.5</span><span>25.0</span></p><p class="new"><b>2025</b><i></i><span>10.9</span><span>17.9</span></p></div>
    <p class="nextrow"><b>2026</b><i aria-hidden="true"></i><em>not yet written</em></p>
    <div class="endgrid">
      <p class="endp">The letter comes as part of the annual report. Until the next one, the newest letter is the one for 2025, and the forty-eight before it are all here.</p>
      <p class="endact"><a class="btn" href="{B}letters/2025ltr.pdf">Read the 2025 letter</a> <a class="alt" href="{B}letters/1977.html">or start at 1977</a></p>
    </div>
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap">
    <p class="endmark" aria-hidden="true">— END —</p>
    <div class="fgrid">
      <div class="fa">{wm('p')}<p>3555 Farnam Street<br>Omaha, NE 68131</p></div>
      <p class="fc">If you have any comments about our WEB page, you can write us at the address shown above. However, due to the limited number of personnel in our corporate office, we are unable to provide a direct response.</p>
      <p class="geico"><a href="http://www.geico.com/"><img src="assets/geico.gif" width="75" height="15" alt="GEICO logo"></a><br>FOR A FREE CAR INSURANCE RATE QUOTE THAT COULD SAVE YOU SUBSTANTIAL MONEY<br><a href="http://www.geico.com/">WWW.GEICO.COM</a> OR CALL 1-888-395-6349, 24 HOURS A DAY</p>
    </div>
    <p class="legal"><a href="{B}disclaimer.html">Legal Disclaimer</a> <span>Copyright © 1977-2026 <b>Berkshire Hathaway Inc.</b></span> <span class="concept">Unofficial design concept. Not affiliated with Berkshire Hathaway Inc.</span></p>
  </div>
</footer>
<script src="run.js"></script>
</body>
</html>
'''
open(OUT+'/index.html','w').write(page); print(len(page))
