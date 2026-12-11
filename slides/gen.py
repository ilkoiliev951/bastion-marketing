import random
def vial(x,y,s,cap,label,pid):
    w=70*s;h=170*s;nk=14*s;cw=58*s;ch=34*s
    bx=x-w/2;top=y-h
    return f'''<g>
 <ellipse cx="{x}" cy="{y+4*s}" rx="{w*0.62}" ry="{9*s}" fill="#000" opacity=".45" filter="url(#bl)"/>
 <path d="M{bx} {top+ch+nk+18*s} q0 -{14*s} {12*s} -{18*s} v-{nk-4*s} h{w-24*s} v{nk-4*s} q{12*s} {4*s} {12*s} {18*s} V{y-10*s} q0 {10*s} -{10*s} {10*s} H{bx+10*s} q-{10*s} 0 -{10*s} -{10*s} Z" fill="url(#glass)" stroke="#b9d3dc" stroke-opacity=".35" stroke-width="{1.4*s}"/>
 <path d="M{bx+4*s} {y-34*s} H{bx+w-4*s} V{y-12*s} q0 {7*s} -{7*s} {7*s} H{bx+11*s} q-{7*s} 0 -{7*s} -{7*s} Z" fill="url(#powder)"/>
 <rect x="{bx+3*s}" y="{y-112*s}" width="{w-6*s}" height="{56*s}" fill="#eef3f4" opacity=".93"/>
 <rect x="{bx+3*s}" y="{y-112*s}" width="{w-6*s}" height="{9*s}" fill="{cap}" opacity=".9"/>
 <text x="{x}" y="{y-80*s}" font-family="Rubik,Arial" font-weight="700" font-size="{11*s}" fill="#14212a" text-anchor="middle">{label}</text>
 <text x="{x}" y="{y-66*s}" font-family="Rubik,Arial" font-size="{4.6*s}" fill="#4a5a63" text-anchor="middle" letter-spacing="{.2*s}">RESEARCH USE ONLY</text>
 <rect x="{x-w/2+6*s}" y="{top+ch+nk+24*s}" width="{6*s}" height="{h-ch-nk-40*s}" rx="{3*s}" fill="#fff" opacity=".28"/>
 <rect x="{x-cw/2}" y="{top+ch-6*s}" width="{cw}" height="{nk+8*s}" rx="{3*s}" fill="url(#alu)"/>
 <rect x="{x-cw/2-2*s}" y="{top}" width="{cw+4*s}" height="{ch}" rx="{7*s}" fill="{cap}"/>
 <rect x="{x-cw/2+4*s}" y="{top+4*s}" width="{cw-8*s}" height="{7*s}" rx="{3.5*s}" fill="#fff" opacity=".22"/>
</g>'''
def scene(fn,vials,glow):
    defs='''<defs>
<radialGradient id="bg" cx="70%" cy="45%" r="75%"><stop offset="0" stop-color="#22343c"/><stop offset=".55" stop-color="#121c22"/><stop offset="1" stop-color="#0b1216"/></radialGradient>
<radialGradient id="gl" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2bd99f" stop-opacity=".22"/><stop offset="1" stop-color="#2bd99f" stop-opacity="0"/></radialGradient>
<linearGradient id="glass" x1="0" x2="1"><stop offset="0" stop-color="#cfe6ee" stop-opacity=".30"/><stop offset=".25" stop-color="#e9f6fa" stop-opacity=".10"/><stop offset=".7" stop-color="#9fbcc6" stop-opacity=".08"/><stop offset="1" stop-color="#cfe6ee" stop-opacity=".32"/></linearGradient>
<linearGradient id="powder" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d5dde0"/></linearGradient>
<linearGradient id="alu" x1="0" x2="1"><stop offset="0" stop-color="#7d8a90"/><stop offset=".4" stop-color="#e3e9eb"/><stop offset="1" stop-color="#6c787e"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a272e"/><stop offset="1" stop-color="#0b1216"/></linearGradient>
<filter id="bl"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="bl2"><feGaussianBlur stdDeviation="3"/></filter>
</defs>'''
    W,H=1400,980
    body=f'<rect width="{W}" height="{H}" fill="url(#bg)"/><ellipse cx="{glow[0]}" cy="{glow[1]}" rx="420" ry="380" fill="url(#gl)"/><rect y="820" width="{W}" height="160" fill="url(#floor)"/><rect y="820" width="{W}" height="1.5" fill="#fff" opacity=".06"/>'
    vs=''.join(vial(*v) for v in sorted(vials,key=lambda v:v[2]))
    refl=f'<g transform="translate(0 1650) scale(1 -1)" opacity=".12" filter="url(#bl2)">{vs}</g>'
    open(fn,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs}{body}{refl}{vs}<rect width="{W}" height="{H}" fill="url(#bg)" opacity="0"/></svg>')
G='#2bd99f';Wt='#e8edef';Gr='#5b6b73';B='#1f8a66'
F=820
scene('slides/slide-1.svg',[(830,F,1.9,Gr,'BPC-157','a'),(1040,F,2.5,G,'TB-500','b'),(1250,F,2.0,Wt,'GHK-Cu','c')],(1040,520))
scene('slides/slide-2.svg',[(800,F,1.6,Wt,'MOTS-c','a'),(960,F,2.1,G,'Selank','b'),(1150,F,2.5,Wt,'Semax','c'),(1320,F,1.8,G,'KPV','d')],(1080,520))
scene('slides/slide-3.svg',[(1060,F,2.9,G,'NAD+','a'),(1290,F,2.0,Gr,'Epitalon','b'),(830,F,1.9,Wt,'Ipamorelin','c')],(1060,520))
