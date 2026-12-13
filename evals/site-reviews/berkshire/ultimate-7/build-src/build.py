import sys,json,html; sys.path.insert(0,'.')
from run import *
from run import year_svg
OUT=sys.argv[1]; L=json.load(open('links.json')); B='https://www.berkshirehathaway.com/'
e=html.escape
def wm(tag='div',cls='wm'): return f'<{tag} class="{cls}"><span class="wm-n"><b>B</b>erkshire <b>H</b>athaway <small>inc.</small></span></{tag}>'
LEFT=[('Dec. 1, 2026','Announcement of the Passing of Warren Buffett, and a Tribute from Greg Abel','news/dec0126.pdf',''),
('2001–2026','News Releases from Berkshire Hathaway (including archived releases from Warren Buffett)','news/2026news.html','Updated December 1, 2026'),
('1995–2026','Annual &amp; Interim Reports','reports.html','Updated November 7, 2026'),
('May 1, 2027','Annual Meeting Information','sharehold.html','Updated December 4, 2026'),
('2025','Greg Abel’s Letters to Berkshire Shareholders','letters/gealetters.html','Updated February 28, 2026'),
('1977–2024','Warren Buffett’s Letters to Berkshire Shareholders','letters/letters.html','Updated February 22, 2025'),
('2014','Berkshire’s 50th Anniversary Letters from Warren Buffett &amp; Charlie Munger: Past, Present and Future','SpecialLetters/WEBCTMLtr.html',''),
('1997–2009','Charlie Munger’s Letters to Wesco Shareholders','wesco/WescoHome.html','')]
SEC='http://www.sec.gov/cgi-bin/browse-edgar?company=berkshire+hathaway&match=&CIK=&filenum=&State=&Country=&SIC=&owner=exclude&Find=Find+Companies&action=getcompany'
RIGHT=[('2022–2026','Berkshire Hathaway Energy Investor Presentations','bhenergy/bhenergypresentations.html',''),
('1967–2026','Links to Berkshire Operating Companies','subs/sublinks.html','70 companies'),
('Standing','Fraudulent Claims Regarding Warren Buffett’s Endorsements of Investment Products and Political Candidates','webfraud.pdf',''),
('','Archived: A Message from Warren Buffett','message.html',''),
('','Link to SEC Filings',SEC,''),
('','Corporate Governance','govern/govern.html','9 documents'),
('','Common Stock Information','brkshareholderinfo/brkshareholderinfo.html','2 documents'),
('','Sustainability','sustainability/sustainabilityintro.html','2 documents')]
ROWS=[r for pair in zip(LEFT,RIGHT) for r in pair]
def U(u): return e(u if u.startswith('http') else B+u)
rows=''.join(f'<li class="{"lead" if i==0 else ""}{" stg" if y=="Standing" else ""}{" ing" if (i%2 and not y) else ""}"><span class="y">{y}</span><a href="{U(u)}">{t}</a>{f"<span class=n>{n}</span>" if n else ""}</li>' for i,(y,t,u,n) in enumerate(ROWS))
# table
def trow(d):
    y=d['y']; yl=f'<a href="{url(y)}">{y}</a>' if url(y) else str(y)
    cls=' class="new"' if y==2025 else ''; pc="%" if y in (1965,1986,2007) else ""
    lb=' class="loss"' if d['b']<0 else ''; ls=' class="loss"' if d['s']<0 else ''
    return f'<tr{cls}><th scope="row">{yl}</th><td class="ld" aria-hidden="true"></td><td{lb}>{fmt(d["b"])}{pc}</td><td{ls}>{fmt(d["s"])}{pc}</td></tr>'
def tcol(a,b,extra=''):
    return f'<table class="perf"><thead><tr><th scope="col">Year</th><td></td><th scope="col">Berkshire</th><th scope="col">S&amp;P 500</th></tr></thead><tbody>{"".join(trow(d) for d in D[a:b])}{extra}</tbody></table>'
tot='<tr class="tot"><th scope="row" colspan="2">Compounded Annual Gain – 1965-2025</th><td>19.7%</td><td>10.5%</td></tr><tr class="tot"><th scope="row" colspan="2">Overall Gain – 1964-2025</th><td>6,099,294%</td><td>46,061%</td></tr>'
table=tcol(0,21)+tcol(21,42)+'<div>'+tcol(42,61)+'<table class="tots"><tbody>'+tot.replace(' colspan="2"','')+'</tbody></table></div>'
tots='<table class="perf tots"><tbody>'+tot.replace('colspan="2"','')+'</tbody></table>'
years=''.join(f'<a href="{url(y)}"{" class=new" if y==2025 else ""}>{y}</a> ' for y in range(1977,2026))
news=''.join(f'<li{" class=lead" if i==0 else ""}><span class="y">{d.replace(", 2026","")}</span><a href="{B}news/{u}">{e(t)}</a></li>' for i,(d,t,u) in enumerate(L['news']))
GV={'Wesco':'Wesco%20Form%208937%20Report%20of%20Organizational%20Actions%20Affecting%20Basis%20in%20Securitites.pdf'}
gov=''.join(f'<li><a href="{U(("govern/" if not u.startswith("http") else "")+GV.get(u,u).replace(chr(9),""))}">{e(t)}</a></li>' for u,t in L['gov'][1:])
subs=sorted(L['subs'],key=lambda x:x[1].lower()); url_={t:u for u,t in subs}
new26={'OxyChem - Occidental Chemical Corp.':'2026','Taylor Morrison':'2026'}
comp=''.join(f'<li{" class=j" if t in new26 else ""}><a href="{e(u)}">{e(t)}</a>{" <i>joined 2026</i>" if t in new26 else ""}</li>' for u,t in subs)
from compyears import Y
from run import comp_svg, month_svg
cy=sorted(Y.items(),key=lambda kv:(kv[1][0],kv[0].lower()))
cyrows=''.join(f'<li{" class=j" if y==2026 else ""}><span class="y">{y}</span><a href="{e(url_[n])}">{e(n)}</a></li>' for n,(y,lab,src) in cy)
unplaced=', '.join(f'<a href="{e(u)}">{e(t)}</a>' for u,t in subs if t not in Y)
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
      <nav aria-label="Contents"><a href="#list">The list</a><a href="#letters">Letters</a><a href="#table">The table</a><a href="#companies">Companies</a><a href="#standing">Standing documents</a><a href="#y2026">2026</a><a href="#next">The next row</a></nav>
    </details>
    <p class="upd">Updated December 4, 2026</p>
    <nav class="toc" aria-label="Contents"><a href="#letters">Letters</a><a href="#table">The table</a><a href="#companies">Companies</a><a href="#standing">Standing documents</a><a href="#y2026">2026</a></nav>
  </div>
</header>
<main>
<section class="open" aria-labelledby="h1">
  <div class="wrap">
    <div class="stage">
      <h1 id="h1">Every year since&nbsp;1965.</h1>
      <figure class="runfig">
        <div class="run-d">{run_svg()}</div>
        <a class="run-m" href="#table" aria-label="The table, 1965 to 2025">{run_svg(6,4.4,2.05,link=False,small=True)}</a>
        <p class="ann a76" aria-hidden="true">1976 <i></i> 129.3</p>
        <p class="ann a74" aria-hidden="true">1974 <i></i> (48.7)</p>
        <figcaption>
          <p class="key"><b>From 1977 on, each year opens the letter written about it.</b> One dot is five percentage points of change in the per-share market value of Berkshire. Open dots are a year of loss. <span class="hands">1965–2024, Warren E. Buffett. 2025, Gregory E. Abel.</span></p>
          <p class="act" id="readout"><a class="cta" id="cta" href="{B}letters/2025ltr.pdf">Read the 2025 letter</a><i aria-hidden="true"></i><b>2025</b></p>
        </figcaption>
      </figure>
    </div>
    <ul class="rows" id="list">{rows}</ul>
  </div>
</section>
{AST}
<section class="sec let" id="letters" aria-labelledby="h-let">
  <div class="wrap grid">
    <header class="sh"><p class="rh">1977–2025</p><h2 id="h-let">Read it in the words it was written&nbsp;in.</h2><p class="lede">Forty-eight letters by Warren E. Buffett, 1977 to 2024. One, so far, by Gregory E. Abel.</p></header>
    <figure class="pg p24"><a href="{B}letters/2024ltr.pdf"><img src="assets/letter-2024-page-1.png" width="1100" height="880" loading="lazy" alt="The first page of the 2024 letter. It begins: To the Shareholders of Berkshire Hathaway Inc.: This letter comes to you as part of Berkshire’s annual report."></a>
      <figcaption><span class="y">2024</span><span><b>The last of forty-eight.</b> “At 94, it won’t be long before Greg Abel replaces me as CEO and will be writing the annual letters.” <a href="{B}letters/2024ltr.pdf">Read the 2024 letter</a></span></figcaption></figure>
    <figure class="pg p25"><a href="{B}letters/2025ltr.pdf"><img src="assets/letter-2025-page-1.png" width="1100" height="880" loading="lazy" alt="The first page of the 2025 letter. It begins: To My Fellow Berkshire Shareholders, Warren Buffett is arguably the greatest investor of all time."></a>
      <figcaption><span class="y new">2025</span><span><b>The first.</b> “I am honored by our Board’s decision to appoint me CEO of Berkshire and humbled to succeed Warren as I write my first annual letter to you.” <a href="{B}letters/2025ltr.pdf">Read the 2025 letter</a></span></figcaption></figure>
  </div>
</section>
<section class="sec mem" id="teacher" aria-labelledby="h-mem">
  <div class="wrap">
  <div class="memg">
    <div class="memq">
    <h2 class="rh" id="h-mem">Warren E. Buffett, 1930–2026</h2>
    <blockquote><p>“Asked once how he wished to be remembered, Warren chose the same word he used for his father: teacher.”</p></blockquote>
    <p class="by">Greg Abel, December 1, 2026. <a href="{B}news/dec0126.pdf">Read the announcement and the tribute</a></p>
    </div>
    <figure class="l77"><a href="{B}letters/1977.html"><img src="assets/letter-1977-open.png" width="1060" height="505" loading="lazy" alt="The opening of the 1977 letter, as Berkshire publishes it: BERKSHIRE HATHAWAY INC. To the Stockholders of Berkshire Hathaway Inc.: Operating earnings in 1977 of $21,904,000, or $22.54 per share, were moderately better than anticipated a year ago."><img class="sig" src="assets/letter-1977-sign.png" width="1060" height="110" loading="lazy" alt="Its close: Warren E. Buffett, Chairman. March 14, 1978."></a>
      <figcaption><span class="y">1977</span><span><b>The earliest here.</b> The first of his forty-eight letters on this site. <a href="{B}letters/1977.html">Read the 1977 letter</a></span></figcaption></figure>
  </div>
  </div>
</section>
{AST}
<section class="sec tab" id="table" aria-labelledby="h-tab">
  <div class="wrap">
    <header class="th"><p class="rh">1965–2025</p><h2 id="h-tab">Berkshire’s Performance vs. the S&amp;P 500</h2><p class="lede">The run at the top of this page, as the annual report prints it. Losses are in parentheses. From 1977 on, the year opens its letter.</p><p class="colh">Annual percentage change: in per-share market value of Berkshire, and in the S&amp;P 500 with dividends included.</p></header>
    <div class="perfs">{table}</div>
    <p class="note"><b>Note:</b> Data are for calendar years with these exceptions: 1965 and 1966, year ended 9/30; 1967, 15 months ended 12/31.</p>
    <p class="folio"><a href="{B}letters/2025ltr.pdf">2025 letter, pages 19 and 20</a></p>
  </div>
</section>
<section class="sec cos" id="companies" aria-labelledby="h-cos">
  <div class="wrap">
    <header class="sh"><p class="rh">1967–2026</p><h2 id="h-cos">Seventy companies, by the year each&nbsp;joined.</h2><p class="lede">Each dot is one company, at the year Berkshire’s letters, annual report or news releases give for its purchase.</p></header>
    <figure class="cxfig">{comp_svg(Y,L['subs'])}{comp_svg(Y,L['subs'],W=366,small=True)}</figure>
    <ul class="rows cy">{cyrows}</ul>
    <p class="unp"><b>Not on the line.</b> For these twelve, the documents read for this page give no year: {unplaced}.</p>
    <p class="more"><a href="{B}subs/sublinks.html">Berkshire Operating Companies, A to X</a></p>
  </div>
</section>
<section class="sec std" id="standing" aria-labelledby="h-std">
  <div class="wrap">
    <h2 id="h-std" class="h3l">What does not change with the year.</h2>
    <div class="docs4">
      <div><h3><a href="{B}govern/govern.html">Corporate Governance</a></h3><ul class="plain lead1">{gov}</ul></div>
      <div><h3><a href="{B}brkshareholderinfo/brkshareholderinfo.html">Common Stock Information</a></h3><ul class="plain"><li><a href="{B}brkshareholderinfo/compab.pdf">Comparative Rights and Relative Prices of Class A and B Stock</a></li><li><a href="{B}brkshareholderinfo/transferagentinfo.pdf">Common stock and stock transfer agent information</a></li></ul>
      <h3><a href="{B}sustainability/sustainabilityintro.html">Sustainability</a></h3><ul class="plain"><li><a href="{B}sustainability/brkdiversity.html">Berkshire Hathaway EEO1-Data</a></li><li><a href="{B}sustainability/sustainability.html">Berkshire Hathaway Sustainability</a></li></ul></div>
      <div><h3>Elsewhere</h3><ul class="plain"><li><a href="{e(SEC)}">Link to SEC Filings</a></li><li><a href="{B}bhenergy/bhenergypresentations.html">Berkshire Hathaway Energy Investor Presentations</a>: {bhe}</li><li><a href="{B}webfraud.pdf">Fraudulent Claims Regarding Warren Buffett’s Endorsements of Investment Products and Political Candidates</a></li><li><a href="{B}message.html">Archived: A Message from Warren Buffett</a></li></ul></div>
    </div>
  </div>
</section>
{AST}
<section class="sec y26" id="y2026" aria-labelledby="h-26">
  <div class="wrap">
    <header class="sh"><p class="rh">2026</p><h2 id="h-26">The year still open.</h2><p class="lede">Month by month: fifteen news releases (filled) and three quarterly reports (open). Two companies joined.</p></header>
    <figure class="yrfig">{month_svg(L['news'],B)}{month_svg(L['news'],B,W=366,small=True)}</figure>
    <h3>News releases, 2026</h3>
    <ul class="rows nw">{news}</ul>
    <p class="more"><a href="{B}news/2026news.html">All news releases, 2001–2026 and before</a></p>
    <div class="y26g">
      <div class="repc">
        <h3>Reports</h3>
        <ul class="rows one rp">
          <li><span class="y">2026</span><span><a href="{B}qtrly/links1stqtr26.html">1st Quarter</a> <a href="{B}qtrly/links2ndqtr26.html">2nd Quarter</a> <a href="{B}qtrly/links3rdqtr26.html">3rd Quarter</a></span></li>
          <li><span class="y">2025</span><span><a href="{B}qtrly/links1stqtr25.html">1st Quarter</a> <a href="{B}qtrly/links2ndqtr25.html">2nd Quarter</a> <a href="{B}qtrly/links3rdqtr25.html">3rd Quarter</a> <a href="{B}2025ar/linksannual25.html">Annual Report</a></span></li>
        </ul>
        <p class="more"><a href="{B}reports.html">Annual &amp; Interim Reports, 1995–2026</a></p>
      </div>
      <div class="stc">
        <h3>Still to come</h3>
        <p class="big27">May 1, 2027</p><p class="b27"><a href="{B}sharehold.html">The 2027 Shareholder Meeting</a> will be held. More details to follow.</p>
      </div>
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
      <p class="endact"><a class="cta" href="{B}letters/2025ltr.pdf">Read the 2025 letter</a> <a class="alt" href="{B}letters/1977.html">or start at 1977</a></p>
    </div>
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap">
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
