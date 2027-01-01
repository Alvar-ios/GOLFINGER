"""Publica el juego: toma index.html de trabajo, le añade las etiquetas de cabecera (si aún no las tiene)
y lo escribe en el repo. No toca README, iconos ni manifest (a diferencia de web.py, que solo se usa para regenerarlos).
Uso:  python3 tools/publish.py ORIGEN.html DESTINO/index.html
Es idempotente: si el ORIGEN ya viene del repo, lo deja como está."""
import re,sys,time
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
m=re.search(r'<meta name="claude:search"[^>]*>\n',s)
if m:
    head=open(__file__.replace('publish.py','head.html'),encoding='utf-8').read()
    s=s.replace(m[0],head,1)
s=s.replace('<claude-share></claude-share>','',1)
if s.count('en Golfinger. ¿Me ganas?`')==1:
    s=s.replace('en Golfinger. ¿Me ganas?`','en Golfinger. ¿Me ganas? https://golfinger.vercel.app`')
# versión de lo publicado (día y hora): la usa el panel para saber si un fallo empezó con un cambio
ver=time.strftime('%m%d-%H%M')
s=re.sub(r"(const PFM=\{[^\n]{0,260}?ver:')[^']*'",lambda m:m[1]+ver+"'",s,count=1)
open(dst,'w',encoding='utf-8').write(s)
# las pestañas viejas lo miran para recargarse solas (VFR en el juego)
import os;open(os.path.join(os.path.dirname(os.path.abspath(dst)),'version.json'),'w').write('{"v":"'+ver+'"}\n')
print('ok',len(s))
