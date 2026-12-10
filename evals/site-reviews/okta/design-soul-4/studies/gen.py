head='''<!doctype html><html><head><meta name=viewport content="width=device-width"><link href="https://api.fontshare.com/v2/css?f[]=general-sans@300,400,500&display=swap" rel="stylesheet"><style>*{box-sizing:border-box;margin:0}body{font-family:"General Sans",sans-serif;color:#fbfbfa;background:#000}
.top{height:36px;font-size:13px;color:#aaa;display:flex;gap:24px;align-items:center;padding:0 64px;border-bottom:1px solid #1c1c2a}.top .r{margin-left:auto;display:flex;gap:24px}
nav{display:flex;gap:32px;align-items:center;height:80px;font-size:16px;padding:0 64px}nav .r{margin-left:auto;display:flex;gap:24px;align-items:center}.pill{background:#0131ff;padding:10px 20px;border-radius:30px}
.hero{position:relative;height:784px;padding:0 64px}h1{font-weight:300;letter-spacing:-.025em;line-height:1}.btn{display:inline-block;padding:16px 28px;border-radius:6px;font-size:18px;margin-right:12px}.b1{background:#fbfbfa;color:#191919}.b2{border:1px solid #fbfbfa}
.tabs{display:flex;gap:32px;font-size:15px;color:#bbb}</style></head><body>
<div class=top><span>Masterclass: Govern all identities at scale &nbsp;<u>Watch now</u></span><span class=r><span>+1 (800) 588-1656</span><span>Search</span><span>United States (EN)</span><span>Login</span></span></div>
<nav><img src="../../after4/assets/okta.svg" height=30 alt=Okta><span>Products</span><span>Solutions</span><span>Learning &amp; Support</span><span>Developers</span><span>Partners</span><span>Company</span><span class=r><span>Free trial</span><span class=pill>Contact us</span></span></nav>'''
img='<img src="../../after4/assets/agents-directory.png" alt="" style="%s">'
txt='<div style="%s"><h1 style="font-size:%dpx">Bring agents out of the shadows</h1><p style="font-size:20px;color:#c9c9d6;margin:28px 0 40px;max-width:460px">Okta helps you scale securely by shutting down rogue AI and protecting every identity.</p><a class="btn b1">Dive deeper</a><a class="btn b2">Contact sales</a></div>'
tabs='<div class=tabs style="position:absolute;left:64px;bottom:40px"><span>Okta secures AI</span><span>Product innovation</span><span>Oktane 2026</span></div>'
S={
'study-1-right': '<div class=hero>'+txt%("position:absolute;left:64px;top:170px;width:600px",80)+img%"position:absolute;right:-40px;top:20px;width:820px"+tabs+'</div>',
'study-2-left': '<div class=hero>'+img%"position:absolute;left:-60px;top:20px;width:820px"+txt%("position:absolute;right:64px;top:190px;width:560px",72)+tabs+'</div>',
'study-3-below': '<div class=hero>'+(txt%("position:absolute;left:64px;top:70px;width:1300px;display:grid;grid-template-columns:780px 1fr;column-gap:40px",84)).replace('<p','<div style="padding-top:8px"><p').replace('</a></div>','</a></div></div>')+img%"position:absolute;left:400px;top:330px;width:900px"+'</div>',
}
for k,v in S.items(): open(k+'.html','w').write(head+v+'</body></html>')
