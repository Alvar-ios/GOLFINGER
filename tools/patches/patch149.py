# Parche 149: vuelve la bola del dedo en la portada. El parche 134 borró su lienzo (#lgC) y el bocadillo (#lgB). Uso: python3 patch149.py index.html
import sys
f=sys.argv[1];s=open(f,encoding='utf-8').read()
i=s.index('<div id="logo">');j=s.index('</svg></div>',i)+len('</svg></div>');assert 'id="lgC"' not in s
s=s[:j]+'<canvas id="lgC" aria-hidden="true"></canvas><div id="lgB" hidden>Buena bola, Sergio...</div>'+s[j:]
open(f,'w',encoding='utf-8').write(s)
