# Placeholder AZUL tiles: a square glazed tile, classic blue and yellow azulejo pattern, one S.K. pencil dragon in the centre.
import base64, math, sys
from playwright.sync_api import sync_playwright
B='#1B3D93'; Y='#E2A42B'; G='#F3EDDD'
def petals(cx,cy,r,n,w,col,rot=0,stroke=None):
    out=''
    for i in range(n):
        a=rot+360*i/n
        out+=f'<ellipse cx="{cx}" cy="{cy-r}" rx="{w}" ry="{r*0.42}" transform="rotate({a} {cx} {cy})" fill="{col}"{(" stroke=%r stroke-width=4"%stroke) if stroke else ""}/>'
    return out
def tile(dragon, scheme):
    c1,c2=(Y,B) if scheme==0 else (B,Y)
    img=base64.b64encode(open(dragon,'rb').read()).decode()
    corners=''
    for (x,y,r0) in [(0,0,0),(1000,0,90),(1000,1000,180),(0,1000,270)]:
        corners+=f'<g transform="translate({x} {y}) rotate({r0})">'
        corners+=f'<circle r="205" fill="{c2}"/><circle r="170" fill="{G}"/><circle r="150" fill="{c1}" stroke="{B}" stroke-width="6"/>'
        corners+=petals(0,0,120,12,16,B if scheme==0 else Y)+f'<circle r="46" fill="{B}"/><circle r="26" fill="{Y}"/></g>'
    edges=''
    for (x,y,r0) in [(500,0,0),(1000,500,90),(500,1000,180),(0,500,270)]:
        edges+=f'<g transform="translate({x} {y}) rotate({r0})"><path d="M-95 0 A95 95 0 0 0 95 0 Z" fill="{B}"/><path d="M-62 0 A62 62 0 0 0 62 0 Z" fill="{Y}"/><path d="M-30 0 A30 30 0 0 0 30 0 Z" fill="{B}"/>'
        edges+=f'<path d="M-200 34 Q-140 70 -110 30 Q-150 18 -200 34 Z" fill="{B}"/><path d="M200 34 Q140 70 110 30 Q150 18 200 34 Z" fill="{B}"/></g>'
    leaves=''
    for a in (45,135,225,315):
        leaves+=f'<g transform="rotate({a} 500 500)"><path d="M500 150 Q548 92 500 34 Q452 92 500 150 Z" fill="{B}"/><path d="M500 136 L500 52" stroke="{Y}" stroke-width="7" stroke-linecap="round"/></g>'
    scallop=''.join(f'<circle cx="{500+322*math.cos(math.radians(i*15))}" cy="{500+322*math.sin(math.radians(i*15))}" r="15" fill="{B if i%2 else Y}"/>' for i in range(24))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000">
<defs>
 <clipPath id="t"><rect width="1000" height="1000" rx="22"/></clipPath>
 <clipPath id="m"><circle cx="500" cy="500" r="282"/></clipPath>
 <filter id="paint"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="{3+scheme}"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <filter id="glaze"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" values="0 0 0 0 0.45  0 0 0 0 0.4  0 0 0 0 0.3  0 0 0 0.07 0"/></filter>
 <radialGradient id="sheen" cx="0.22" cy="0.16" r="0.9"><stop offset="0" stop-color="#fff" stop-opacity="0.55"/><stop offset="0.35" stop-color="#fff" stop-opacity="0.08"/><stop offset="1" stop-color="#3a2a10" stop-opacity="0.14"/></radialGradient>
 <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.8"/><stop offset="1" stop-color="#5a4a30" stop-opacity="0.5"/></linearGradient>
</defs>
<g clip-path="url(#t)">
 <rect width="1000" height="1000" fill="{G}"/>
 <g filter="url(#paint)">{corners}{edges}{leaves}
  <circle cx="500" cy="500" r="340" fill="none" stroke="{B}" stroke-width="5"/>{scallop}
  <circle cx="500" cy="500" r="300" fill="#F8F3E8" stroke="{B}" stroke-width="14"/>
  <circle cx="500" cy="500" r="284" fill="none" stroke="{Y}" stroke-width="6"/>
  <rect x="14" y="14" width="972" height="972" rx="12" fill="none" stroke="{B}" stroke-width="10"/>
 </g>
 <image href="data:image/png;base64,{img}" x="210" y="214" width="580" height="580" clip-path="url(#m)"/>
 <rect width="1000" height="1000" filter="url(#glaze)"/>
 <rect width="1000" height="1000" fill="url(#sheen)"/>
 <rect x="3" y="3" width="994" height="994" rx="20" fill="none" stroke="url(#edge)" stroke-width="6"/>
</g></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000})
    for i in range(1,6):
        pg.set_content('<html><body style="margin:0;background:transparent">'+tile(f'd{i}.png',(i+1)%2)+'</body></html>')
        pg.screenshot(path=f'azul-tile-{i}.png',omit_background=True)
    b.close()
from PIL import Image
W=Image.new('RGB',(1500,300),'#ddd')
for i in range(1,6): W.paste(Image.open(f'azul-tile-{i}.png').convert('RGB').resize((290,290)),(300*(i-1)+5,5))
W.save('tiles.jpg')
