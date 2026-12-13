import json,os
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'perf.json')))
def url(y):
    b='https://www.berkshirehathaway.com/letters/'
    return None if y<1977 else b+(f'{y}.html' if y<=2003 else f'{y}ltr.pdf')
def fmt(v): return f'({-v:.1f})' if v<0 else f'{v:.1f}'
def run_svg(pitch=21.5,u=8.8,r=4.1,ink='#000080',new='#724423',old='#a9a9d6',link=True,cls='run',small=False):
    up=26; dn=10; top=4; base=top+up*u; H=base+dn*u+24; W=len(D)*pitch
    o=[f'<svg class="{cls}" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img" aria-label="Sixty-one columns of dots, one for each year from 1965 to 2025. Each dot is five percentage points of change in the per-share market value of Berkshire. Open dots below the line are years of loss. The columns from 1977 on open that year&#8217;s letter.">']
    o.append(f'<line x1="0" x2="{W:.0f}" y1="{base+.5:.1f}" y2="{base+.5:.1f}" stroke="{ink}" stroke-width="1"/>')
    tx=12*pitch
    o.append(f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top+6*u:.0f}" y2="{H:.0f}" stroke="{ink}" stroke-width="1"/>')
    o.append(f'<text x="{tx+5:.1f}" y="{H-5:.0f}" class="yl yb" fill="{ink}">{"1977" if small else "1977: first letter here"}</text>')
    lx=(len(D)-.5)*pitch
    o.append(f'<line x1="{lx:.1f}" x2="{lx:.1f}" y1="{base+7:.0f}" y2="{H:.0f}" stroke="{new}" stroke-width="{1.2 if small else 2}" stroke-dasharray="{"1 3" if small else "2 5"}" stroke-linecap="round"/>')
    for i,d in enumerate(D):
        x=i*pitch+pitch/2; y=d['y']; n=max(1,round(abs(d['b'])/5)); c=new if y==2025 else (old if y<1977 else ink)
        g=[f'<rect x="{i*pitch:.1f}" y="0" width="{pitch}" height="{H-22:.0f}" fill="transparent"/>']
        for k in range(n):
            if d['b']>=0: g.append(f'<circle cx="{x:.1f}" cy="{base-u*(k+.5):.1f}" r="{r}" fill="{c}"/>')
            else: g.append(f'<circle cx="{x:.1f}" cy="{base+u*(k+.5)+2:.1f}" r="{r-.6:.1f}" fill="#fff" stroke="{c}" stroke-width="1.2"/>')
        inner=f'<g class="col" style="--i:{i}" data-y="{y}" data-b="{fmt(d["b"])}" data-s="{fmt(d["s"])}"><title>{y}: {fmt(d["b"])}</title>{"".join(g)}</g>'
        if link and url(y): inner=f'<a href="{url(y)}" aria-label="{y} letter">{inner}</a>'
        o.append(inner)
        if y in (1965,1985,1995,2005,2015) and not (small and y in (1985,2005)):
            anc='start' if y==1965 else 'middle'; px=i*pitch+1 if y==1965 else x
            o.append(f'<text x="{px:.1f}" y="{H-5:.0f}" text-anchor="{anc}" class="yl" fill="{ink}">{y}</text>')
    o.append('</svg>'); return ''.join(o)
import datetime
MON=['Jan.','Feb.','Mar.','Apr.','May','June','July','Aug.','Sept.','Oct.','Nov.','Dec.']
def year_svg(news,B,W=1312,small=False,ink='#000080',rule='#8a8ac4'):
    """2026 as one row: a dot at each release date; the three quarterly reports ringed; the line open after the last update."""
    H=172 if not small else 96; y0=104 if not small else 44; r=7 if not small else 3.6
    def X(m,d): return (datetime.date(2026,m,d)-datetime.date(2026,1,1)).days/365*W
    mi={n:i+1 for i,n in enumerate(['January','February','March','April','May','June','July','August','September','October','November','December'])}
    o=[f'<svg class="yr{" yr-m" if small else " yr-d"}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="The year 2026 as one line from January to December, with a dot at the date of each of the fifteen news releases and a ring at each of the three quarterly reports. The line is open after December 4.">']
    xe=X(12,4)
    o.append(f'<line x1="0" x2="{xe:.1f}" y1="{y0}" y2="{y0}" stroke="{ink}" stroke-width="1"/>')
    o.append(f'<line x1="{xe+6:.1f}" x2="{W}" y1="{y0}" y2="{y0}" stroke="{ink}" stroke-width="2" stroke-dasharray="1 7" stroke-linecap="round"/>')
    for m in range(1,13):
        x=X(m,1); o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y0}" y2="{y0+8}" stroke="{ink}" stroke-width="1"/>')
        o.append(f'<text x="{x+3:.1f}" y="{y0+24}" class="yl" fill="{ink}">{MON[m-1][0] if small else MON[m-1]}</text>')
    Q={'May 2':('1st','qtrly/links1stqtr26.html'),'August 8':('2nd','qtrly/links2ndqtr26.html'),'November 7':('3rd','qtrly/links3rdqtr26.html')}
    for d,t,u in news:
        mn,dd=d.replace(', 2026','').split(); x=X(mi[mn],int(dd)); key=f'{mn} {dd}'
        o.append(f'<a href="{B}news/{u}" aria-label="{d}"><title>{d}: {t.replace("&","&amp;")}</title><circle cx="{x:.1f}" cy="{y0}" r="{r+6}" fill="transparent"/><circle cx="{x:.1f}" cy="{y0}" r="{r}" fill="{ink}"/></a>')
        if key in Q:
            q,qu=Q[key]
            o.append(f'<circle cx="{x:.1f}" cy="{y0}" r="{r+5}" fill="none" stroke="{ink}" stroke-width="1.2"/>')
            ty=y0-r-12 if small else y0+50
            o.append(f'<a href="{B}{qu}"><text x="{x:.1f}" y="{ty}" text-anchor="middle" class="yl yb yu" fill="#800080">{q if small else q+" Quarter report"}</text></a>')
    if not small:
        for (m,d),lab,anc in (((1,2),'Jan. 2: OxyChem joins','start'),((7,24),'July 24: Taylor Morrison joins','end'),((9,18),'Sept. 18: a new Chairman','middle'),((12,1),'Dec. 1','middle')):
            x=X(m,d); o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y0-r-3}" y2="{y0-58}" stroke="{ink}" stroke-width="1"/>')
            tx=x-4 if anc=='start' else x+4 if anc=='end' else x
            o.append(f'<text x="{tx:.1f}" y="{y0-66}" text-anchor="{anc}" class="yl{" yb" if m==12 else ""}" fill="{ink}">{lab}</text>')
    o.append('</svg>'); return ''.join(o)
