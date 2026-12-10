import re,sys
src=open(sys.argv[1]).read()
head=re.match(r'<svg[^>]*>',src).group(0)
paths=re.findall(r'<path d="([^"]+)" style="fill:(#[0-9a-f]{6})[^"]*" transform="([^"]+)"/>',src)
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1970 1232" preserveAspectRatio="xMidYMid slice" aria-hidden="true">']
for i,(d,f,t) in enumerate(paths):
    out.append(f'<path class="f" style="--i:{i}" d="{d}" fill="{f}" stroke="{f}" stroke-width="1.5" transform="{t}"/>')
out.append('</svg>')
open(sys.argv[2],'w').write(''.join(out))
print(len(paths))
