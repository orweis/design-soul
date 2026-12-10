import json,html,urllib.parse
D='/home/user/design-soul/evals/site-reviews/hackernews'
S=json.load(open(D+'/design-soul-2/work/stories.json')); e=html.escape
src=open(D+'/after/index.html').read()
foot=src[src.find('</ol>')+5:]
TRI="data:image/svg+xml,"+urllib.parse.quote(open(D+'/after2/assets/triangle.svg').read().strip())
HN='https://news.ycombinator.com/'
Ysvg=open(D+'/after2/assets/y18.svg').read().strip().replace('<svg ','<svg class="ymark" role="img" aria-label="Hacker News" focusable="false" ',1)
rows=''
for s in S:
    site=f'<span class="sitebit"> (<a href="{HN}from?site={e(s["site"])}"><span class="sitestr">{e(s["site"])}</span></a>)</span>' if s['site'] else ''
    rows+=f'''<li class="story" id="{s['id']}">
<span class="rank">{s['rank']}.</span>
<span class="votelinks"><a class="vote" id="up_{s['id']}" href="{HN}vote?id={s['id']}&amp;how=up&amp;goto=news" aria-label="upvote: {e(s['title'])}" title="upvote"><span class="votearrow"></span></a></span>
<span class="title"><span class="titleline"><a class="storylink" href="{e(s['href'])}">{e(s['title'])}</a>{site}</span></span>
<span class="subtext"><span class="score" id="score_{s['id']}">{s['score']} points</span> by <a href="{HN}user?id={e(s['user'])}">{e(s['user'])}</a> <span class="age"><a href="{HN}item?id={s['id']}">{e(s['age'])}</a></span> | <a href="{HN}item?id={s['id']}">{s['comments'].replace(chr(160),'&nbsp;')}</a></span>
</li>
'''
css=open(D+'/design-soul-2/work/after2.css').read().replace('TRI_URL',TRI)
page=f'''<html lang="en" op="news">
<head>
<meta charset="utf-8">
<meta name="referrer" content="origin">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="assets/y18.svg">
<link rel="alternate" type="application/rss+xml" title="RSS" href="{HN}rss">
<title>Hacker News</title>
<style>
{css}
</style>
</head>
<body>
<a class="skip" href="#stories">Skip to stories</a>
<div id="hnmain">
<header class="bar">
<a class="mark" href="https://news.ycombinator.com">{Ysvg}</a>
<span class="pagetop"><b class="hnname"><a href="{HN}news">Hacker News</a></b><nav aria-label="Sections"><a href="{HN}newest">new</a> | <a href="{HN}front">past</a> | <a href="{HN}newcomments">comments</a> | <a href="{HN}ask">ask</a> | <a href="{HN}show">show</a> | <a href="{HN}jobs">jobs</a> | <a href="{HN}submit" rel="nofollow">submit</a></nav></span>
<span class="pagetop login"><a href="{HN}login?goto=news">login</a></span>
</header>
<main>
<ol class="stories" id="stories" aria-label="Stories" tabindex="-1" role="list">
{rows}</ol>{foot}'''
open(D+'/after2/index.html','w').write(page)
