"""120 · Repeticiones: el palo se mueve siempre (se graba la postura, no las piezas), cámaras de televisión en el hoyo entero y resumen de la vuelta a vista de pájaro con los mejores golpes. El código está en js/p120_*.js"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cab import P
p=P();rep=p.rep
js=lambda n:open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'js',n),encoding='utf-8').read()
# --- postura: qué se le pidió al palo por última vez; con TVP el swing es completo y giran los hombros
rep("function poseClub(x,lat,lag){","const pz=[0,0,0];let TVP=0;\nfunction poseClub(x,lat,lag){pz[0]=x;pz[1]=lat;pz[2]=lag||0;")
rep("const th=x>=0?x*thMax:x,c=CLUBS[cfg.club],short=c.kind==='putt'?.55:1,t=x>=0?th*short:th;","const c=CLUBS[cfg.club],pt_=c.kind==='putt',th=x>=0?x*(TVP?pt_?1:1.5:thMax):TVP?Math.max(x,pt_?-.75:-1.75):x,short=pt_?.55:1,t=x>=0?th*short:th,kA=TVP&&!pt_?1:.62;")
rep("const h=at(RAD,t),M=MOD[c.id];","const h=TVP&&!pt_?at(.62,t).addScaledVector(D0,(RAD-.62)*Math.cos(t*1.42)).add(V(0,0,(RAD-.62)*Math.sin(t*1.42))):at(RAD,t),M=MOD[c.id];if(TVP)tvGiro(pt_?t*.35:t);")
rep("const ha=at(.62,t*.62-lag),","const ha=at(.62,t*kA-lag),")
rep("arms.forEach((m,i)=>between(m,V(-.62,1.3,(i?.2:-.2)+zo),","arms.forEach((m,i)=>between(m,TVP?V(-.62,1.3,(i?.2:-.2)+zo).applyMatrix4(tvM):V(-.62,1.3,(i?.2:-.2)+zo),")
# --- grabación, vídeo y televisión
i=p.t.index("/* ---------- Repeticiones: cada golpe se guarda y se puede sacar como vídeo mp4 ---------- */");j=p.t.index("/* telemetria ligera de rendimiento",i);old=p.t[i:j]
def tr(a,z):
    q=old.index(a);return old[q:old.index(z,q)]
au=tr("/* audio de la repeticion","let srV=0,");ui=tr("let srV=0,","async function srExport(all){")
c="srO=body.contains('end')";assert ui.count(c)==1
ui=ui.replace(c,"srO=TV||body.contains('end')")
c="e.hidden=!ok;$('eRh').hidden=!(SR.H.length&&SR.H.every(h=>h.key===SR.key))";assert ui.count(c)==1
ui=ui.replace(c,"const rv=S.ph==='end'&&!TV&&RD.rec&&RD.rec.length>0;e.hidden=!ok&&!rv;$('eRc').hidden=!ok;$('eRv').hidden=!rv;$('eRh').hidden=!(ok&&SR.H.length&&SR.H.every(h=>h.key===SR.key))")
p.t=p.t[:i]+js('p120_sr.js')+au+ui+js('p120_vid.js')+js('p120_tv.js')+js('p120_res.js')+p.t[j:]
# --- bucle: mientras hay televisión, manda ella
rep(" if(S.ph==='intro'||S.ph==='end'){flyCam();"," if(TV){tvTick(dt);ren.render(scene,cam);return}\n if(S.ph==='intro'||S.ph==='end'){flyCam();")
# --- se guardan los recorridos de la vuelta
rep("sendHole(n);sendReplay();$('eRt').hidden","sendHole(n);sendReplay();recPut();$('eRt').hidden")
rep("cfg.last={xr:RND.xr?1:0,c:RND.c,","cfg.last={rid:RND.rid,xr:RND.xr?1:0,c:RND.c,")
rep("$('tjT').textContent='';drawCard();","$('tjT').textContent='';$('tjV').hidden=!(cfg.last.rid&&RECS()[cfg.last.rid]);$('tjV').lastChild.textContent=LX('Ver el resumen de la vuelta','Watch your round recap');drawCard();")
# --- matas: para que ninguna cámara se meta dentro de una
rep(" /* colisiones: [radio del tronco"," f.matas=new Map();for(const c of cells.values())for(const k in c.b)for(const q of c.b[k]){const s=q[2],y=at(q[0],q[1]);for(let i=Math.floor((q[0]-s*1.6)/5);i<=Math.floor((q[0]+s*1.6)/5);i++)for(let j=Math.floor((q[1]-s*1.6)/5);j<=Math.floor((q[1]+s*1.6)/5);j++){const z=i*4096+j,l=f.matas.get(z);l?l.push([q[0],q[1],s,y]):f.matas.set(z,[[q[0],q[1],s,y]])}}\n /* colisiones: [radio del tronco")
rep("q=S.ph,ok=(q==='menu'||","q=S.ph,ok=!TV&&(q==='menu'||")
# --- botones
rep('<div id="eRw" hidden><button id="eRc" type="button" class="pill">Guardar último golpe</button><button id="eRh" type="button" class="pill">Guardar hoyo entero</button></div>',
 '<div id="eRw" hidden><button id="eRv" type="button" class="pill"><svg width="15" height="17" viewBox="0 0 15 17" aria-hidden="true"><path d="M2 2v13l11-6.500z" fill="#16324a" stroke="#16324a" stroke-width="3" stroke-linejoin="round"/></svg><span>Ver la repetición</span></button><button id="eRc" type="button" class="pill">Guardar último golpe</button><button id="eRh" type="button" class="pill">Guardar hoyo entero</button></div>')
rep('<div id="tjP"><input id="tjN"','<div id="tjP"><button id="tjV" type="button" class="pill" hidden><svg width="17" height="19" viewBox="0 0 15 17" aria-hidden="true"><path d="M2 2v13l11-6.500z" fill="#16324a" stroke="#16324a" stroke-width="3" stroke-linejoin="round"/></svg><span></span></button><input id="tjN"')
rep('<div id="end" class="ov">','<div id="tvx"><canvas id="tvC" aria-hidden="true"></canvas><div><button type="button" id="tvX" class="pill">Cerrar</button><button type="button" id="tvN" class="pill big">Saltar</button></div></div>\n<div id="end" class="ov">')
rep("body.tj #tj{display:grid}","body.tj #tj{display:grid}\n#tjP #tjV{height:54px;font-size:18px;font-weight:900;background:var(--sun);display:flex;align-items:center;justify-content:center;gap:10px}#tjP #tjV[hidden]{display:none}\n#tvx{position:fixed;inset:0;z-index:5;display:none}body.tv #tvx{display:block}#tvC{position:absolute;left:0;top:env(safe-area-inset-top);width:100%;height:calc(100% - env(safe-area-inset-top) - env(safe-area-inset-bottom));cursor:pointer}#tvx>div{position:absolute;left:14px;right:14px;bottom:calc(14px + env(safe-area-inset-bottom));display:flex;justify-content:space-between;pointer-events:none}#tvx button{pointer-events:auto;height:46px;padding:0 18px;font-size:16px}#tvx #tvN{background:var(--sun);font-size:19px}\nbody.tv #end,body.tv #tj,body.tv #hud,body.tv #bot,body.tv #aimP,body.tv #card,body.tv #toast,body.tv #word,body.tv #big,body.tv #imp,body.tv #mb,body.tv #rcB,body.tv #menu,body.tv #onl{display:none!important}\n#eRw{display:flex;flex-wrap:wrap;gap:8px}#eRw[hidden],#eRw [hidden]{display:none!important}#eRw button{flex:1 1 40%;font-weight:800;font-size:15px;padding:9px 10px;white-space:nowrap}#eRw #eRv{flex-basis:100%;background:var(--sun);display:flex;align-items:center;justify-content:center;gap:9px;font-size:17px}")
rep("window.lab={newMatch,","window.lab={get TV(){return TV},go,tvVuelta,tvEste,tvLista,tvVid,tvSR,tvRec,tvShot,tvDraw,tvAire,tvSave,tvBack,tvPon,tvTop,recPut,RECS,openCard,vidGo,newMatch,")
rep('var D={"Anterior": "Previous",','var D={"Ver la repetición": "Watch the replay", "Anterior": "Previous",')
p.fin(120)
