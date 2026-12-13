# Extract the pencil lines of the S.K. dragons as cobalt-on-transparent PNGs (square, head and body).
import sys
from PIL import Image, ImageChops, ImageOps
K='/Users/jonathankarp/kawaiisummit-site/public/_assets/kawaii-2027/'
COB=(22,52,132)
def from_face(n, sq):
    im=Image.open(K+f'face-{n}.webp').convert('RGB').crop(sq)
    from PIL import ImageStat; bg=Image.new('RGB',im.size,tuple(int(v) for v in ImageStat.Stat(im).median))
    d=ImageChops.difference(im,bg).convert('L')
    a=d.point(lambda v: 0 if v<14 else min(255,int((v-14)*3.2)))
    return a
def from_sheet(sq):
    im=Image.open('/Users/jonathankarp/kawaiisummit-site/public/_assets/kawaii-2027/intro-dragons.webp').convert('RGBA').crop(sq)
    return im.split()[3].point(lambda v: min(255,int(v*1.3)))
jobs={'d1':lambda: from_face(1,(60,190,840,970)),'d2':lambda: from_face(2,(90,120,870,900)),
      'd3':lambda: from_face(3,(70,150,850,930)),'d4':lambda: from_face(4,(70,170,850,950)),
      'd5':lambda: from_sheet((1170,300,1790,920))}
for k,f in jobs.items():
    a=f(); out=Image.new('RGBA',a.size,COB+(0,)); out.putalpha(a); out=out.resize((800,800),Image.LANCZOS); out.save(k+'.png')
    bg=Image.new('RGBA',out.size,(245,240,226,255)); bg.alpha_composite(out); bg.convert('RGB').resize((260,260)).save(k+'-v.jpg')
W=Image.new('RGB',(1300,260),'white')
for i,k in enumerate(jobs): W.paste(Image.open(k+'-v.jpg'),(260*i,0))
W.save('lines.jpg')
