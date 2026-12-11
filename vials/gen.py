import re,sys,html
prods=[l.split('|') for l in open('vials/list.txt').read().strip().splitlines()]
MARK='''<g transform="translate({x} {y}) scale({s})"><circle r="27" fill="none" stroke="{c}" stroke-width="2.6"/><g stroke="{c}" stroke-width="4.6" stroke-linecap="round"><line x1="0" y1="0" x2="0" y2="-17"/><line x1="0" y1="0" x2="14.7" y2="8.5"/><line x1="0" y1="0" x2="-14.7" y2="8.5"/></g><circle cx="0" cy="-17" r="4.6" fill="{c}"/><circle cx="14.7" cy="8.5" r="4.6" fill="{c}"/><circle cx="-14.7" cy="8.5" r="4.6" fill="{c}"/><circle r="5.2" fill="{bg}" stroke="{c}" stroke-width="3"/></g>'''
def svg(name,dose):
    n=html.escape(name.upper())
    words=name.upper().split()
    lines=[name.upper()] if len(name)<=9 or len(words)==1 else [' '.join(words[:-1]),words[-1]]
    L=max(len(l) for l in lines)
    fs=min(84,int(320/(L*0.6)))
    if len(lines)==2: fs=min(fs,56)
    ys=[620] if len(lines)==1 else [588,588+fs+4]
    nt=''.join(f'<text x="340" y="{y}" font-family="Rubik, Helvetica Neue, Arial, sans-serif" font-weight="800" font-size="{fs}" fill="#ffffff">{html.escape(l)}</text>' for l,y in zip(lines,ys))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".72" stop-color="#e2e6e8"/><stop offset=".721" stop-color="#d9dee0"/><stop offset="1" stop-color="#eceff0"/></linearGradient>
<linearGradient id="glass" x1="0" x2="1"><stop offset="0" stop-color="#b9c3c7"/><stop offset=".08" stop-color="#eef3f5"/><stop offset=".22" stop-color="#ffffff" stop-opacity=".85"/><stop offset=".5" stop-color="#dfe6e9" stop-opacity=".7"/><stop offset=".85" stop-color="#f6f9fa"/><stop offset="1" stop-color="#aeb9be"/></linearGradient>
<linearGradient id="alu" x1="0" x2="1"><stop offset="0" stop-color="#8c969b"/><stop offset=".18" stop-color="#e9edef"/><stop offset=".35" stop-color="#b7c0c4"/><stop offset=".6" stop-color="#f4f6f7"/><stop offset="1" stop-color="#7f898e"/></linearGradient>
<linearGradient id="cap" x1="0" x2="1"><stop offset="0" stop-color="#0d1316"/><stop offset=".3" stop-color="#2b3439"/><stop offset=".55" stop-color="#161d21"/><stop offset="1" stop-color="#05080a"/></linearGradient>
<linearGradient id="lab" x1="0" x2="1"><stop offset="0" stop-color="#c9d0d3"/><stop offset=".1" stop-color="#ffffff"/><stop offset=".85" stop-color="#f7f9fa"/><stop offset="1" stop-color="#c4cbce"/></linearGradient>
<linearGradient id="band" x1="0" x2="1"><stop offset="0" stop-color="#0a1013"/><stop offset=".12" stop-color="#1a252b"/><stop offset=".88" stop-color="#16222a"/><stop offset="1" stop-color="#070b0d"/></linearGradient>
<linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset=".12" stop-color="#000" stop-opacity="0"/><stop offset=".86" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="18"/></filter>
<clipPath id="lc"><rect x="318" y="420" width="364" height="440"/></clipPath>
</defs>
<rect width="1000" height="1000" fill="url(#bg)"/>
<ellipse cx="500" cy="905" rx="230" ry="26" fill="#000" opacity=".28" filter="url(#blur)"/>
<!-- glass body -->
<path d="M318 905 V420 q0 -50 60 -70 h0 v-52 h244 v52 q60 20 60 70 V885 q0 20 -20 20 H338 q-20 0 -20 -20 Z" fill="url(#glass)" stroke="#9aa6ab" stroke-width="2"/>
<rect x="360" y="340" width="280" height="22" fill="#cfd8dc" opacity=".6"/>
<!-- powder -->
<rect x="322" y="830" width="356" height="72" rx="8" fill="#ffffff" opacity=".9"/>
<!-- crimp -->
<rect x="350" y="232" width="300" height="110" rx="10" fill="url(#alu)"/>
<rect x="350" y="318" width="300" height="10" fill="#000" opacity=".08"/>
<!-- cap -->
<rect x="330" y="160" width="340" height="86" rx="18" fill="url(#cap)"/>
<rect x="352" y="170" width="296" height="14" rx="7" fill="#fff" opacity=".12"/>
<!-- label -->
<g clip-path="url(#lc)">
<rect x="318" y="420" width="364" height="440" fill="url(#lab)"/>
<path d="M318 520 H682 V760 H318 Z" fill="url(#band)"/>
<path d="M560 520 L682 470 V520 Z" fill="url(#band)"/>
<rect x="318" y="752" width="364" height="10" fill="#2bd99f"/>
{MARK.format(x=362,y=470,s=.95,c="#14212a",bg="#ffffff")}
<text x="402" y="484" font-family="Rubik, Helvetica Neue, Arial, sans-serif" font-weight="700" font-size="38" letter-spacing="6" fill="#14212a">AXIS</text>
{nt}
<text x="340" y="{725 if len(lines)==2 else 712}" font-family="Rubik, Helvetica Neue, Arial, sans-serif" font-weight="700" font-size="{50 if len(lines)==2 else 58}" fill="#2bd99f">{html.escape(dose)}</text>
{MARK.format(x=625,y=690,s=1.25,c="#2c3a42",bg="#16222a")}
<text x="340" y="808" font-family="Rubik, Helvetica Neue, Arial, sans-serif" font-weight="600" font-size="30" fill="#14212a">Lyophilized Powder</text>
<text x="340" y="842" font-family="Rubik, Helvetica Neue, Arial, sans-serif" font-size="26" fill="#3d4b53">Research Use Only</text>
<rect x="318" y="420" width="364" height="440" fill="url(#shade)"/>
</g>
<rect x="336" y="420" width="16" height="440" fill="#fff" opacity=".28"/>
<rect x="336" y="300" width="10" height="80" fill="#fff" opacity=".5"/>
</svg>'''
for pid,name,_ in prods:
    m=re.match(r'(.*?)\s+(\d+\s*mg)$',name.strip())
    nm,dose=(m.group(1),m.group(2)) if m else (name,'')
    open(f'vials/svg/{pid}.svg','w').write(svg(nm,dose))
