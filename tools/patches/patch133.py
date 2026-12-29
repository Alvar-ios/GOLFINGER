"""133: los iconos nuevos, para todos. La pausa vuelve a ser dos barras, con el trazo de los demás.
Uso: python3 tools/patches/patch133.py index.html"""
import sys,re,json
f=sys.argv[1];s=open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("PRU_OK={eq:","PRU_OK={ic:1,eq:")
a=s.index("const PRUL=[['ic',");b=s.index("],[",a);s=s[:a]+"const PRUL=[["+s[b+3:]
v=r'<rect x=\"6.5\" y=\"4.5\" width=\"7\" height=\"23\" rx=\"3.2\" fill=\"#ffc93c\"/><rect x=\"18.5\" y=\"4.5\" width=\"7\" height=\"23\" rx=\"3.2\" fill=\"#ffc93c\"/>'
a=s.index('"pausa":"');b=s.index('","copa":"');s=s[:a]+'"pausa":"'+v+s[b:]
open(f,'w',encoding='utf-8').write(s);print('ok',len(s))
