import math,sys
def oklch_to_lin(L,C,h):
    a=C*math.cos(math.radians(h)); b=C*math.sin(math.radians(h))
    l_=L+0.3963377774*a+0.2158037573*b; m_=L-0.1055613458*a-0.0638541728*b; s_=L-0.0894841775*a-1.2914855480*b
    l,m,s=l_**3,m_**3,s_**3
    r=4.0767416621*l-3.3077115913*m+0.2309699292*s; g=-1.2684380046*l+2.6097574011*m-0.3413193965*s; bb=-0.0041960863*l-0.7034186147*m+1.7076147010*s
    return [min(max(x,0),1) for x in (r,g,bb)]
def Y(c): r,g,b=oklch_to_lin(*c); return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b):
    ya,yb=Y(a),Y(b); return (max(ya,yb)+.05)/(min(ya,yb)+.05)
night=(0.14,0.05,268); scrim=(0.12,0.05,268)
for c in [(0.57,0.13,268),(0.50,0.09,268),(0.48,0.08,268),(0.52,0.07,268)]:
    print(c, round(cr(c,night),2), round(cr(c,scrim),2))
print('muted on night',cr((0.82,0.035,264),night)); print('ink-2 on paper',cr((0.36,0.03,268),(0.976,0.012,268))); print('muted on paper2',cr((0.47,0.03,268),(0.946,0.018,268)))
print('accent on paper',cr((0.483,0.292,264.2),(0.976,0.012,268)), 'accent on paper2',cr((0.483,0.292,264.2),(0.946,0.018,268)))
print('night-line vs night',cr((0.72,0.06,266),night))
