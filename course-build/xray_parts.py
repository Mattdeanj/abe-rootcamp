# Shared drawing parts for the schematic films (xray_build.py and case_films.py)
W,H=300,380
BG='#20292d'; BONE='#5d6a6e'; DENT='#c9d1d3'; ENAM='#eef2f3'; CAN='#6e7a7e'; GPC='#f7f7f2'; DARK='#2b3539'; PDL='#3c474b'
LD='#dfe5e6'  # lamina dura: thin radiopaque line of socket bone around each root
def film(body,label):
    # periapical look: dark film base, mottled trabecular bone (turbulence), slight blur, darker edges
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            '<defs><filter id="xrtex" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.11 0.16" numOctaves="3" seed="7"/>'
            '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.25 -0.45"/></filter>'
            '<filter id="xrsoft"><feGaussianBlur stdDeviation="0.8"/></filter><filter id="xrles" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.2"/></filter>'
            '<radialGradient id="xrvig" cx="50%" cy="48%" r="70%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity=".55"/></radialGradient>'
            '<linearGradient id="xrbone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f5c60"/><stop offset=".5" stop-color="#66747a"/><stop offset="1" stop-color="#55636a"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>'
            f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="10" fill="url(#xrbone)"/>'
            f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="10" filter="url(#xrtex)" opacity=".32"/>'
            f'<g filter="url(#xrsoft)">{body}</g>'
            f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="10" fill="url(#xrvig)"/></svg>')
def ld(d): return f'<path class="ld" d="{d}" fill="none" stroke="{LD}" stroke-width="11" opacity=".5"/>'
def incisor(cx=150,top=40,root_end=330,canal=True,fill=False,canal_w=5,extra=''):
    # crown + root outline (single root)
    crown=f'<path d="M{cx-36} {top+20} Q{cx} {top-14} {cx+36} {top+20} L{cx+30} {top+110} L{cx-30} {top+110} Z" fill="{ENAM}"/>'
    rd=f'M{cx-30} {top+105} L{cx-17} {root_end-12} Q{cx} {root_end+6} {cx+17} {root_end-12} L{cx+30} {top+105} Z'
    root=ld(rd)+f'<path d="{rd}" fill="{DENT}" stroke="{PDL}" stroke-width="4"/>'
    pulp=f'<path d="M{cx-12} {top+40} Q{cx} {top+28} {cx+12} {top+40} L{cx+canal_w/2} {root_end-14} L{cx-canal_w/2} {root_end-14} Z" fill="{GPC if fill else CAN}"/>' if canal else ''
    return root+crown+pulp+extra
def blob(cx,cy,rx,ry,col=DARK,op=1):
    # radiolucencies have soft, diffuse edges on a real film; canal-coloured shapes (resorption) stay sharper
    f=' filter="url(#xrles)"' if col==DARK else ''
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}"{f}/>'
def molar(fill=True,extra=''):
    t=f'<path d="M70 70 Q150 30 230 70 L226 170 L74 170 Z" fill="{ENAM}"/>'
    md='M80 165 Q70 260 92 330 L118 330 Q120 240 140 190 L160 190 Q180 240 182 330 L208 330 Q230 260 220 165 Z'
    t=ld(md)+t+f'<path d="{md}" fill="{DENT}" stroke="{PDL}" stroke-width="4"/>'
    t+=f'<rect x="110" y="110" width="80" height="50" rx="10" fill="{GPC if fill else CAN}"/>'
    t+=f'<path d="M110 150 Q96 240 104 322" stroke="{GPC if fill else CAN}" stroke-width="6" fill="none"/><path d="M190 150 Q204 240 196 322" stroke="{GPC if fill else CAN}" stroke-width="6" fill="none"/>'
    return t+extra
def openapex(cx=150,top=40,root_end=285):
    crown=f'<path d="M{cx-36} {top+20} Q{cx} {top-14} {cx+36} {top+20} L{cx+30} {top+110} L{cx-30} {top+110} Z" fill="{ENAM}"/>'
    root=f'<path d="M{cx-30} {top+105} L{cx-26} {root_end} L{cx-14} {root_end} L{cx-15} {top+105} Z M{cx+30} {top+105} L{cx+26} {root_end} L{cx+14} {root_end} L{cx+15} {top+105} Z" fill="{DENT}" stroke="{PDL}" stroke-width="3"/>'
    pulp=f'<path d="M{cx-15} {top+40} L{cx+15} {top+40} L{cx+14} {root_end} L{cx-14} {root_end} Z" fill="{CAN}"/>'
    return root+crown+pulp
def fused(extra=''):
    t=f'<path d="M70 70 Q150 30 230 70 L226 170 L74 170 Z" fill="{ENAM}"/>'
    fd='M84 165 Q96 270 132 330 L168 330 Q204 270 216 165 Z'
    t=ld(fd)+t+f'<path d="{fd}" fill="{DENT}" stroke="{PDL}" stroke-width="4"/>'
    t+=f'<rect x="110" y="110" width="80" height="50" rx="10" fill="{CAN}"/>'
    t+=f'<path d="M128 160 Q138 250 147 320 L153 320 Q162 250 172 160 Z" fill="{CAN}"/>'
    return t+extra
