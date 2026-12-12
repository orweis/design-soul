"""Make the review page's JPEGs from the captures. Usage: python3 images.py <out-img-dir> [b|r3|r4|r5|r6 ...]"""
import sys, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]
WHICH = sys.argv[2:] or ['b', 'r3', 'r4']
SLUGS = 'permit phean cerbos okta opa casbin keycloak openfga sqlite arxiv hackernews berkshire lingscars gutenberg archive craigslist authzed descope'.split()
SRC = {
    'b':  ('before', {'d': 'before-desktop-fold.png', 'm': 'before-mobile-fold.png', 'f': 'before-desktop-full.png'}),
    'r3': ('after3', {'d': 'after3-fold.png', 'm': 'after3-mobile.png', 'f': 'after3-full.png'}),
    'r4': ('after4', {'d': 'after4-fold.png', 'm': 'after4-mobile.png', 'f': 'after4-full.png'}),
    'r5': ('after5', {'d': 'after5-fold.png', 'm': 'after5-mobile.png', 'f': 'after5-full.png'}),
    'r6': ('after6', {'d': 'after6-fold.png', 'm': 'after6-mobile.png', 'f': 'after6-full.png'}),
}
def save(src, dst, kind):
    im = Image.open(src).convert('RGB')
    if kind == 'd':
        im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS).crop((0, 0, 1100, 687))
    elif kind == 'm':
        im = im.resize((390, round(im.height * 390 / im.width)), Image.LANCZOS).crop((0, 0, 390, 844))
    else:
        h = round(im.height * 760 / im.width)
        im = im.resize((760, h), Image.LANCZOS).crop((0, 0, 760, min(h, 4750)))
    im.save(dst, 'JPEG', quality=80, optimize=True)
os.makedirs(OUT, exist_ok=True)
missing = []
for ver in WHICH:
    folder, names = SRC[ver]
    for s in SLUGS:
        for kind, name in names.items():
            dst = f'{OUT}/{s}-{ver}-{kind}.jpg'
            src = f'{R}/{s}/{folder}/{name}'
            if ver == 'b' and os.path.exists(dst):
                continue
            if not os.path.exists(src):
                missing.append(src); continue
            save(src, dst, kind)
print('missing', len(missing)); [print(' ', m) for m in missing]
