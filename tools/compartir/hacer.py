"""Imágenes de la vista previa de los enlaces (WhatsApp, iMessage, Instagram…), 1200 × 630.
   python3 tools/compartir/hacer.py        → compartir/<época>-<qué>[-campo]-<idioma>.jpg  (época: n normal, r del 1 al 6 de enero)
   Qué imagen y qué texto lleva cada enlace lo decide api/enlace.js. Lo importante va en el cuadrado del centro: WhatsApp a veces recorta ahí.
   Después de cambiar una imagen hay que subir el V de api/enlace.js, porque WhatsApp guarda las viejas."""
import os,re,io,base64
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));S=os.path.join(R,'compartir')
b64=lambda f,t:f'data:{t};base64,'+base64.b64encode(open(os.path.join(R,f),'rb').read()).decode()
CSS=re.findall(r'@font-face\{font-family:"Lilita One".*?\}',open(os.path.join(R,'index.html'),encoding='utf-8').read(),re.S)[0]
LOGO={'n':b64('brand/svg/golfinger-logo.svg','image/svg+xml'),'r':b64('navidad/reyes-logo.webp','image/webp')}
FOTO={'n':'nacional','p':'pedrena','k':'clubcampo','v':'valderrama','m':'pebble','y':'pares3','z':'banff-reto'}
NOM={'n':'Centro Nacional','p':'Pedreña','k':'Club de Campo','v':'Valderrama','m':'Pebble Beach','y':('Los 18 pares 3','The 18 par 3s'),'z':('Reto de Reyes','Three Kings Challenge'),'':None}
PLAY='<svg class="pl" viewBox="0 0 100 100"><circle cx="50" cy="53" r="44" fill="#16324a"/><circle cx="50" cy="48" r="43" fill="#ffc93c" stroke="#16324a" stroke-width="6"/><path d="M40 30.500v35a3 3 0 0 0 4.600 2.500l27-17.500a3 3 0 0 0 0-5l-27-17.500a3 3 0 0 0-4.600 2.500z" fill="#16324a"/></svg>'
T={'golpe':('MIRA ESTE GOLPE','WATCH THIS SHOT'),'duelo':('¿ME GANAS?','CAN YOU BEAT ME?'),'grupo':('ÚNETE AL GRUPO','JOIN THE GROUP'),'amigo':('¿JUGAMOS?','FANCY A ROUND?'),'hoyo':('¿EN CUÁNTOS LO HACES?','HOW MANY SHOTS?'),'putt':('¿LO METES TÚ?','CAN YOU HOLE IT?'),'inicio':('GOLF CON UN DEDO','ONE-FINGER GOLF'),'reyes':('SAL CON TRES PALOS','ONLY THREE CLUBS')}
# qué, campos
L=[('golpe',['n','p','k','v','m','y','z','']),('duelo',['n','p','k']),('hoyo',['n','p','k']),('grupo',['']),('amigo',['']),('putt',['']),('inicio',['']),('reyes',['z'])]
def html(ep,q,c,i):
    fo=FOTO.get(c) or {'grupo':'clubcampo','amigo':'pedrena','putt':'nacional'}.get(q,'nacional');n=NOM[c];n=n[i] if isinstance(n,tuple) else n
    if q=='inicio' and ep=='r':fo='banff'
    t=T[q][i];oscuro=c=='z' or fo=='banff'
    return f'''<style>{CSS}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;overflow:hidden;position:relative;font-family:"Lilita One";text-align:center}}
.f{{position:absolute;inset:0;background:url({b64('campos/'+fo+'.jpg','image/jpeg')}) 50% 55%/cover}}.f::after{{content:"";position:absolute;inset:0;background:radial-gradient(closest-side at 50% 42%,{'#10245a66' if oscuro else '#0b3a5a44'},#0000),linear-gradient(#0000 52%,{'#0d1c4ad0' if oscuro else '#0e2c44b8'})}}
main{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:20px 0 34px}}
.lo{{height:{330 if ep=='r' else 318}px;filter:drop-shadow(0 8px 0 #16324a55)}}.con .lo{{height:262px}}.pl{{width:118px;height:118px;margin:-4px 0 -8px}}
h1{{font-weight:400;font-size:{74 if len(t)<17 else 62}px;line-height:1;color:#fffdf6;-webkit-text-stroke:18px #16324a;paint-order:stroke fill;white-space:nowrap;text-shadow:0 8px 0 #16324a}}
p{{display:inline-block;background:#ffc93c;color:#16324a;border:6px solid #16324a;border-radius:24px;box-shadow:0 7px 0 #16324a;padding:9px 28px 11px;font-size:40px;line-height:1}}</style>
<div class="f"></div><main class="{'con' if q=='golpe' else ''}"><img class="lo" src="{LOGO[ep]}">{PLAY if q=='golpe' else ''}<h1>{t}</h1><p>{n or ('Gratis y sin descargar','Free, no download')[i]}</p></main>'''
if __name__=='__main__':
    os.makedirs(S,exist_ok=True);tot=0
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport=dict(width=1200,height=630))
        for ep in 'nr':
            for q,C in L:
                if q=='reyes' and ep=='n':continue
                for c in C:
                    if c=='z' and ep=='n' and q!='golpe':continue
                    for i,l in enumerate(('es','en')):
                        pg.set_content(html(ep,q,c,i));pg.evaluate('document.fonts.ready');pg.evaluate("document.fonts.load('40px \"Lilita One\"')");pg.wait_for_function("document.querySelector('.lo').complete")
                        f=os.path.join(S,'-'.join(x for x in(ep,q,c,l) if x)+'.jpg');Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f,quality=80,optimize=True,progressive=False);tot+=os.path.getsize(f)
        b.close()
    print(len(os.listdir(S)),'imágenes',round(tot/1e6,1),'MB')
