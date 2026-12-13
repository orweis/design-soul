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
    if not small: o.append(f'<text x="{W:.0f}" y="{base-u*2-8:.0f}" text-anchor="end" class="yl yb" fill="{new}">10.9</text>')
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

def month_svg(news,B,W=1312,small=False,ink='#000080'):
    """2026 as the close-up of one column: one column of dots per month, a filled dot per news release (oldest at the foot),
    an open dot for each quarterly report; four events named above; the baseline dotted after December 4."""
    mi={n:i+1 for i,n in enumerate(['January','February','March','April','May','June','July','August','September','October','November','December'])}
    Q={'May 2':('1st Quarter report','qtrly/links1stqtr26.html'),'August 8':('2nd Quarter report','qtrly/links2ndqtr26.html'),'November 7':('3rd Quarter report','qtrly/links3rdqtr26.html')}
    EV={'January 2':'Jan. 2: OxyChem joins','July 24':'July 24: Taylor Morrison joins','September 18':'Sept. 18: a new Chairman','December 1':'Dec. 1'}
    if small: r,u,top,pw=5,13,26,W/12
    else: r,u,top,pw=9,22,96,W/12
    base=top+4*u+4; H=base+(30 if small else 40)
    cols={m:[] for m in range(1,13)}
    for d,t,uu in sorted(news,key=lambda x:(mi[x[0].split()[0]],int(x[0].split()[1].rstrip(',')))):
        mn,dd=d.replace(', 2026','').split(); key=f'{mn} {dd}'
        cols[mi[mn]].append(('rel',key,d,t,uu))
        if key in Q: cols[mi[mn]].append(('rep',key,)+Q[key])
    o=[f'<svg class="yr{" yr-m" if small else " yr-d"}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="The year 2026 drawn as twelve columns, one per month: a filled dot for each of the fifteen news releases and an open dot for each of the three quarterly reports. The line is open after December 4.">']
    xe=11.5*pw+pw*0.3
    o.append(f'<line x1="0" x2="{xe:.1f}" y1="{base+.5}" y2="{base+.5}" stroke="{ink}" stroke-width="1"/>')
    o.append(f'<line x1="{xe+6:.1f}" x2="{W}" y1="{base+.5}" y2="{base+.5}" stroke="{ink}" stroke-width="2" stroke-dasharray="1 7" stroke-linecap="round"/>')
    evx=[]
    for m in range(1,13):
        x=(m-.5)*pw
        o.append(f'<text x="{x:.1f}" y="{base+(16 if small else 26)}" text-anchor="middle" class="yl{" ym" if not small else ""}" fill="{ink}">{MON[m-1][0] if small else MON[m-1]}</text>')
        for k,it in enumerate(cols[m]):
            cy=base-u*(k+.5)
            if it[0]=='rel':
                _,key,d,t,uu=it
                o.append(f'<a href="{B}news/{uu}" aria-label="{d}: {t.replace("&","&amp;")}"><title>{d}: {t.replace("&","&amp;")}</title><circle cx="{x:.1f}" cy="{cy:.1f}" r="{r}" fill="{ink}"/></a>')
                if key in EV: evx.append((x,cy,EV[key],key=='December 1'))
            else:
                _,key,lab,qu=it
                o.append(f'<a href="{B}{qu}" aria-label="{lab}"><title>{lab}</title><circle cx="{x:.1f}" cy="{cy:.1f}" r="{r-.6:.1f}" fill="#fff" stroke="{ink}" stroke-width="1.6"/></a>')
    if not small:
        for x,cy,lab,b in evx:
            o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{cy-r-4:.1f}" y2="{top-30}" stroke="{ink}" stroke-width="1"/>')
            anc='start' if x<pw else ('end' if x>W-pw else 'middle')
            tx=x-4 if anc=='start' else (x+4 if anc=='end' else x)
            o.append(f'<text x="{tx:.1f}" y="{top-40}" text-anchor="{anc}" class="yl ye{" yb" if b else ""}" fill="{ink}">{lab}</text>')
    o.append('</svg>'); return ''.join(o)

def comp_svg(Y,subs,W=1312,small=False,ink='#000080'):
    """The seventy companies on the run's own scale: one column per year 1965-2026, one dot per company at the year it joined."""
    years=list(range(1965,2027)); pw=W/len(years)
    if small: r,u,top=2.3,5.4,8
    else: r,u,top=4.6,10.4,92
    url={t:u for u,t in subs}
    by={}
    for n,(y,lab,src) in sorted(Y.items(),key=lambda kv:(kv[1][0],kv[0].lower())): by.setdefault(y,[]).append((n,lab))
    mx=max(len(v) for v in by.values()); base=top+mx*u+4; H=base+(16 if small else 28)
    o=[f'<svg class="cx{" cx-m" if small else " cx-d"}" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img" aria-label="Fifty-eight of the seventy operating companies as dots on a line from 1965 to 2026, each at the year it joined Berkshire, from National Indemnity in 1967 to OxyChem and Taylor Morrison in 2026. The busiest year is 2000, with eight.">']
    o.append(f'<line x1="0" x2="{W:.0f}" y1="{base+.5:.1f}" y2="{base+.5:.1f}" stroke="{ink}" stroke-width="1"/>')
    for y in (1965,1975,1985,1995,2005,2015,2026):
        i=y-1965; x=i*pw+pw/2; anc='start' if y==1965 else ('end' if y==2026 else 'middle'); px=i*pw if y==1965 else (W if y==2026 else x)
        if small and y in (1975,1985,2005): continue
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{base+1}" y2="{base+5}" stroke="{ink}" stroke-width="1"/>')
        o.append(f'<text x="{px:.1f}" y="{base+(14 if small else 22)}" text-anchor="{anc}" class="yl" fill="{ink}">{y}</text>')
    labs=[]
    for y,items in by.items():
        x=(y-1965)*pw+pw/2
        for k,(n,lab) in enumerate(items):
            cy=base-u*(k+.5)
            o.append(f'<a href="{url[n].replace("&","&amp;")}" aria-label="{n.replace("&","&amp;")}, {y}"><title>{n.replace("&","&amp;")}, {y}</title><circle cx="{x:.1f}" cy="{cy:.1f}" r="{r}" fill="{ink}"/></a>')
        top_cy=base-u*(len(items)-.5)
        for n,lab in items:
            if lab: labs.append((x,top_cy,lab,y))
    if not small:
        # names on two levels, alternating, so neighbours never touch
        lv=[top-56,top-30]
        for j,(x,cy,lab,y) in enumerate(sorted(set((a,b,c,d) for a,b,c,d in labs))):
            pass
        grouped={}
        for x,cy,lab,y in labs: grouped.setdefault((x,cy,y),[]).append(lab)
        for j,((x,cy,y),names) in enumerate(sorted(grouped.items())):
            ly=lv[j%2]; text=' and '.join(names)
            anc='end' if x>W-120 else ('start' if x<60 else 'middle')
            o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{cy-r-4:.1f}" y2="{ly+6}" stroke="{ink}" stroke-width="1"/>')
            tx=x+4 if anc=='end' else (x-4 if anc=='start' else x)
            o.append(f'<text x="{tx:.1f}" y="{ly}" text-anchor="{anc}" class="yl" fill="{ink}"><tspan font-weight="700">{y}</tspan> {text}</text>')
    o.append('</svg>'); return ''.join(o)
