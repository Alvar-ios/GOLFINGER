"""143: en la presentación de cada hoyo salen el campo y su bandera (en los 18 pares 3, el campo de verdad, el número que tiene allí y el país), y el banderín del 18 de cada campo es la bandera de su país.
Para todos. Solo dibujo: ni físicas ni distancias. Código en p143/. Uso: python3 tools/patches/patch143.py index.html"""
import sys,os
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p143',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ---------- presentación
R('<b class="out" id="iP">Par 5</b></div>','<b class="out" id="iP">Par 5</b><div id="iC"></div></div>')
R("function teeUI(){$('iN').textContent=hn(HN);",P('banderas.js')+"function teeUI(){$('iN').textContent=hn(HN);sitUI();")
# el nombre del campo ya va arriba: abajo queda el apodo del hoyo
R("LX(`${HO.nom}, ${HO.sub}. ${HO.txt}`,`${HO.nen||HO.nom}, ${HO.sen||HO.sub}. ${HO.en}`)","LX(`${HO.sub}. ${HO.txt}`,`${HO.sen||HO.sub}. ${HO.en}`)")
# ---------- el banderín: rectangular cuando es la bandera de un país
R("w=.75*(1-u),l=u*2.4","w=.75*(f.pais?1:1-u),l=u*2.4")
R(" P=G?P:{x:0,f:0,a:0,c:null};kCam=kCam0=0;back=1}"," banPon();P=G?P:{x:0,f:0,a:0,c:null};kCam=kCam0=0;back=1}")
# ---------- estilos
R("#iT{display:grid;grid-template-columns:repeat(4,1fr);",P('banderas.css')+"#iT{display:grid;grid-template-columns:repeat(4,1fr);")
open(f,'w',encoding='utf-8').write(s);print('ok 143')
