/* La bolsa en 3D de la pestaña Bolsa: van dentro los palos que llevas, gira con el dedo y el elegido sale hacia arriba. La llama pantalla.js con EQNbolsa(k,E) */
window.EQNbolsa=(k,E)=>{
const {T,V,MOD,CLUBS,cfg,part,hull,tex,stage}=k,Q=E.Q,B=new T.Group(),G=new T.Group(),cl=new Map(),Y=V(0,1,0);B.visible=false;B.add(G);stage.parent.add(B);
/* ---------- La bolsa. Medidas en metros; y = 0 en la boca ---------- */
const RX=.142,RZ=.118,rosa='#ff5a3c',osc='#c93f27',cre='#fffdf6',sol='#ffc93c',ink='#16324a';
/* la boca va inclinada: por delante queda más baja */
const incl=(g,f)=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i),q=f(y);p.setY(i,y-p.getZ(i)*.30*q)}g.computeVertexNormals();return g},oval=g=>(g.scale(RX,1,RZ),g);
{const al=.86,cu=oval(new T.CylinderGeometry(1,.84,al,44,8,true));cu.translate(0,-al/2-.05,0);incl(cu,y=>Math.max(0,1+(y+.05)/.35));
 const t=tex(1024,1024,(x,w,h)=>{x.fillStyle=rosa;x.fillRect(0,0,w,h);const c=(a,b,f)=>{x.fillStyle=f;x.fillRect(w*a,0,w*(b-a),h)};
  /* u = 0 atrás, .5 delante */
  c(.335,.665,cre);for(const u of[.335,.665]){x.fillStyle=ink;x.fillRect(w*u-5,0,10,h);x.fillStyle=sol;x.fillRect(w*u+(u<.5?-34:10),0,24,h)}
  x.save();x.translate(w*.5,h*.175);x.scale(.66,1);x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.font='122px "Lilita One",sans-serif';x.rotate(-.05);x.lineWidth=34;x.strokeStyle=ink;x.strokeText('Golfinger',0,8);x.fillStyle=sol;x.fillText('Golfinger',0,0);x.restore();
  x.fillStyle='#00000014';x.fillRect(0,0,w,26)});
 t.wrapS=T.RepeatWrapping;t.offset.x=.5;const m=new T.MeshLambertMaterial({map:t,emissive:'#ffffff',emissiveMap:t,emissiveIntensity:.42}),b=new T.Mesh(cu,m);b.add(new T.Mesh(cu,hull(.0050)));G.add(b);
 /* aro acolchado y boca */
 const aro=(y,r,f,c)=>{const g=new T.TorusGeometry(1,r,14,56);g.rotateX(Math.PI/2);const p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),q=Math.hypot(p.getX(i),p.getZ(i))-1;p.setXYZ(i,Math.cos(a)*(RX*f+q),p.getY(i)+y,Math.sin(a)*(RZ*f+q))}n.needsUpdate=true;return part(incl(g,()=>1),c,G,.0042)};
 aro(-.052,.016,1.0,ink);aro(-.012,.021,1.02,sol);
 const cu2=oval(new T.CylinderGeometry(1.005,1.0,.045,44,1,true));cu2.translate(0,-.032,0);part(incl(cu2,()=>1),cre,G,0);
 const fo=new T.CircleGeometry(1,44);fo.rotateX(-Math.PI/2);oval(fo);fo.translate(0,-.040,0);const f=new T.Mesh(incl(fo,()=>1),new T.MeshBasicMaterial({color:'#0f2334'}));G.add(f);
 /* separadores */
 const tabique=(w,d,x,z)=>{const g=new T.BoxGeometry(w,.030,d);g.translate(x,-.022,z);part(incl(g,()=>1),'#2f4f6b',G,0)};tabique(RX*1.86,.009,0,-.030);tabique(RX*1.80,.009,0,.030);tabique(.009,RZ*1.8,-.045,0);tabique(.009,RZ*1.8,.045,0);
 /* bolsillo, asa y toalla */
 const caja=(w,h,d,r)=>{const s=new T.Shape(),x=w/2,y=h/2;s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.quadraticCurveTo(x,-y,x,-y+r);s.lineTo(x,y-r);s.quadraticCurveTo(x,y,x-r,y);s.lineTo(-x+r,y);s.quadraticCurveTo(-x,y,-x,y-r);s.lineTo(-x,-y+r);s.quadraticCurveTo(-x,-y,-x+r,-y);return new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelThickness:.012,bevelSize:.012,bevelSegments:4,curveSegments:8})};
 const bo=part(caja(.150,.250,.030,.034),rosa,G,.0050);bo.position.set(0,-.560,RZ*.78);const cr=part(caja(.116,.010,.004,.004),sol,G,0);cr.position.set(0,-.462,RZ*.78+.043);
 for(const s of[-1,1]){const l=part(caja(.110,.330,.018,.034),osc,G,.0050);l.rotation.y=s*Math.PI/2;l.position.set(s*RX*.86,-.500,0)}
 const as=new T.TorusGeometry(.052,.0095,10,26,Math.PI);const a=part(as,ink,G,0);a.position.set(0,-.115,-RZ*.98);a.rotation.set(0,Math.PI/2,-Math.PI/2);
 const to=part(caja(.085,.200,.004,.012),cre,G,.0042);to.rotation.y=Math.PI/2-.35;to.position.set(RX*1.06,-.225,.035);const ra=part(caja(.086,.022,.005,.004),rosa,G,0);ra.rotation.y=Math.PI/2-.35;ra.position.set(RX*1.062,-.285,.035);
 /* patas */
 for(const s of[-1,1]){const p=part(new T.CylinderGeometry(.0085,.0085,1,10),ink,G,0);k.between(p,V(s*.075,-.085,-RZ*.9),V(s*.300,-.88,-.44));const q=part(new T.SphereGeometry(.020,14,10),sol,G,.0042);q.position.set(s*.302,-.885,-.442)}}
/* ---------- Los palos ---------- */
const cil=new T.CylinderGeometry(1,1,1,12,1,true),hS=hull(.0022),hSel=hull(.0062);hSel.uniforms.c.value.set(sol);/* un poco más atrás, para que solo asome por el borde */hSel.vertexShader='uniform float t;void main(){vec4 m=modelViewMatrix*vec4(position+normal*t,1.);m.xyz*=1.018;gl_Position=projectionMatrix*m;}';const hSh=hull(.0040);hSh.uniforms.c.value.set(sol);
const ALT={DR:.258,'3W':.240,'5W':.230,'7W':.222,HY:.212,'4H':.204,PT:.172},FILA=id=>{const g=Q[id].gr;return g==='m'||g==='h'?0:g==='p'||g==='i'?1:2};
/* tres filas: maderas e híbridos detrás, hierros en medio y wedges delante. Si una se queda muy llena, pasa palos a la de al lado */
function sitios(l){const F=[[],[],[]];for(const id of l)F[FILA(id)].push(id);while(F[1].length>5&&F[2].length<5)F[2].unshift(F[1].filter(i=>i!=='PT').pop())&&F[1].splice(F[1].indexOf(F[2][0]),1);while(F[0].length>5&&F[1].length<6)F[1].unshift(F[0].pop());
 const o={};F.forEach((f,r)=>f.forEach((id,i)=>{const u=f.length>1?i/(f.length-1)*2-1:0,z=[-.066,0,.062][r],w=[.092,.108,.090][r];o[id]={x:u*w,z:z-Math.abs(u)*(r===2?.016:0),u,r,h:ALT[id]??(Q[id].kind==='wedge'?.100-.010*Math.abs(u):.168-.026*(1-Math.abs(u)))}}));return o}
function mete(id,s,nuevo){E.asegura(id);const M=MOD[id],g=new T.Group(),c=new T.Group(),h=M.g.clone();h.visible=true;
 const q=new T.Quaternion().setFromUnitVectors(M.ax,V(0,-1,0)),t=V(1,0,0).applyQuaternion(q);h.quaternion.copy(q);h.position.copy(M.neck).applyQuaternion(q).negate();
 const gi=new T.Group();gi.add(h);c.add(gi);const v=new T.Mesh(cil,k.shaftT()[M.sh]),ol=new T.Mesh(cil,hS);v.scale.set(.0062,1,.0062);v.add(ol);c.add(v);g.add(c);G.add(g);
 const cj=new T.Box3().setFromObject(gi),cas=[];h.traverse(m=>{if(m.isMesh&&m.material.side===T.BackSide&&m.material.uniforms)cas.push([m,m.material])});
 const o={id,mo:E.modelo(id),g,c,gi,v,ol,cas,cj:[cj.getCenter(V(0,0,0)),cj.max.y],ta:Math.atan2(t.x,t.z),y:nuevo?.55:0,vy:0,sel:-1,fuera:0};cl.set(id,o);pone(o,s);return o}
function pone(o,s){o.s=s;/* la punta, hacia fuera */const a=Math.atan2(s.x*1.5,s.z+(s.r===0?.02:s.r===1?.012:.05)*(s.z<-.03?-1:1));o.gi.rotation.y=a-o.ta;o.g.position.set(s.x,-.030-s.z*.30,s.z);o.rx=(s.r-1)*.10+.02;o.rz=-s.u*[.13,.21,.20][s.r];const L=s.h+.10;o.L=L;o.v.scale.y=L+.25;o.v.position.y=-(L+.25)/2}
let clave='',sel=null,yaw=0,vy=0,meta=0,libre=0,dr=null,t0=0,lib=0;
function pon(l){const key=l.map(i=>i+E.modelo(i)).join();if(key===clave)return;const ini=!clave;clave=key;const S=sitios(l);for(const o of cl.values())if(!S[o.id]||o.mo!==E.modelo(o.id)){if(S[o.id]){G.remove(o.g);cl.delete(o.id)}else o.fuera=1}for(const id of l){const o=cl.get(id);if(o){o.fuera=0;pone(o,S[id])}else mete(id,S[id],!ini)}}
function elige(id){sel=id;const o=cl.get(id);if(o&&!o.fuera){libre=0;const s=o.s;meta=s.r?-Math.atan2(s.x,s.z+.15)*1.05:s.x*2;meta+=Math.round((yaw-meta)/6.2832)*6.2832}}
/* cada imagen: muelles de giro y de altura, y el borde amarillo del elegido */
function mueve(t){const dt=Math.min(.05,Math.max(0,t-t0));t0=t;if(!dr){if(!libre){const a=(meta+Math.sin(t*.8)*.10-yaw)*42-vy*9.5;vy+=a*dt;yaw+=vy*dt}else{yaw+=vy*dt;vy*=Math.exp(-2.4*dt)}}G.rotation.y=yaw;
 for(const o of cl.values()){const s=o.id===sel&&!o.fuera,m=o.fuera?.95:s?o.s.r?.085:.050:0,mx=o.s.r?.085:.050;o.vy+=((m-o.y)*120-o.vy*15)*dt;o.y+=o.vy*dt;if(o.fuera&&o.y>.75){G.remove(o.g);cl.delete(o.id);continue}o.c.position.y=o.s.h+o.y;const f=o.fuera?0:Math.max(0,Math.min(1,o.y/mx)),e=1+f*.10;o.gi.scale.setScalar(e);o.g.rotation.set(o.rx*(1-.6*f),0,o.rz*(1-.85*f)); /* el elegido se endereza */
  if(o.sel!==s){o.sel=s;for(const[q,a]of o.cas)q.material=s?hSel:a;o.ol.material=s?hSh:hS}}}
const cab=V(0,0,0);
/* punto por encima de la cabeza, para el cartel; y el palo más cercano a un toque */
const punto=(o,y,c)=>{const q=o.cj[0];cab.set(q.x,y,q.z);o.gi.updateWorldMatrix(true,false);return cab.applyMatrix4(o.gi.matrixWorld).project(c)};
function cartel(c){const o=cl.get(sel);if(!o||o.fuera)return null;const a=punto(o,o.cj[1]+.016,c);return[(a.x+1)/2*innerWidth,(1-a.y)/2*innerHeight]}
function toca(x,y,c){let r=null,d=46;for(const o of cl.values())if(!o.fuera){const a=punto(o,o.cj[0].y,c),q=Math.hypot((a.x+1)/2*innerWidth-x,(1-a.y)/2*innerHeight-y);if(q<d){d=q;r=o.id}}return r}
return{B,G,pon,elige,mueve,cartel,toca,ve:v=>{B.visible=v},coge:x=>{dr={x,t:performance.now()};vy=0;libre=1},lleva:x=>{if(!dr)return;const n=performance.now(),d=(x-dr.x)*.011;yaw+=d;vy=.6*vy+.4*d/Math.max(.008,(n-dr.t)/1000);dr={x,t:n}},suelta:()=>{if(dr&&performance.now()-dr.t>90)vy=0;dr=null}}};
