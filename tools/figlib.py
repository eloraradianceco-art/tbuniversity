"""Small SVG diagram helpers matching the published lesson figure style (viewBox width 420)."""
from html import escape as esc
PAL=["#6fc3df","#7fb58a","#f6c61a","#d9a441","#c8643a","#a9c7a1","#6fc3df","#7fb58a"]
DK="fill:#1a2a3a"
DEFS='<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--chalk)"/></marker></defs>'
def _wrap(h,label,body,foot=None):
    if foot: body+='<text class="tx d c" x="210" y="%d">%s</text>'%(h-8,esc(foot))
    return '<svg viewBox="0 0 420 %d" role="img" aria-label="%s">%s%s</svg>'%(h,esc(label,quote=True),DEFS,body)
def flow(items,label,foot=None):
    n=len(items); gap=10; w=(412-gap*(n-1))/n; b=''
    fs=11 if n>=5 else 12.5 if n==4 else 14
    for i,(t,s) in enumerate(items):
        x=4+i*(w+gap); cx=x+w/2
        b+='<rect x="%.1f" y="30" width="%.1f" height="56" rx="8" fill="%s"/>'%(x,w,PAL[i%len(PAL)])
        b+='<text class="tx b c" x="%.1f" y="55" style="%s;font-size:%spx">%s</text>'%(cx,DK,fs,esc(t))
        b+='<text class="tx c" x="%.1f" y="72" style="%s;font-size:10.5px">%s</text>'%(cx,DK,esc(s))
        if i<n-1: b+='<path d="M%.1f 58L%.1f 58" stroke="var(--chalk)" stroke-width="1.5" marker-end="url(#ar)"/>'%(x+w,x+w+gap-1)
    return _wrap(126 if foot else 100,label,b,foot)
def vflow(items,label,foot=None,w=340,arrows=True):
    x=(420-w)/2; b=''; y=10
    for i,(t,s) in enumerate(items):
        b+='<rect x="%.1f" y="%d" width="%d" height="44" rx="8" fill="%s"/>'%(x,y,w,PAL[i%len(PAL)])
        b+='<text class="tx b c" x="210" y="%d" style="%s">%s</text>'%(y+19,DK,esc(t))
        b+='<text class="tx c" x="210" y="%d" style="%s;font-size:10.5px">%s</text>'%(y+36,DK,esc(s))
        if i<len(items)-1 and arrows: b+='<path d="M210 %dL210 %d" stroke="var(--chalk)" stroke-width="1.5" marker-end="url(#ar)"/>'%(y+44,y+59)
        y+=60
    return _wrap(y+(24 if foot else -6),label,b,foot)
def grid(items,label,cols=2,foot=None,h=50):
    gap=8; w=(412-gap*(cols-1))/cols; b=''; rows=(len(items)+cols-1)//cols
    for i,(t,s) in enumerate(items):
        r,c=divmod(i,cols); x=4+c*(w+gap); y=6+r*(h+gap); cx=x+w/2
        b+='<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="8" fill="%s"/>'%(x,y,w,h,PAL[i%len(PAL)])
        b+='<text class="tx b c" x="%.1f" y="%d" style="%s">%s</text>'%(cx,y+h/2-3,DK,esc(t))
        b+='<text class="tx c" x="%.1f" y="%d" style="%s;font-size:10.5px">%s</text>'%(cx,y+h/2+14,DK,esc(s))
    return _wrap(6+rows*(h+gap)+(22 if foot else 0),label,b,foot)
def compare(left,right,label,lt,rt,foot=None):
    b=''; cols=[(6,lt,left,PAL[0]),(214,rt,right,PAL[2])]; n=max(len(left),len(right))
    for x,t,rows,col in cols:
        b+='<rect x="%d" y="8" width="200" height="28" rx="6" fill="%s"/><text class="tx b c" x="%d" y="27" style="%s">%s</text>'%(x,col,x+100,DK,esc(t))
        for i,r in enumerate(rows):
            y=44+i*34
            b+='<rect x="%d" y="%d" width="200" height="28" rx="5" fill="%s" fill-opacity="0.16"/><text class="tx c" x="%d" y="%d" style="font-size:12px">%s</text>'%(x,y,col,x+100,y+19,esc(r))
    return _wrap(44+n*34+(24 if foot else 0),label,b,foot)
def layers(items,label,foot=None):
    """Nested/stacked layers, widest first (e.g. defense in depth, OSI)."""
    b=''; y=8
    for i,(t,s) in enumerate(items):
        inset=i*16; w=412-2*inset
        b+='<rect x="%d" y="%d" width="%d" height="38" rx="6" fill="%s"/>'%(4+inset,y,w,PAL[i%len(PAL)])
        b+='<text class="tx b c" x="210" y="%d" style="%s;font-size:13.5px">%s</text>'%(y+17,DK,esc(t))
        b+='<text class="tx c" x="210" y="%d" style="%s;font-size:10.5px">%s</text>'%(y+31,DK,esc(s))
        y+=44
    return _wrap(y+(22 if foot else 0),label,b,foot)
