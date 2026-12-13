import json,os
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'perf.json')))
def url(y):
    b='https://www.berkshirehathaway.com/letters/'
    return None if y<1977 else b+(f'{y}.html' if y<=2003 else f'{y}ltr.pdf')
def fmt(v): return f'({-v:.1f})' if v<0 else f'{v:.1f}'
def run_svg(pitch=21.5,u=7.6,r=3.3,ink='#000080',new='#724423',link=True,labels=True,cls='run'):
    up=26; dn=10; top=4; base=top+up*u; H=base+dn*u+ (24 if labels else 4); W=len(D)*pitch
    o=[f'<svg class="{cls}" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img" aria-label="Sixty-one columns of dots, one for each year from 1965 to 2025. Each dot is five percentage points of change in the per-share market value of Berkshire. Open dots below the line are years of loss.">']
    o.append(f'<line class="base" x1="0" x2="{W:.0f}" y1="{base+.5:.1f}" y2="{base+.5:.1f}" stroke="{ink}" stroke-width="1"/>')
    for i,d in enumerate(D):
        x=i*pitch+pitch/2; y=d['y']; n=max(1,round(abs(d['b'])/5)); c=new if y==2025 else ink
        g=[f'<rect x="{i*pitch:.1f}" y="0" width="{pitch}" height="{H:.0f}" fill="transparent"/>']
        for k in range(n):
            if d['b']>=0: g.append(f'<circle cx="{x:.1f}" cy="{base-u*(k+.5):.1f}" r="{r}" fill="{c}"/>')
            else: g.append(f'<circle cx="{x:.1f}" cy="{base+u*(k+.5)+2:.1f}" r="{r-.6:.1f}" fill="#fff" stroke="{c}" stroke-width="1.2"/>')
        t=f'{y}: {fmt(d["b"])}'
        inner=f'<g class="col" style="--i:{i}" data-y="{y}" data-b="{fmt(d["b"])}" data-s="{fmt(d["s"])}"><title>{t}</title>{"".join(g)}</g>'
        if link and url(y): inner=f'<a href="{url(y)}" aria-label="{y} letter">{inner}</a>'
        o.append(inner)
        if labels and (y%10==5):
            anc='start' if y==1965 else 'end' if y==2025 else 'middle'; lx=i*pitch+1 if y==1965 else (i+1)*pitch-1 if y==2025 else x
            o.append(f'<text x="{lx:.1f}" y="{H-5:.0f}" text-anchor="{anc}" class="yl" fill="{c}">{y}</text>')
    o.append('</svg>'); return ''.join(o)
