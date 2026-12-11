import re,html,sys
MARK='<svg viewBox="0 0 52 58" width="{w}" height="{w}"><path d="M2 4 H12 V10 H20 V4 H32 V10 H40 V4 H50 V26 C50 41 39 51 26 56 C13 51 2 41 2 26 Z" fill="none" stroke="{c}" stroke-width="3.6" stroke-linejoin="round"/><path d="M26 19 L36 30 L26 41 L16 30 Z" fill="{c}"/></svg>'
def page(name,dose):
    up=name.upper();words=up.split()
    lines=[up] if len(up)<=10 or len(words)==1 else [' '.join(words[:-1]),words[-1]]
    L=max(len(l) for l in lines); fs=min(78,int(306/(L*0.68)))
    if len(lines)==2: fs=min(fs,52)
    nm='<br>'.join(html.escape(l) for l in lines)
    return f'''<html><head><style>
@font-face{{font-family:R;src:local("Rubik"),local("Helvetica Neue")}}
body{{margin:0}}#w{{position:relative;width:1000px;height:1000px;background:url(base.png)}}
#l{{position:absolute;left:315px;top:419px;width:341px;height:428px;background:#fff;overflow:hidden;font-family:"Helvetica Neue",Arial,sans-serif;border-radius:3px 3px 6px 6px}}
#band{{position:absolute;left:0;right:0;top:118px;height:220px;background:#1b2328}}
#cut{{position:absolute;right:0;top:40px;width:150px;height:80px;background:#1b2328;clip-path:polygon(100% 0,100% 100%,0 100%)}}
#stripe{{position:absolute;left:0;right:0;top:326px;height:14px;background:#2bd99f}}
#brand{{position:absolute;left:8px;top:24px;display:flex;align-items:center;gap:12px;font-weight:700;font-size:34px;letter-spacing:4px;color:#1b2328}}
#name{{position:absolute;left:16px;top:{150 if len(lines)==1 else 138}px;color:#fff;font-weight:800;font-size:{fs}px;line-height:1.02;letter-spacing:-.5px;white-space:nowrap}}
#dose{{position:absolute;left:16px;top:{248 if len(lines)==1 else 262}px;color:#2bd99f;font-weight:700;font-size:{44 if len(lines)==2 else 52}px}}
#mk{{position:absolute;right:14px;top:228px;opacity:.9}}
#b1{{position:absolute;left:16px;top:352px;font-weight:700;font-size:28px;color:#1b2328}}
#b2{{position:absolute;left:16px;top:388px;font-size:24px;color:#2c3a42}}
#sh{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.20),rgba(0,0,0,0) 10%,rgba(255,255,255,.18) 22%,rgba(0,0,0,0) 40%,rgba(0,0,0,0) 82%,rgba(0,0,0,.24))}}
</style></head><body><div id="w"><div id="l">
<div id="cut"></div><div id="band"></div><div id="stripe"></div>
<div id="brand"><svg viewBox="0 0 266 64" width="240" height="58"><path d="M6,6 H29.5 V58 C17,52.5 6,43 6,28 Z" fill="#1b2328"/><path d="M34.5,6 H58 V28 C58,43 47,52.5 34.5,58 Z" fill="#1b2328" opacity=".38"/><path d="M6,6 H58 V13 H6 Z" fill="#0f171c" opacity="0"/><path d="M78,41 V23 H87 A4.5 4.5 0 0 1 87,32 H78 M78,32 H88 A4.5 4.5 0 0 1 88,41 H78 M106.2,41 L114.7,25 L123.2,41 M152.4,23 H141.4 A4.5 4.5 0 0 0 141.4,32 H147.9 A4.5 4.5 0 0 1 147.9,41 H136.9 M166.4,23 H182.4 M174.4,23 V41 M196.4,23 V41 M242.4,41 V23 L256.4,41 V23" fill="none" stroke="#1b2328" stroke-width="4" stroke-linecap="square" stroke-linejoin="miter" stroke-miterlimit="2.1"/><circle cx="219.4" cy="32" r="9" fill="none" stroke="#1b2328" stroke-width="4"/></svg></div>
<div id="name">{nm}</div><div id="dose">{html.escape(dose)}</div>
<div id="mk"><svg viewBox="0 0 64 64" width="88" height="88"><path d="M6,6 H29.5 V58 C17,52.5 6,43 6,28 Z" fill="#3a4a53"/><path d="M34.5,6 H58 V28 C58,43 47,52.5 34.5,58 Z" fill="#3a4a53" opacity=".38"/></svg></div>
<div id="b1">Lyophilized Powder</div><div id="b2">Research Use Only</div>
<div id="sh"></div></div></div></body></html>'''
for line in open('vials/list.txt').read().strip().splitlines():
    pid,name,_=line.split('|')
    m=re.match(r'(.*?)\s+(\d+\s*mg)$',name.strip())
    nm,dose=(m.group(1),m.group(2)) if m else (name,'')
    open(f'vials/html/{pid}.html','w').write(page(nm,dose).replace('url(base.png)','url(../base.png)'))
