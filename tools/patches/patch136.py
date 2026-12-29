"""136: Equipo con la misma interfaz que el resto. Las pantallas están en equipo/pantalla.js y equipo/ropa.js (cambiadas ahí);
aquí solo se sube el número para que los móviles bajen los ficheros nuevos.
Uso: python3 tools/patches/patch136.py index.html"""
import sys
f=sys.argv[1];s=open(f,encoding='utf-8').read();a="q.src='equipo/'+f+'.js?v=7'";assert s.count(a)==1;open(f,'w',encoding='utf-8').write(s.replace(a,a.replace('v=7','v=8')));print('ok')
