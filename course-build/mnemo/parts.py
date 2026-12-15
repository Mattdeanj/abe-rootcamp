"""Shared drawing parts for citation memory pictures (480x360 SVG, one flat style).
Style: cream card, thick navy outline, four flat colours, one pun word in a yellow tag.
The author's full name never goes in the picture (the picture quiz asks for it)."""
import math
INK='#1f2d3d'; BG='#fff6e8'; TEAL='#2a9d8f'; CORAL='#e76f51'; SUN='#f4c95d'; SKY='#9fd3e6'; PINK='#f6b7a8'; WHITE='#ffffff'; MINT='#bfe6d5'; GREY='#c9d1d9'; DARK='#3b4a5a'
W,H=480,360
def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
MINFS=14
def svg(body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{esc(title)}</title>'
            f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="28" fill="{BG}" stroke="{INK}" stroke-width="4"/>'
            f'<g stroke-linejoin="round" stroke-linecap="round" font-family="Sora,Verdana,sans-serif">{body}</g></svg>')
def t(x,y,s,size=20,fill=INK,w=700,anchor='middle',rot=0):
    fill={CORAL:'#c2452a',TEAL:'#21786e'}.get(fill,fill)  # job 214: coral and teal text darkened to 4.5:1 on the cream ground
    if size: size=max(size,MINFS)  # job 201: pictures show at about 0.7x on a phone, so no text under 14
    r=f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" stroke="none"{r}>{esc(s)}</text>'
def tag(x,y,s,size=26,fill=SUN,rot=-4):
    """the pun word: bold text on a yellow tag"""
    w=len(s)*size*0.66+28
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2}" y="{y-size*0.95}" width="{w}" height="{size*1.45}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="4"/>'
            + t(x,y+size*0.05,s,size) + '</g>')
def label(x,y,s,size=15,fill=WHITE):
    size=max(size,MINFS)
    w=len(s)*size*0.62+16
    return f'<rect x="{x-w/2}" y="{y-size}" width="{w}" height="{size*1.5}" rx="7" fill="{fill}" stroke="{INK}" stroke-width="3"/>'+t(x,y+1,s,size,w=600)
def P(d,fill=WHITE,sw=4,extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"{extra}/>'
def C(x,y,r,fill=WHITE,sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def R(x,y,w,h,fill=WHITE,rx=10,sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def L(x1,y1,x2,y2,sw=4,col=INK,dash=''):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{d}/>'
def arrow(x1,y1,x2,y2,col=INK,sw=5):
    a=math.atan2(y2-y1,x2-x1); h=14
    p1=(x2-h*math.cos(a-0.5),y2-h*math.sin(a-0.5)); p2=(x2-h*math.cos(a+0.5),y2-h*math.sin(a+0.5))
    return L(x1,y1,x2,y2,sw,col)+f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2} {y2} L{p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="{sw}"/>'
def g(body,x=0,y=0,s=1,rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
# --- things ---
def molar(x,y,s=1,fill=WHITE,face=None,pulp=None):
    """crown top at y; about 110x150 at s=1"""
    b=P('M-50 0 C-50 -22 -30 -26 -22 -14 C-14 -26 14 -26 22 -14 C30 -26 50 -22 50 0 L46 52 C44 64 40 70 34 74 L26 140 C24 150 12 150 12 140 L8 80 L-8 80 L-12 140 C-12 150 -24 150 -26 140 L-34 74 C-40 70 -44 64 -46 52 Z',fill)
    if pulp: b+=P('M-22 20 C-22 8 22 8 22 20 L18 54 L18 120 M-18 54 L-18 120 M-22 20 L-18 54 L18 54',pulp,3) if False else P('M-24 22 Q0 10 24 22 L20 56 L-20 56 Z',pulp,3)+L(-17,60,-19,128,6,pulp)+L(17,60,19,128,6,pulp)
    if face=='happy': b+=C(-16,26,4,INK,0)+C(16,26,4,INK,0)+P('M-12 40 Q0 50 12 40','none',4)
    if face=='sad': b+=C(-16,26,4,INK,0)+C(16,26,4,INK,0)+P('M-12 46 Q0 36 12 46','none',4)
    if face=='ouch': b+=P('M-22 22 L-10 28 M-22 32 L-10 28','none',4)+P('M22 22 L10 28 M22 32 L10 28','none',4)+P('M-10 40 Q0 52 10 40 Z',CORAL,3)
    if face=='calm': b+=P('M-22 26 Q-16 30 -10 26 M10 26 Q16 30 22 26','none',4)+P('M-8 42 L8 42','none',4)
    return g(b,x,y,s)
def root1(x,y,s=1,fill=WHITE,canal=None):
    """single-rooted tooth, crown top at y, ~70x190"""
    b=P('M-30 0 C-30 -18 30 -18 30 0 L32 50 L22 170 C18 186 -18 186 -22 170 L-32 50 Z',fill)
    if canal: b+=P('M-6 10 L6 10 L4 160 Q0 168 -4 160 Z',canal,3)
    return g(b,x,y,s)
def person(x,y,s=1,body=TEAL,skin=PINK,face='smile',hat=None):
    b=P('M-30 90 C-30 40 30 40 30 90 Z',body)+C(0,18,22,skin)
    if face=='smile': b+=C(-8,14,3,INK,0)+C(8,14,3,INK,0)+P('M-8 24 Q0 30 8 24','none',3)
    if face=='frown': b+=C(-8,14,3,INK,0)+C(8,14,3,INK,0)+P('M-8 28 Q0 22 8 28','none',3)
    if face=='o': b+=C(-8,14,3,INK,0)+C(8,14,3,INK,0)+C(0,27,4,INK,0)
    if hat=='gold': b+=P('M-20 0 L-24 -18 L-10 -8 L0 -22 L10 -8 L24 -18 L20 0 Z',SUN,3)
    return g(b,x,y,s)
def bug(x,y,r=12,fill=CORAL):
    return C(x,y,r,fill,3)+C(x-r*0.35,y-r*0.2,r*0.18,INK,0)+C(x+r*0.35,y-r*0.2,r*0.18,INK,0)+L(x-r,y+r*0.6,x-r*1.5,y+r*1.1,3)+L(x+r,y+r*0.6,x+r*1.5,y+r*1.1,3)
def pill(x,y,s=1,a=CORAL,b=WHITE,rot=-30,txt=''):
    body=f'<path d="M-40 -16 H0 V16 H-40 A16 16 0 0 1 -40 -16 Z" fill="{a}" stroke="{INK}" stroke-width="4"/><path d="M0 -16 H40 A16 16 0 0 1 40 16 H0 Z" fill="{b}" stroke="{INK}" stroke-width="4"/>'
    if txt: body=f'<rect x="-56" y="-16" width="112" height="32" rx="16" fill="{a}" stroke="{INK}" stroke-width="4"/>'+t(0,6,txt,15)  # job 201: no split line through the text
    return g(body,x,y,s,rot)
def snow(x,y,r=16,col=TEAL):
    o=''
    for k in range(3):
        a=math.pi*k/3; dx,dy=r*math.cos(a),r*math.sin(a); o+=L(x-dx,y-dy,x+dx,y+dy,4,col)
    return o
def bolt(x,y,s=1,fill=SUN):
    return g(P('M4 -30 L-14 4 L0 4 L-6 30 L14 -6 L0 -6 Z',fill,3),x,y,s)
def film(x,y,w,h,fill=DARK):
    return R(x,y,w,h,fill,12)
def bars(x,y,vals,labels,cols,h=120,bw=46,gap=22):
    o=L(x-10,y,x+len(vals)*(bw+gap),y,4)
    for i,(v,lb,c) in enumerate(zip(vals,labels,cols)):
        bh=h*v/100; xx=x+i*(bw+gap)
        o+=R(xx,y-bh,bw,bh,c,6)+t(xx+bw/2,y-bh-8,f'{v}%',18)+t(xx+bw/2,y+22,lb,14,w=600)
    return o
def bubble(x,y,s,size=17,w=None,fill=WHITE):
    w=w or len(s)*size*0.62+24
    return P(f'M{x-w/2} {y-22} H{x+w/2} Q{x+w/2+8} {y-22} {x+w/2+8} {y-12} V{y+8} Q{x+w/2+8} {y+18} {x+w/2} {y+18} H{x+12} L{x} {y+32} L{x-2} {y+18} H{x-w/2} Q{x-w/2-8} {y+18} {x-w/2-8} {y+8} V{y-12} Q{x-w/2-8} {y-22} {x-w/2} {y-22} Z',fill,3)+t(x,y+4,s,size)
def sign(x,y,top,big,fill=WHITE):
    """speed-limit style sign"""
    return L(x,y+70,x,y+150,6)+R(x-48,y-10,96,92,fill,10)+R(x-42,y-4,84,80,'none',8,2)+t(x,y+18,top,14)+t(x,y+58,big,32,w=800)
def magnifier(x,y,r=30,fill=SKY): return C(x,y,r,fill,5)+L(x+r*0.7,y+r*0.7,x+r*1.6,y+r*1.6,9)
def clipboard(x,y,w,h,lines=4,checks=True):
    o=R(x,y,w,h,WHITE,10)+R(x+w/2-24,y-10,48,20,GREY,6,3)
    for k in range(lines):
        yy=y+30+k*(h-40)/max(lines,1)
        if checks: o+=R(x+14,yy-10,16,16,MINT,3,2)+P(f'M{x+16} {yy-2} L{x+21} {yy+3} L{x+28} {yy-7}','none',3)
        o+=L(x+40,yy-2,x+w-16,yy-2,3,GREY)
    return o
def cbct(x,y,s=1):
    return g(P('M-50 60 L-50 -10 Q-50 -60 0 -60 Q50 -60 50 -10 L50 60','none',14)+R(-60,56,120,20,GREY,6,3)+C(0,-10,18,SKY,3),x,y,s)
def lesion(x,y,r=14,fill=DARK): return C(x,y,r,fill,3)
def crack(x1,y1,x2,y2,col=CORAL): return f'<path d="M{x1} {y1} L{(x1+x2)/2+6} {(y1+y2)/2-10} L{(x1+x2)/2-6} {(y1+y2)/2+10} L{x2} {y2}" fill="none" stroke="{col}" stroke-width="5"/>'
def podium(x,y,vals,labels,cols):
    o=''
    for i,(v,lb,c) in enumerate(zip(vals,labels,cols)):
        h=[110,80,55][i]; xx=x+[1,0,2][i]*90
        o+=R(xx,y-h,86,h,c,6)+t(xx+43,y-h+30,f'{v}%',20)+t(xx+43,y+22,lb,15,w=700)
    return o
def heart(x,y,s=1,fill=CORAL): return g(P('M0 30 C-50 0 -40 -40 0 -18 C40 -40 50 0 0 30 Z',fill),x,y,s)
def nosign(x,y,r=30): return C(x,y,r,'none',6).replace(INK,CORAL)+L(x-r*0.7,y+r*0.7,x+r*0.7,y-r*0.7,6,CORAL)
def gauze(x,y): return R(x-26,y-18,52,36,WHITE,4,3)+L(x-26,y-6,x+26,y-6,2,GREY)+L(x-26,y+6,x+26,y+6,2,GREY)
def pie(x,y,r,parts):
    import math; o=''; a0=-math.pi/2
    for frac,col in parts:
        a1=a0+frac*2*math.pi; large=1 if frac>0.5 else 0
        o+=f'<path d="M{x} {y} L{x+r*math.cos(a0):.1f} {y+r*math.sin(a0):.1f} A{r} {r} 0 {large} 1 {x+r*math.cos(a1):.1f} {y+r*math.sin(a1):.1f} Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'; a0=a1
    return o
def book(x,y,w,h,fill=TEAL,title=''): return R(x,y,w,h,fill,8)+R(x+8,y+8,w-16,h-16,'none',4,2)+(t(x+w/2,y+h/2+6,title,16,WHITE) if title else '')
