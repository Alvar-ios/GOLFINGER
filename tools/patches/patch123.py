"""123 · Bolsa de hasta 14 palos, menú de Equipo nuevo y fitting, todo con el interruptor «eq» del modo pruebas.
Los palos de más, la pantalla y el fitting van en equipo/nuevo.js y equipo/pantalla.js. Aquí solo quedan los enganches; apagado, todo es como siempre."""
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# físicas: el sitio de cada palo en la bolsa (0 driver … 1 sand) puede venir con el palo; ajustar un solo palo
r("const face=(c,k,d=.4)=>{const x=CLUBS.indexOf(c)/8,","const face=(c,k,d=.4)=>{const x=c.x??CLUBS.indexOf(c)/8,")
r("if(k==='sand')return c.id==='SW'?","if(k==='sand')return c.id==='SW'||c.sw?")
r("function equip(kind,n){const g=GEAR[kind][n]||GEAR[kind][DEF[kind]];for(const c of CLUBS){if(c.kind!==kind)continue;c.g=g;c.carry=c.b.carry*g.carry;c.la=c.b.la+g.la;c.spin=c.b.spin*g.spin*(1-g.sc*Math.min(1,Math.max(0,(c.b.la-14.8)/9)));if(kind!=='putt')c.vmax=c.vm[g.id]??=solveV(c)}for(const k in PC)delete PC[k]}",
"const viste=(c,n)=>{const g=GEAR[c.kind][n]||GEAR[c.kind][DEF[c.kind]];c.g=g;c.carry=c.b.carry*g.carry;c.la=c.b.la+g.la;c.spin=c.b.spin*g.spin*(1-g.sc*Math.min(1,Math.max(0,(c.b.la-14.8)/9)));if(c.kind!=='putt')c.vmax=c.vm[g.id]??=solveV(c);for(const k in PC)delete PC[k]};\nfunction equip(kind,n){for(const c of CLUBS)if(c.kind===kind)viste(c,n)}")
r("GEAR,DEF,equip,RC,","GEAR,DEF,equip,viste,RC,")
# si se apaga el modo pruebas con un palo de más en la mano o guardado en una repetición, se vuelve a uno de siempre
r("try{Object.assign(cfg,JSON.parse(localStorage.getItem('golpeo')||'{}'))}catch(e){}\n","try{Object.assign(cfg,JSON.parse(localStorage.getItem('golpeo')||'{}'))}catch(e){}\nif(!(cfg.club<10))cfg.club=0;for(const z in cfg.cl)if(!(cfg.cl[z]<10))cfg.cl[z]={range:0,chip:8,putt:9}[z]||0;\n")
r("const RECS=()=>{try{return JSON.parse(localStorage.getItem('golfRecs'))||{}}catch(e){return{}}};","const RECS=()=>{try{const o=JSON.parse(localStorage.getItem('golfRecs'))||{};for(const k in o)for(const h in o[k].h||{})for(const s of o[k].h[h].r||[])if(!CLUBS[s.c])s.c=4;return o}catch(e){return{}}};")
# la bolsa: qué palos hay en cada zona, y el más parecido cuando se pide uno que no se lleva
r("const EQA=()=>window.EQN&&EQN.on()?EQN.eq:cfg.eq,EQT=()=>window.EQN&&EQN.on()?EQN.EQ():EQ;","const eqOn=()=>!!window.EQN&&EQN.on(),EQA=()=>eqOn()?EQN.eq:cfg.eq,enB=(i,l)=>eqOn()&&!l.includes(i)?EQN.cerca(i,l):i;")
r("ZC.hole=e.k!=null?[e.k]:ZH;","ZC.hole=e.k!=null?[e.k]:eqOn()?EQN.hole():ZH;")
r("Golf.mod({});ZC.hole=ZH;","Golf.mod({});ZC.hole=eqOn()?EQN.hole():ZH;")
r("function setClub(i){const l=ZC[zone];if(!l.includes(i))return;","function setClub(i){const l=ZC[zone];i=enB(i,l);if(!l.includes(i))return;")
r("function enter(z){setZone(z);cfg.club=cfg.cl[z];","function enter(z){setZone(z);cfg.club=enB(cfg.cl[z],ZC[z]);")
r("if(/^\\d$/.test(k))setClub((+k+9)%10);","if(/^\\d$/.test(k))setClub(eqOn()?EQN.tecla(+k):(+k+9)%10);")
r("const rc=i=>reachOf(CLUBS[i]);c=8;for(let i=8;i>=max;i--){if(rc(i)>rc(c))c=i;if(rc(i)*1.03>=E){c=i;break}}}","const rc=i=>reachOf(CLUBS[i]);BL=eqOn()?EQN.cortos():[8,7,6,5,4,3,2,1,0];c=BL[0];for(const i of BL){if((eqOn()?CLUBS[i].x*8:i)<max)continue;if(rc(i)>rc(c))c=i;if(rc(i)*1.03>=E){c=i;break}}}")
r("ice'?1:lie==='semi'||lie==='stone'?2:lie==='sand'?5:3;let c=9;","ice'?1:lie==='semi'||lie==='stone'?2:lie==='sand'?5:3;let c=9,BL=[8,7];")
r("if(!RND.ev&&c===8&&max<8&&TB&&bsAt(D)>1){cfg.club=c=7;pose()}","if(!RND.ev&&c===BL[0]&&BL[1]!=null&&max<8&&TB&&bsAt(D)>1){cfg.club=c=BL[1];pose()}")
r("function tvPalo(i){cfg.club=i;","function tvPalo(i){if(eqOn())EQN.asegura(CLUBS[i].id);cfg.club=i;")
r("function refit(){const k=look_();if(k===setN)return;setN=k;const E=EQA();for(const q in E)Golf.equip(q,E[q]);","function refit(){const k=look_();if(k===setN)return;setN=k;const E=EQA();if(eqOn())EQN.viste();else for(const q in E)Golf.equip(q,E[q]);")
r("if(window.EQN&&EQN.on())fam=EQN.monta(fam);","if(eqOn())fam=EQN.monta(fam);")
r("const SMI={DR:1.48,'3W':1.46,HY:1.43,","const SMI={DR:1.48,'3W':1.46,'5W':1.45,'7W':1.44,'4H':1.42,'2I':1.42,'3I':1.41,'4I':1.40,'6I':1.35,W50:1.2,W52:1.18,W54:1.15,W58:1.09,W60:1.06,HY:1.43,")
r("const SHN={DR:'Driver',","const SHN={'5W':'M5','7W':'M7','4H':'Híb. 4','2I':'H2','3I':'H3','4I':'H4','6I':'H6',W50:'50°',W52:'52°',W54:'54°',W58:'58°',W60:'60°',DR:'Driver',")
r("{DR:1,'3W':1.03,HY:1.07}[c.id]||1;","{DR:1,'3W':1.03,'5W':1.04,'7W':1.05,'4H':1.08,HY:1.07}[c.id]||1;")
# pantalla de Equipo: la de siempre, sin los restos del parche 122, o la nueva
r("geI=EQT()[g].i;","geI=EQ[g].i;")
r("else{const e=EQT()[GE],A=EQA(),o=e.o[A[GE]],c=CLUBS[geI];","else{const e=EQ[GE],A=cfg.eq,o=e.o[A[GE]],c=CLUBS[geI];")
r("$('eqC').innerHTML=window.EQN&&EQN.on()?EQN.pie():GE==='putt'","$('eqC').innerHTML=GE==='putt'")
r("else if(d.set){EQN.todo(d.set);tone(520,780,.07,.14,'triangle');eqShow(GE,geI);save()}else if(d.o){EQA()[GE]=d.o;","else if(d.o){cfg.eq[GE]=d.o;")
r("function eqUI(){const M=cfg.ch;","""const eqRopa=()=>{const M=cfg.ch;return ROPA.map(([n,k,c,o,p])=>`<div class="wr"><span>${n}</span><div class="sg">${o.map((t,i)=>esc(t,`data-w="${k}" data-v="${i}"`,M[k]===i)).join('')}</div><div class="dots">${p.map(i=>{const q=typeof i==='number'?SW[i]:i;return`<button type="button" data-w="${c}" data-v="${q}" style="background:${q}" aria-label="Color ${q}" aria-pressed="${M[c]===q}"></button>`}).join('')}</div></div>`).join('')+`<div class="wr"><span style="grid-column:1;margin:0">Piel</span><div class="dots">${PIEL.map(q=>`<button type="button" data-w="s" data-v="${q}" style="background:${q}" aria-label="Tono ${q}" aria-pressed="${M.s===q}"></button>`).join('')}</div></div>`};
function eqUI(){if(eqOn()){EQN.ui();return}""")
i=s.index("if(w){$('eqW').innerHTML=ROPA.map(");j=s.index("\n",i)
s=s[:i]+"if(w)$('eqW').innerHTML=eqRopa();"+s[j:]
r("function eqLay(){const q=","function eqLay(){if(eqOn()){EQN.lay((a,d,z)=>{geA=a;geD=d;geK=z});return}const q=")
r("if(g!=='ropa'){geI=EQ[g].i;cfg.club=geI}geN=0;","if(g!=='ropa'){geI=eqOn()?EQN.ve(g,i):EQ[g].i;cfg.club=geI}geN=0;")
r("function eqStage(p,l){const c=club(),","function eqStage(p,l){if(eqOn())EQN.gira(clock);const c=club(),")
r("function eqOpen(){body.add('gear');fP.ok=0;eqShow('wood',0);eqCam(1)}","function eqOpen(){body.add('gear');fP.ok=0;if(eqOn())EQN.abre();else eqShow('wood',0);eqCam(1)}")
r("function eqClose(){GE=0;","function eqClose(){if(eqOn())EQN.cierra();GE=0;")
# fitting: cada golpe del rango y del putting green, y salir al menú
r("function verdict(){\n if(res.told)return;","function verdict(){\n if(res.told)return;if(eqOn()&&EQN.fit())setTimeout(EQN.golpe,60,res,b);")
r("function menu(){auFin(1);","function menu(){if(eqOn())EQN.fitFuera();auFin(1);")
# encendido
i=s.index("let eqEst=0;function eqPon()");j=s.index("\nfunction eqRe()",i)
s=s[:i]+"""function eqPon(){const on=pru('eq');if(on&&!window.EQN){if(eqPon.p)return;eqPon.p=1;const pide=(f,ok)=>{const q=document.createElement('script');q.src='equipo/'+f+'.js?v=3';q.onload=ok;q.onerror=()=>{q.remove();setTimeout(()=>pide(f,ok),4000)};document.head.append(q)};
 pide('nuevo',()=>pide('pantalla',()=>{EQNinit({T,V,Golf,MOD,CLUBS,MC,steel,paint,tex,part,hull,between,PIV,D0,REST,FAM,cfg,LX,pru,ZC,ZH,$,num,D,U,save,tock,tone,wipe,box,unbox,toast,note,enter,setClub,eqShow,eqClose,eqOpen,eqLay,eqRopa,re:eqRe,club,stage,head,menu,on:()=>on(),clock:()=>clock,GE:()=>GE,geI:()=>geI,zone:()=>zone,S,shaftT:()=>shaftT,listo:eqPon});eqPon()}));return}
 if(window.EQN&&on!==EQN.on()){if(on){if(!EQN.listo())return;EQN.pon()}else EQN.quita();eqRe()}}"""+s[j:]
r("function eqRe(){for(const q in famN)if(q!=='ch')delete famN[q];setN='';if(GE)eqShow(GE,geI);else{","function eqRe(){for(const q in famN)if(q!=='ch')delete famN[q];setN='';if(!CLUBS[cfg.club])cfg.club=S.ph==='menu'?9:4;if(GE){if(eqOn())EQN.abre();else eqShow(GE)}else{")
r("['eq','Equipo por marcas','RING (fácil), FingerMade (medio) y Feetleist (pro), con modelos y balance nuevos. Se eligen en Equipo.']","['eq','Equipo nuevo','RING (fácil), FingerMade (medio) y Feetleist (pro), bolsa de hasta 14 palos y fitting. Está todo en Equipo.']")
open(p,'w',encoding='utf-8').write(s);print('ok')
