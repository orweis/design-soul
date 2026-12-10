import sys
from PIL import Image, ImageFilter
src,out,y0f,y1f,ow=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
im=Image.open(src).convert('RGB'); L=im.convert('L'); W,H=im.size; px=L.load()
y0,y1=int(H*y0f),int(H*y1f)
ridge=[]
for x in range(W):
    r=y1
    for y in range(y0+8,y1):
        if px[x,y] < px[x,y-8]-28 and px[x,min(y+6,H-1)] < px[x,y-8]-28:
            r=y; break
    ridge.append(r)
if "wide" in out:
    ridge=[ (655 if (i>1380 and r<645) else r) for i,r in enumerate(ridge)]
# median smooth
sm=[sorted(ridge[max(0,i-3):i+4])[len(ridge[max(0,i-3):i+4])//2] for i in range(W)]
big=[sorted(sm[max(0,i-30):i+31])[len(sm[max(0,i-30):i+31])//2] for i in range(W)]
sm=[ (big[i] if sm[i] < big[i]-int(H*0.02) else sm[i]) for i in range(W)]
mask=Image.new('L',(W,H),0); m=mask.load()
for x in range(W):
    for y in range(sm[x]+2,H): m[x,y]=255
mask=mask.filter(ImageFilter.GaussianBlur(1))
rgba=im.copy(); rgba.putalpha(mask)
oh=int(H*ow/W); rgba=rgba.resize((ow,oh),Image.LANCZOS)
rgba.save(out,quality=82)
print(min(sm),max(sm),H)
