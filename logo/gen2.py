import math
C="#f3f6f7"
# custom geometric monoline wordmark (cap height 21..43)
def word(ox=0):
    def B(x): return f"M{x},41 V23 H{x+9} A4.5 4.5 0 0 1 {x+9},32 H{x} M{x},32 H{x+10} A4.5 4.5 0 0 1 {x+10},41 H{x}"
    def L(x): return f"M{x},41 L{x+8.5},25 L{x+17},41"
    def S(x): return f"M{x+15.5},23 H{x+4.5} A4.5 4.5 0 0 0 {x+4.5},32 H{x+11} A4.5 4.5 0 0 1 {x+11},41 H{x}"
    def T(x): return f"M{x},23 H{x+16} M{x+8},23 V41"
    def I(x): return f"M{x},23 V41"
    def N(x): return f"M{x},41 V23 L{x+14},41 V23"
    d=" ".join([B(78+ox),L(106.2+ox),S(136.9+ox),T(166.4+ox),I(196.4+ox),N(242.4+ox)])
    return (f'<path d="{d}" fill="none" stroke="{C}" stroke-width="4" stroke-linecap="square" stroke-linejoin="miter" stroke-miterlimit="2.1"/>'
            f'<circle cx="{219.4+ox}" cy="32" r="9" fill="none" stroke="{C}" stroke-width="4"/>')
def fort():
    base=[(-6,-12),(-9,-17),(0,-28),(9,-17),(6,-12)]
    pts=[]
    for k in range(4):
        a=math.radians(90*k)
        for x,y in base: pts.append((32+x*math.cos(a)-y*math.sin(a),32+x*math.sin(a)+y*math.cos(a)))
    p="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)+" Z M32,24 L40,32 L32,40 L24,32 Z"
    return f'<path d="{p}" fill="{C}" fill-rule="evenodd"/>'
def mono():
    return (f'<g fill="none" stroke="{C}" stroke-width="5" stroke-linejoin="miter" stroke-linecap="square">'
            '<path d="M14,8 V56"/><path d="M14,8 H32 L41,19.5 L32,31 H14"/><path d="M14,31 H34 L45,43.5 L34,56 H14"/></g>')
def shield():
    return (f'<path d="M6,6 H29.5 V58 C17,52.5 6,43 6,28 Z" fill="{C}"/>'
            f'<path d="M34.5,6 H58 V28 C58,43 47,52.5 34.5,58 Z" fill="{C}" opacity=".38"/>'
            f'<path d="M6,6 H58 V13 H6 Z" fill="#0f171c" opacity="0"/>')
marks={"a-fort":fort(),"b-monogram":mono(),"c-shield":shield()}
for k,m in marks.items():
    open(f"bastion-{k}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 266 64" width="266" height="64">{m}{word()}</svg>')
rows="".join(f'<div class="r"><span>{"ABC"[i]}</span><img src="bastion-{k}.svg"></div>' for i,k in enumerate(marks))
open("concepts.html","w").write(f'''<html><body style="margin:0;background:#0f171c;font-family:Helvetica Neue,Arial"><style>.r{{display:flex;align-items:center;gap:40px;padding:34px 60px;border-bottom:1px solid #253540}}.r span{{color:#2bd99f;font-size:34px;font-weight:700;width:30px}}.r img{{height:96px}}</style>{rows}</body></html>''')
