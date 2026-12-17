# v1.9b: estado de las partidas más claro y pinos grandes en Pedreña
s=open('index.html',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
# --- cruces: cuenta con quien ya ha jugado el hoyo y avisa si falta alguien
r("function duel(m,A,B){const L=mLen(m);let d=0,n=0,fin=0;if(!A.length||!B.length)return{d,n,fin,no:1};for(let i=0;i<L;i++){const a=bestB(A,i),b=bestB(B,i);if(a===null||b===null)break;d+=Math.sign(b-a);n++;if(Math.abs(d)>L-n){fin=1;break}}if(n===L)fin=1;return{d,n,fin,left:L-n}}",
  "function duel(m,A,B){const L=mLen(m);let d=0,n=0,fin=0,pv=0;if(!A.length||!B.length)return{d,n,fin,no:1};const bb=(E,i)=>{const v=E.filter(e=>e.sc.length>i).map(e=>e.sc[i]);return v.length?Math.min(...v):null};for(let i=0;i<L;i++){const a=bb(A,i),b=bb(B,i);if(a===null||b===null)break;if([...A,...B].some(e=>e.sc.length<=i))pv=1;d+=Math.sign(b-a);n++;if(Math.abs(d)>L-n){fin=1;break}}if(n===L)fin=1;const miss=[...A,...B].filter(e=>e.total==null&&e.sc.length<Math.max(n,1));return{d,n,fin:fin&&!pv,left:L-n,pv,miss}}")
r("function duelT(m,A,B){const q=duel(m,A,B);if(q.no)return'Falta rival';if(!q.n)return[...A,...B].some(e=>e.sc.length)?'Esperando a los demás':'Sin empezar';",
  "function duelT(m,A,B){const q=duel(m,A,B);if(q.no)return'Falta rival';const fl=q.miss.length?' · falta '+q.miss.map(whoN).join(' y '):'';if(!q.n){const P=[...A,...B].filter(e=>e.sc.length);return P.length?'Esperando a '+[...A,...B].filter(e=>!e.sc.length).map(whoN).join(' y '):'Sin empezar'}if(q.pv&&Math.abs(q.d)>q.left)return`${sideN(q.d>0?A:B)}, ${Math.abs(q.d)} arriba tras ${q.n}${fl}`;")
r("return(q.d?`${w}, ${k} arriba`:'Empatados')+' tras '+q.n}","return(q.d?`${w}, ${k} arriba`:'Empatados')+' tras '+q.n+fl}")
r("function ryderP(m){let a=0,b=0;for(const[A,B]of crosses(m)){const q=duel(m,A,B);if(q.no||!q.n)continue;","function ryderP(m){let a=0,b=0;for(const[A,B]of crosses(m)){const q=duel(m,A,B);if(q.no||!q.fin)continue;")
# provisional en la Ryder
r("""<span>${X.every(x=>{const q=duel(m,...x);return q.no||q.fin})?'Final':'Puntos'}</span>""","""<span>${X.every(x=>{const q=duel(m,...x);return q.no||q.fin})?'Final':'Puntos ganados'}</span>""")
# progreso de cada jugador en los equipos
r("""${e.total!=null?'':e.sc.length?`<small>lleva ${e.sc.length}</small>`:''}</span>`).join('');""","""${e.total!=null?'<small class=\"pg ok\">✓ acabó</small>':e.sc.length?`<small class=\"pg\">${e.sc.length} de ${mLen(m)}</small>`:'<small class=\"pg no\">sin empezar</small>'}</span>`).join('');""")
# cabecera: barras con nombre y estado de la partida
r("""return`<div class="mc"><div class="mh"><b>${mName(m)}</b>${dot(m.tee)}<small>""","""const E_=m.entries,st=E_.length>1&&E_.every(e=>e.total!=null)?['Terminada','fn']:E_.some(e=>started(e))?['En juego','on']:['Sin empezar','no'],tt=me&&!fin&&E_.length?['Te toca','me']:st;return`<div class="mc"><div class="mh"><b>${mName(m)}</b><span class="stc ${tt[1]}">${tt[0]}</span><small>""")
r("${ago(m.at)}</small></div>${m.group&&(tm","${ago(m.at)}</small></div><p class=\"tb\">${dot(m.tee)} Barras ${m.tee}</p>${m.group&&(tm")
r(".mh small{font-size:14px;margin-left:auto}",".mh small{font-size:14px;margin-left:auto}.stc{font-size:12px;font-weight:900;padding:1px 8px;border-radius:9px;border:2px solid var(--ink);white-space:nowrap}.stc.on{background:var(--sun)}.stc.fn{background:#8fe06a}.stc.no{background:#fffdf6}.stc.me{background:var(--hot);color:#fff}.tb{margin:2px 0 0;font-size:13px;font-weight:700;display:flex;align-items:center;gap:6px;opacity:.8}.tm .pg{font-size:11px;font-weight:800;opacity:.75;margin-left:auto}.tm .pg.ok{color:#2f8f4a;opacity:1}.tm .pg.no{opacity:.5}")
# --- Pedreña: pinos piñoneros grandes de copa plana y frondosas
a="{const n=tr.length,a=new T.InstancedMesh(new T.CylinderGeometry(.3,.45,2.6,6),toon('#8a5a3c'),n)"
r(a,"""if(eP){const n=tr.length,tk=new T.InstancedMesh(new T.CylinderGeometry(.3,.5,1,7),toon('#6b4630'),n),cr=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),toon('#ffffff'),n*3),cs=['#2f5a33','#36633a','#2b5230','#3d6b3e','#284d2e','#41673a'].map(c=>new T.Color(c));
  tr.forEach(([X,F,q,w],i)=>{const R=w?q*1.15+.8:q*3.2,y=at(X,F),pine=rnd()<.68,c=cs[rnd()*6|0],H=pine?7+R*1.45:3.5+R*.95,t=pine?.5+R*.07:.45+R*.08;O.rotation.set(0,rnd()*6,0);O.position.set(X,y+H/2-.3,-F);O.scale.set(t,H,t);O.updateMatrix();tk.setMatrixAt(i,O.matrix);
   (pine?[[0,0,1,.34],[.5,-.14,.6,.28],[.42,-.2,.55,.26]]:[[0,0,1,.82],[.42,.32,.62,.6],[.38,.18,.6,.55]]).forEach(([dx,dy,sz,hh],j)=>{const a2=rnd()*6.28;O.position.set(X+Math.cos(a2)*dx*R,y+H+dy*R+(pine?.12:.35)*R,-F+Math.sin(a2)*dx*R);O.scale.set(R*sz,R*hh,R*sz);O.updateMatrix();cr.setMatrixAt(i*3+j,O.matrix);cr.setColorAt(i*3+j,j?c.clone().lerp(new T.Color('#8fae5a'),.13):c)})});
  tk.frustumCulled=cr.frustumCulled=false;root.add(tk,cr)}else"""+a)
r("else for(const[X,F,q]of d.tr)tr.push([X,F,eP?clamp(q/2.5,.6,3.6):clamp(q/2.3,.5,1.7)]);","else for(const[X,F,q]of d.tr)tr.push(eP?[X,F,q,1]:[X,F,clamp(q/2.3,.5,1.7)]);")
open('index.html','w',encoding='utf8').write(s);print('ok')
