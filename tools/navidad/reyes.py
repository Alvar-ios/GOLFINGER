"""Los logos de Reyes: la corona en lugar del gorro. Salen navidad/reyes-icon.svg, reyes-icon-192.png, reyes-apple-touch-icon.png y reyes-boot.webp.
Uso, desde la raíz del repo: python3 tools/navidad/reyes.py  (necesita pillow y playwright). La misma corona se dibuja en el juego: tools/patches/p152/corona.js"""
import io,re
from PIL import Image,ImageSequence
from playwright.sync_api import sync_playwright
K="M-.84 -.70L-1.04 -1.56L-.52 -1.16L0 -1.86L.52 -1.16L1.04 -1.56L.84 -.70Q0 -.42 -.84 -.70Z"
B="M-.90 -.90Q0 -.62 .90 -.90L.85 -.60Q0 -.32 -.85 -.60Z"
def cor(ink='#1d3527'):return f'''<defs><linearGradient id="ryo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe98f"/><stop offset=".5" stop-color="#ffc62e"/><stop offset="1" stop-color="#d98f0c"/></linearGradient></defs><g stroke="{ink}" stroke-width=".1" stroke-linejoin="round" stroke-linecap="round"><path d="{K}" fill="url(#ryo)"/><path d="M-.74 -1.02L-.80 -1.30M-.10 -1.50L-.30 -1.18" stroke="#fff6c8" stroke-width=".08" fill="none"/><path d="{B}" fill="#d8343a"/><circle cx="0" cy="-.56" r=".125" fill="#6cc4ff"/><circle cx="-.50" cy="-.64" r=".095" fill="#8fe06a"/><circle cx=".50" cy="-.64" r=".095" fill="#8fe06a"/><circle cx="-1.04" cy="-1.58" r=".13" fill="#fffdf6"/><circle cx="0" cy="-1.90" r=".15" fill="#fffdf6"/><circle cx="1.04" cy="-1.58" r=".13" fill="#fffdf6"/></g>'''
s=open('navidad/icon.svg').read();i=s.index('<g transform="translate(0.00 -82.00) scale(1.0000 1.0000) rotate(7');j=s.index('</g></g><circle r="300"',i)
ic=s[:i]+'<g transform="translate(0 -82) rotate(5 0 -0.85) scale(96)">'+cor()+s[j:];open('navidad/reyes-icon.svg','w').write(ic)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    def foto(svg,w,h,t=False):
        pg.set_viewport_size(dict(width=w,height=h));pg.set_content(f'<style>*{{margin:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>'+svg);return Image.open(io.BytesIO(pg.screenshot(omit_background=t))).convert('RGBA')
    for n,f in((192,'reyes-icon-192'),(180,'reyes-apple-touch-icon')):foto(ic,n,n).convert('RGB').save(f'navidad/{f}.png',optimize=True)
    C=foto(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1.3 -2.2 2.6 2">{cor()}</svg>',1040,800,True);b.close()
im=Image.open('brand/boot.webp');F=[];D=[]
for q in ImageSequence.Iterator(im):
    q=q.convert('RGBA');D.append(q.info.get('duration',33));a=q.getchannel('A').load();best=(0,0,0)
    top=next(y for y in range(300) if any(a[x,y]>200 for x in range(40,260)))
    for y in range(top,290):
        xs=[150] if a[150,y]>200 else []
        if xs:
            l=r=150
            while a[l-1,y]>200:l-=1
            while a[r+1,y]>200:r+=1
            xs=[l,r]
        if xs and xs[-1]-xs[0]>best[0]:best=(xs[-1]-xs[0],y,(xs[0]+xs[-1])/2)
    w,cy,cx=best;rx=w/2/1.075;ry=(cy-top)/1.075;c=C.resize((max(1,round(2.6*rx)),max(1,round(2*ry))),Image.LANCZOS);f=Image.new('RGBA',(300,338));f.alpha_composite(q,(0,38));o=Image.new('RGBA',(300,338));o.paste(c,(round(cx-1.3*rx),round(38+cy-2.2*ry)));f.alpha_composite(o);F.append(f)
F[0].save('navidad/reyes-boot.webp',save_all=True,append_images=F[1:],duration=33,loop=0,quality=72,method=6)
