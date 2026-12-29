"""132: iconos propios (dibujados para Golfinger), en modo pruebas: interruptor «Iconos nuevos». Es solo dibujo, así que con ellos puestos los resultados cuentan.
Los dibujos salen de tools/iconos/iconos.py. Para publicarlos: añadir ic:1 a PRU_OK.
Uso: python3 tools/patches/patch132.py index.html"""
import sys,json,re,os,subprocess
f=sys.argv[1];s=open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','iconos');sys.path.insert(0,d)
import iconos
usa=['ajustes','pausa','copa','copaN','comparte','comparteN','dedo','manual','instala','mapa','apunta','lupa','mueve','graba','salta','reinicia','jugador','invita','sigue']
num=lambda m:(lambda v:v[1:] if v.startswith('0.') else '-'+v[2:] if v.startswith('-0.') else v)(f'{float(m[0]):.2f}'.rstrip('0').rstrip('.'))
cue={k:re.sub(r'(?<![\w#.])-?\d*\.\d+',num,re.sub(r'(?<=[A-Za-z])(-?\d*\.\d+)',lambda m:num(m),re.sub(r'^<svg[^>]*>|</svg>$','',iconos.I[k]))) for k in usa}
js=json.dumps(cue,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
R("const PRU_OK={eq:","""/* iconos propios: mismo trazo que la bolsa y la diana, con ideas de golf. Los dibuja tools/iconos/iconos.py */
const ICO="""+js+""",icoS=(k,z)=>`<svg class="gi" width="${z}" height="${z}" viewBox="0 0 32 32" fill="none" stroke="${/N$/.test(k)?'#0c0b10':'#16324a'}" stroke-width="${/N$/.test(k)?1.6:2.3}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICO[k]}</svg>`,
 ICP={mSetB:'ajustes',gear:'pausa',bXrL:'copa',bImpL:'copaN',bImpS:'comparteN',bTut:'dedo',bMan:'manual',bIns:'instala',mapB:'mapa',aimB:'apunta',grB:'lupa',movB:'mueve',rcB:'graba',skB:'salta',rInv:'invita'},icV=new Map;
function icPon(){const on=pru('ic');for(const i in ICP){const b=$(i),v=b&&b.querySelector('svg');if(!v)continue;if(on&&!icV.has(i)){icV.set(i,v);const t=document.createElement('template');t.innerHTML=icoS(ICP[i],Math.max(29,Math.round((+v.getAttribute('width')||26)*1.16)));v.replaceWith(t.content.firstChild)}else if(!on&&icV.has(i)){v.replaceWith(icV.get(i));icV.delete(i)}}fxUI()}
const PRU_OK={eq:""")
R("function pruPon(){eqPon();","function pruPon(){icPon();eqPon();")
R("const PRUL=[[","const PRUL=[['ic','Iconos nuevos','Dibujados para Golfinger: engranaje con bola, copa con la bola dentro, el dedo del logo… Es solo dibujo: con esto puesto, tus resultados cuentan.'],[")
R("e.innerHTML=f?'<svg width=\"28\" height=\"28\" viewBox=\"0 0 24 24\"","e.innerHTML=pru('ic')?icoS(f?'jugador':'sigue',31):f?'<svg width=\"28\" height=\"28\" viewBox=\"0 0 24 24\"")
s=re.sub(r"(r\.innerHTML=)REI\+",r"\1(pru('ic')?icoS('reinicia',25):REI)+",s)
R("\n#m1x{gap:8px}","\n#m1x svg.gi{width:28px;height:28px}\n#m1x{gap:8px}") if s.count("\n#m1x{gap:8px}")==1 else R("#m1x svg{width:23px;height:23px}","#m1x svg{width:23px;height:23px}#m1x svg.gi{width:28px;height:28px}")
# al abrir, si está encendido
R("setTimeout(bienve,1800);","setTimeout(bienve,1800);setTimeout(()=>{if(pru('ic'))icPon()},0);")
open(f,'w',encoding='utf-8').write(s);print('ok',len(s))
