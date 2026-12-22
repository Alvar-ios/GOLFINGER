/* ---------- Valderrama: árboles por especie, matorral en flor, agua viva, casas ----------
   Cada planta es una sola geometría con colores por vértice. Se agrupan en celdas de 90 m: solo se dibuja lo que se ve,
   con más detalle cerca de la cámara. */
const VG={},vMat=toon('#ffffff',{vertexColors:true}),vMatD=toon('#ffffff',{vertexColors:true,side:T.DoubleSide});
const VB=(()=>{const C=c=>new T.Color(c),h3=(x,y,z)=>{const s=Math.sin(x*12.9+y*78.2+z*37.7)*43758.5;return s-Math.floor(s)};
 /* junta piezas: [geometría, color de abajo, color de arriba, [x,y,z], [sx,sy,sz], [rx,ry,rz], bulto] */
 const J=L=>{const P=[],N=[],K=[],m=new T.Matrix4(),q=new T.Quaternion(),nm=new T.Matrix3(),v=new T.Vector3(),n=new T.Vector3(),k=new T.Color();
  for(const[g0,c0,c1,t=[0,0,0],s=[1,1,1],r=[0,0,0],lump=0,snow=0]of L){const g=g0.index?g0.toNonIndexed():g0,p=g.attributes.position,o=g.attributes.normal,a=C(c0),b=C(c1||c0);let y0=1e9,y1=-1e9;for(let i=0;i<p.count;i++){y0=Math.min(y0,p.getY(i));y1=Math.max(y1,p.getY(i))}
   m.compose(new T.Vector3(...t),q.setFromEuler(new T.Euler(...r)),new T.Vector3(...s));nm.getNormalMatrix(m);
   for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);n.fromBufferAttribute(o,i);const h=(v.y-y0)/(y1-y0||1);if(lump){const w=1+lump*(h3(Math.round(v.x*9),Math.round(v.y*9),Math.round(v.z*9)+t[0]*3)-.5);v.multiplyScalar(w)}
    v.applyMatrix4(m);n.applyMatrix3(nm).normalize();P.push(v.x,v.y,v.z);N.push(n.x,n.y,n.z);k.copy(a).lerp(b,h);if(XM&&snow&&n.y>.45)k.set('#f3f7fb');K.push(k.r,k.g,k.b)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(K,3));return g};
 const I1=new T.IcosahedronGeometry(1,1),I0=new T.IcosahedronGeometry(1,1),oc=new T.OctahedronGeometry(1),pt=new T.ConeGeometry(1,.42,6,1,true),upY=new T.Vector3(0,1,0),cy=(a,b,h,n=6)=>new T.CylinderGeometry(a,b,h,n).translate(0,h/2,0);
 /* copa hecha de bultos */
 const crown=(L,c0,c1,lp=.16)=>L.map(([x,y,z,a,b,c])=>[I1,c0,c1,[x,y,z],[a,b,c],[0,x*4+z*3,0],lp,1]);
 /* flores repartidas por la mitad de arriba de una mata */
 const bloom=(n,R,H,y,cs,s,lo=-.1,ce)=>{const o=[];for(let i=0;i<n;i++){const a=i*2.4,u=lo+(1-lo)*((i+.5)/n),q=Math.sqrt(Math.max(0,1-u*u));{const e=new T.Euler().setFromQuaternion(new T.Quaternion().setFromUnitVectors(upY,new T.Vector3(Math.cos(a)*q,u*.8+.25,Math.sin(a)*q).normalize())),k=cs[i%cs.length],z=s*(.85+.3*h3(i,u,a));o.push([pt,k,ce||k,[Math.cos(a)*q*R,y+u*H,Math.sin(a)*q*R],[z,z,z],[e.x,e.y,e.z]])}}return o};
 /* hoja larga doblada (palmera, agapanto, junco): tira de dos caras */
 const blade=(l,w,up,dr,c0,c1,az,y0=0,r0=0,n=3)=>{const p=[],no=[];const pt=t=>[r0+l*t,y0+up*Math.sin(t*1.9)-dr*t*t],wd=t=>w*(1-t*.92)*Math.min(1,.35+t*4);for(let i=0;i<n;i++){const a=pt(i/n),b=pt((i+1)/n),u=wd(i/n),v=wd((i+1)/n);p.push(a[0],a[1],-u,a[0],a[1],u,b[0],b[1],v,a[0],a[1],-u,b[0],b[1],v,b[0],b[1],-v);for(let j=0;j<6;j++)no.push(0,1,0)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(no,3));return[g,c0,c1,[0,0,0],[1,1,1],[0,az,0]]};
 const cork='#84452b',bark='#8d8274',up_=(x,z,a,h,r=.05,c=bark)=>[cy(r*.7,r,h,5),c,c,[x,a,z],[1,1,1],[z*1.3,0,-x*1.3]];
 const T_=[
  /* alcornoque: tronco descorchado, ramas grises y copa ancha y aplastada */
  [J([[cy(.105,.15,.62,7),cork,'#a9603a',[0,0,0]],[cy(.10,.112,.16,7),'#6f665b','#8d8274',[0,.58,0]],up_(.30,.10,.62,.62,.075),up_(-.32,.05,.60,.60,.07),up_(.02,-.34,.62,.55,.06),...crown([[.02,1.36,0,.74,.44,.72],[.52,1.18,.16,.50,.33,.46],[-.50,1.22,.14,.52,.35,.50],[.04,1.22,-.52,.50,.34,.46],[-.10,1.62,.06,.46,.27,.44]],'#38592f','#7fa553')]),
   J([[cy(.10,.14,.9,5),cork,bark],...crown([[0,1.30,0,.92,.50,.90],[.16,1.55,.1,.56,.34,.54]],'#38592f','#7fa553')])],
  /* acebuche: tronco retorcido y copa plateada */
  [J([[cy(.09,.17,.42,6),'#6d6459','#877c6e',[0,0,0],[1,1,1],[0,0,.16]],up_(.24,.05,.38,.55,.07,'#7d7367'),up_(-.24,-.04,.36,.5,.065,'#7d7367'),...crown([[.36,1.02,.06,.52,.42,.50],[-.34,.98,-.08,.54,.44,.52],[.0,1.24,.10,.50,.38,.48],[.02,.96,-.38,.40,.33,.36]],'#6f8468','#b7c4a0',.22)]),
   J([[cy(.09,.16,.6,5),'#6d6459'],...crown([[0,1.02,0,.82,.55,.80]],'#6f8468','#b7c4a0',.22)])],
  /* quejigo: más alto y de un verde claro */
  [J([[cy(.08,.13,.85,6),'#75685a','#8c7d6b'],up_(.22,.1,.75,.5,.055),up_(-.2,-.1,.78,.5,.05),...crown([[0,1.38,0,.70,.60,.70],[.42,1.18,.18,.44,.38,.42],[-.40,1.24,-.12,.46,.42,.44],[.05,1.82,.02,.44,.38,.42]],'#51803a','#9fc053')]),
   J([[cy(.08,.13,1,5),'#75685a'],...crown([[0,1.42,0,.80,.72,.78]],'#51803a','#9fc053')])],
  /* pino piñonero: sombrilla */
  [J([[cy(.075,.13,1.75,6),'#7a4630','#a8633f',[0,0,0],[1,1,1],[0,0,.05]],up_(.3,.1,1.45,.6,.05,'#9a5a3c'),up_(-.3,-.05,1.45,.6,.05,'#9a5a3c'),up_(0,.3,1.5,.5,.045,'#9a5a3c'),...crown([[0,2.10,0,.86,.30,.84],[.46,1.98,.20,.50,.24,.48],[-.44,2.0,-.16,.52,.25,.50],[.04,2.28,.04,.55,.22,.52]],'#2c6238','#66a548')]),
   J([[cy(.075,.13,1.9,5),'#8a5236'],...crown([[0,2.08,0,.98,.36,.96]],'#2c6238','#66a548')])],
  /* higuera */
  [J([[cy(.10,.16,.35,6),'#a89f90'],up_(.3,.1,.25,.5,.07,'#a89f90'),up_(-.3,0,.25,.5,.07,'#a89f90'),...crown([[.0,.88,0,.82,.52,.80],[.46,.66,.2,.48,.38,.46],[-.46,.68,-.15,.50,.40,.48]],'#3f8a34','#93cf55',.26)]),J([[cy(.1,.16,.5,5),'#a89f90'],...crown([[0,.82,0,.95,.6,.92]],'#3f8a34','#93cf55',.26)])],
  /* ciprés */
  [J([[cy(.12,.16,.5,5),'#6b4a34'],[new T.ConeGeometry(.62,5.6,8,5).translate(0,3.2,0),'#234d33','#4c8450',[0,0,0],[1,1,1],[0,0,0],.05,1],[new T.SphereGeometry(.60,8,6),'#234d33','#2f5e3d',[0,1.0,0],[1,1.1,1]]]),J([[new T.ConeGeometry(.66,6,6).translate(0,3.1,0),'#234d33','#4c8450',[0,0,0],[1,1,1],[0,0,0],0,1]])],
  /* palmera */
  [J([...[0,1,2,3,4,5].map(i=>[cy(.085-.004*i,.105-.004*i,.5,7),'#7d5f45','#b08d67',[.02*i*i*.35,i*.48,0]]),...[...Array(11)].map((_,i)=>blade(1.25+.1*(i%3),.17,.42-.10*(i%3),.95+.25*(i%2),'#3f8a3c','#8fce56',i*.571,2.86,.18,4)),[I0,'#c98a3a','#e8b04e',[.2,2.78,0],[.17,.15,.17]]]),J([[cy(.07,.1,2.9,5),'#97775a'],...[...Array(7)].map((_,i)=>blade(1.3,.2,.35,1.1,'#3f8a3c','#8fce56',i*.9,2.86,.18,3))])],
  /* jacaranda en flor */
  [J([[cy(.07,.11,.9,6),'#6f5f55','#8b786a'],up_(.28,.1,.8,.6,.055),up_(-.26,-.12,.8,.6,.05),...crown([[0,1.52,0,.66,.42,.66],[.46,1.32,.16,.46,.32,.44],[-.44,1.36,-.12,.48,.34,.46],[.04,1.78,.05,.42,.28,.40]],'#7b5fc4','#c3a6f2',.24)]),J([[cy(.07,.11,1,5),'#7a695d'],...crown([[0,1.45,0,.86,.52,.84]],'#7b5fc4','#c3a6f2',.24)])],
  /* morera */
  [J([[cy(.10,.15,.75,6),'#7b6a55','#93805f'],...crown([[0,1.18,0,.74,.62,.74],[.42,1.0,.2,.46,.42,.44],[-.4,1.02,-.2,.46,.42,.44]],'#4c9336','#a5d75a')]),J([[cy(.1,.15,.8,5),'#7b6a55'],...crown([[0,1.14,0,.86,.68,.86]],'#4c9336','#a5d75a')])]];
 const B_=[
  /* lentisco */ J([[I1,'#35592c','#6f9a48',[0,.42,0],[.95,.62,.92],[0,0,0],.2,1],[I1,'#35592c','#79a24d',[.42,.34,.3],[.55,.42,.52],[0,1,0],.2,1],...bloom(9,.95,.62,.45,['#c8352f'],.06,-.1)]),
  /* jara: flor blanca de papel */ J([[I1,'#55743f','#8fae5c',[0,.42,0],[.82,.55,.80],[0,0,0],.26,1],[I1,'#55743f','#97b663',[.5,.32,.3],[.46,.40,.46],[0,1,0],.26,1],...bloom(20,.95,.64,.44,['#ffffff','#fff3ee'],.17,-.1,'#ffc21f')]),
  /* retama */ J([[I1,'#6f8f2c','#f2cf2a',[0,.52,0],[.70,.62,.68],[0,0,0],.34,1],[I1,'#6f8f2c','#ffdc33',[.42,.40,.26],[.46,.44,.44],[0,1,0],.34,1],[I1,'#6f8f2c','#ffe45a',[-.36,.58,-.24],[.44,.50,.42],[0,2,0],.34,1],...bloom(18,.80,.72,.55,['#ffd91f','#ffe95c','#ffc814'],.15,-.45)]),
  /* lavanda */ J([[I1,'#6d8a63','#9cb487',[0,.25,0],[.8,.36,.8],[0,0,0],.2,1],...[...Array(13)].map((_,i)=>{const a=i*2.4,q=.68*Math.sqrt(i/13);return[new T.ConeGeometry(.075,.55,4),'#6a4bb8','#a98af0',[Math.cos(a)*q,.74-.18*q,Math.sin(a)*q],[1,1,1],[Math.sin(a)*q*.7,0,-Math.cos(a)*q*.7]]})]),
  /* adelfa */ J([[I1,'#37702f','#6fa648',[0,.60,0],[.74,.66,.70],[0,0,0],.3,1],[I1,'#37702f','#7ab04e',[.48,.42,.28],[.48,.44,.46],[0,1,0],.3,1],[I1,'#37702f','#7ab04e',[-.44,.5,-.22],[.46,.5,.44],[0,2,0],.3,1],...bloom(26,.82,.74,.62,['#ff5f9f','#ff8fbd','#ffc4da'],.16,-.1,'#f0367c'),...bloom(8,.5,.46,.44,['#ff5f9f','#ff8fbd'],.15,0,'#f0367c').map(q=>{q[3]=[q[3][0]+.48,q[3][1],q[3][2]+.28];return q}),...bloom(8,.48,.52,.52,['#ff6fa8','#ffc4da'],.15,0,'#f0367c').map(q=>{q[3]=[q[3][0]-.44,q[3][1],q[3][2]-.22];return q})]),
  /* buganvilla */ J([[I1,'#b41f7c','#ff4fb0',[0,.55,0],[.9,.66,.86],[0,0,0],.3,1],[I1,'#c2267f','#ff6abf',[.5,.36,.25],[.5,.42,.48],[0,1,0],.3,1],[I1,'#4a7d38','#7aa84c',[-.3,.2,-.2],[.75,.3,.7]]]),
  /* camelia */ J([[I1,'#1f5a30','#3f8a42',[0,.66,0],[.76,.76,.76],[0,0,0],.2,1],[I1,'#1f5a30','#48934a',[.1,1.15,.0],[.5,.45,.5],[0,1,0],.2,1],...bloom(24,.80,.98,.74,['#e8283f','#ff7f9c','#ffffff','#e8283f','#ff5577'],.17,-.5)]),
  /* agapanto */ J([...[...Array(8)].map((_,i)=>blade(.8,.07,.42,.55,'#3f8a3c','#86c456',i*.785+.2,0,.04,3)),...[0,1,2,3].map(i=>{const a=i*1.6+.4,x=Math.cos(a)*.3,z=Math.sin(a)*.3;return[cy(.018,.02,1.0,4),'#5fa045','#7dbb55',[x,0,z]]}),...[0,1,2,3].map(i=>{const a=i*1.6+.4,x=Math.cos(a)*.3,z=Math.sin(a)*.3;return[I1,'#3d58d0','#8fa6ff',[x,1.08,z],[.2,.17,.2],[0,0,0],.4]})]),
  /* junco */ J([...[...Array(9)].map((_,i)=>blade(.42+.12*(i%3),.045,1.5+.3*(i%2),.35,'#4d8a3f','#a9cf62',i*.7,0,.05,3)),...[0,1,2].map(i=>[cy(.012,.016,1.5,4),'#7c9a4a','#9ab65a',[.12*Math.cos(i*2.1),0,.12*Math.sin(i*2.1)]]),...[0,1,2].map(i=>[cy(.045,.045,.3,5),'#6b3f22','#8a5630',[.12*Math.cos(i*2.1),1.35,.12*Math.sin(i*2.1)]])]),
  /* romero */ J([[I1,'#4f7350','#8aa978',[0,.4,0],[.85,.55,.85],[0,0,0],.34,1],...bloom(18,.90,.60,.42,['#7f9dff','#b9ccff'],.10)])];
 /* corros de flores silvestres: cinco cabezuelas mirando al cielo */
 const fl=J([[0,.30,0,.10],[.22,.24,.1,.085],[-.18,.27,.14,.09],[.06,.22,-.22,.08],[-.2,.21,-.16,.075],[.2,.33,-.12,.08]].map(([x,y,z,s],i)=>[new T.ConeGeometry(1,.55,6),'#ffffff','#e9e9e9',[x,y,z],[s,-s,s],[.3*Math.sin(i*2),0,.3*Math.cos(i*2)]]));
 const ey=J([[0,.325,0,.035],[.22,.262,.1,.03],[-.18,.293,.14,.03],[.06,.24,-.22,.028],[-.2,.228,-.16,.027],[.2,.35,-.12,.028]].map(([x,y,z,s])=>[oc,'#ffffff','#ffffff',[x,y,z],[s,s*.7,s]]));
 return{T:T_,B:B_,fl,ey,J,I1,oc,cy,blade}});
function vaDeco(d,f,root,at){
 const V_=VG.g??=VB(),O=new T.Object3D(),un=s=>{const t=atob(s),n=t.length/6,o=[],g=i=>{const v=t.charCodeAt(i)|t.charCodeAt(i+1)<<8;return v>32767?v-65536:v};for(let i=0;i<n;i++){const k=g(i*6+4);o.push([g(i*6)/10,g(i*6+2)/10,(k&255)/10,k>>8&15,k>>12&1])}return o};
 const CL=90,cells=new Map(),cell=(X,F)=>{const i=Math.floor(X/CL),j=Math.floor(F/CL),k=i+','+j;let c=cells.get(k);if(!c){c={t:{},b:{},fl:[],g:new T.Group(),X:(i+.5)*CL,F:(j+.5)*CL};cells.set(k,c)}return c};
 for(const q of un(d.tr))(cell(q[0],q[1]).t[q[3]]??=[]).push(q);
 const casc=q=>d.id==='VV'&&Math.abs(q[0]+233)<13&&q[1]>-109&&q[1]<-93;
 for(const q of un(d.bu))if(!casc(q))(cell(q[0],q[1]).b[q[3]]??=[]).push(q);
 /* flores silvestres en manchas de color, donde acaba la hierba segada */
 const FC=[['#e8392b','#2a1a1a'],['#ffffff','#ffc93c'],['#ffd62e','#f09a1a'],['#8a63e0','#3b2a78'],['#ff86b8','#ffe27a'],['#ffffff','#ffc93c']];
 for(let i=0,n=0;n<3400&&i<80000;i++){const X=d.x0+3+rnd()*(d.w-6),F=d.f0+3+rnd()*(d.h-6),s=f.sd('in16',X,F);if(s>-.5||s<-8||f.sd('inb',X,F)<0||f.surf(X,F)!=='rough'||f.sd('path',X,F)>-.8||f.sd('bunker',X,F)>-1.6||f.sd('tee',X,F)>-2)continue;const a=n2(X*.055+3,F*.055);if(a<.40)continue;const p=n2(X*.021+9,F*.021+4)*5.9+rnd()*.9;cell(X,F).fl.push([X,F,1.05+rnd()*.85,Math.min(5,p|0)]);n++}
 const list=[],col=new T.Color(),hsl={};
 const inst=(g,m,L,fn,tint)=>{const M=new T.InstancedMesh(g,m,L.length);L.forEach((q,i)=>{fn(q);O.updateMatrix();M.setMatrixAt(i,O.matrix);if(tint)M.setColorAt(i,tint(q))});M.frustumCulled=false;return M};
 const lie_=(q,s,sy=1)=>{O.position.set(q[0],at(q[0],q[1])-.06*s,-q[1]);O.rotation.set(0,q[5]??=rnd()*6.283,0);O.scale.set(s,s*sy,s)};
 const tn=q=>{const v=q[6]??=rnd(),w=q[7]??=rnd();return col.setRGB(.84+.30*v+.07*w,.88+.24*v,.84+.20*v-.06*w)};
 for(const c of cells.values()){let lo=1e9,hi=-1e9;for(const o of[c.t,c.b])for(const k in o)for(const q of o[k]){const y=at(q[0],q[1]);lo=Math.min(lo,y);hi=Math.max(hi,y)}for(const q of c.fl){const y=at(q[0],q[1]);lo=Math.min(lo,y);hi=Math.max(hi,y)}
  c.s=new T.Sphere(new T.Vector3(c.X,(lo+hi)/2+7,-c.F),Math.hypot(CL*.75,(hi-lo)/2+11));c.hi=new T.Group();c.lo=new T.Group();c.un=new T.Group();
  for(const k in c.t){const L=c.t[k],sy=q=>(q[8]??=.9+rnd()*.28),near=L.filter(q=>!q[4]),fn=q=>lie_(q,q[2]*1.08,sy(q));if(near.length)c.hi.add(inst(V_.T[k][0],k==='6'?vMatD:vMat,near,fn,tn));const rest=L.filter(q=>q[4]);if(rest.length)c.hi.add(inst(V_.T[k][1],k==='6'?vMatD:vMat,rest,fn,tn));c.lo.add(inst(V_.T[k][1],k==='6'?vMatD:vMat,L,fn,tn))}
  for(const k in c.b)c.un.add(inst(V_.B[k],k==='7'||k==='8'?vMatD:vMat,c.b[k],q=>lie_(q,q[2]),tn));
  if(c.fl.length){const fn=q=>{lie_(q,q[2]);O.position.y+=.03};c.un.add(inst(V_.fl,vMatD,c.fl,fn,q=>col.set(FC[q[3]][0])),inst(V_.ey,vMat,c.fl,fn,q=>col.set(FC[q[3]][1])))}
  c.g.add(c.hi,c.lo,c.un);root.add(c.g);list.push(c)}
 /* casas de los alrededores: todas en una sola malla */
 {const bx=new T.BoxGeometry(1,1,1).translate(0,.5,0),L=[],wl=['#fffaf0','#fbeed6','#f6dfba','#ffffff','#f3cfa4'],rf=['#c9603c','#b9532f','#d77a4d'],Q=(X,F,r,y)=>(l,p,s)=>{const c=Math.cos(r),q=Math.sin(r);return[l[0],l[1],l[2]||l[1],[X+p[0]*c+p[2]*q,y+p[1],-F-p[0]*q+p[2]*c],s,[0,r,0]]};
  for(const[X,F,a,b,h,r]of d.hs){let y=1e9;for(const u of[-1,1])for(const v of[-1,1])y=Math.min(y,at(X+u*a/2*Math.cos(r)-v*b/2*Math.sin(r),F+u*a/2*Math.sin(r)+v*b/2*Math.cos(r)));const top=at(X,F)+h,H=top-y+.4,q=Q(X,F,r,y-.4),w=wl[rnd()*5|0],flat=rnd()<.16||a>70,n=Math.max(1,Math.min(9,a/4.6|0));
   L.push(q([bx,w],[0,0,0],[a,H,b]));if(flat)L.push(q([bx,'#f4efe4'],[0,H,0],[a+.8,.5,b+.8]));else{const g=new T.CylinderGeometry(.42,.74,1,4).rotateY(Math.PI/4).translate(0,.5,0);L.push(q([g,rf[rnd()*3|0],'#e08a5c'],[0,H,0],[a*.98,Math.min(3.4,b*.24),b*.98]))}
   for(let i=0;i<n;i++)L.push(q([bx,'#3f7f9e','#8fd0e6'],[(i-(n-1)/2)*(a/n),H-2.7,0],[1.5,1.5,b+.16]));L.push(q([bx,'#3f7f9e','#8fd0e6'],[0,H-2.7,0],[a+.16,1.5,Math.min(3,b*.35)]))}
  for(const[X,F,w,l,r]of d.po){const y=at(X,F)+.12,q=Q(X,F,r,y);L.push(q([bx,'#f7efdd'],[0,-.5,0],[w+1.6,.62,l+1.6]),q([bx,'#3cc6e8'],[0,-.4,0],[w,.56,l]))}
  if(L.length){const m=new T.Mesh(V_.J(L),vMat);m.frustumCulled=false;root.add(m)}}
 /* arroyos: lámina de agua sobre el cauce, con piedras */
 const rk=[],an=[];for(const s of d.st){const sp=new T.Shape(s.map(p=>new T.Vector2(p[0],p[1]))),g=new T.ShapeGeometry(sp),p=g.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i),F=p.getY(i);p.setXYZ(i,X,f.H(X,F)+.26,-F)}root.add(new T.Mesh(g,new T.MeshBasicMaterial({color:'#62c8e4',side:T.DoubleSide})));s.forEach((q,i)=>{if(i%2===0)rk.push([q[0]+rnd()-.5,q[1]+rnd()-.5,.35+rnd()*.5])})}
 /* La Cascada (4): bancales de roca por los que cae el agua al estanque */
 const wf=new T.ShaderMaterial({uniforms:{time:hB.time},side:T.DoubleSide,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float time;float h(float x){return fract(sin(x*91.7)*4375.5);}void main(){float x=u.x*46.,i=floor(x),v=fract(u.y*.55+time*(.9+.8*h(i))+h(i+7.)*3.),e=abs(fract(x)-.5)*2.;vec3 c=mix(vec3(.45,.82,.94),vec3(.72,.93,1.),.5+.5*sin(u.x*21.+time*2.));c=mix(c,vec3(1.),smoothstep(.55,.62,v)*smoothstep(1.,.93,v)*(1.-smoothstep(.5,.95,e)));c=mix(c,vec3(1.),smoothstep(.16,.02,u.y));gl_FragColor=vec4(c,1.);}'});
 if(d.id==='VV'){const OX=60,OF=400,lv=d.waters[0][4],cx=-173-OX;let E=296-OF;while(E<312-OF&&f.sd('water',cx,E)<.4)E+=.1;const n=4,ro=.05,top=Math.max(lv+2.6,f.H(cx,E-7.5)+.25),fall=top-lv,cy_=['#b9aa92','#a2947f','#c4b69e','#ab9d88'];
  for(let i=0;i<n;i++){const y0=lv+fall*(n-i)/n,h=fall/n,cf=E-(n-1-i)*1.55,w=19-i*1.6,x0=cx+(i%2?.9:-.6),g=new T.Group();g.position.set(x0,y0,-cf);g.rotation.y=ro;root.add(g);
   part(new T.BoxGeometry(w+1.2,h+1.6,1.75),cy_[i],g).position.set(0,-(h+1.6)/2-.03,.1);
   const t=new T.Mesh(new T.BoxGeometry(w,.07,1.5),new T.MeshBasicMaterial({color:'#9fe3f4'}));t.position.set(0,.01,.05);g.add(t);
   const sh_=new T.Mesh(new T.PlaneGeometry(w,h+.06),wf);sh_.position.set(0,-h/2+.03,-.80);sh_.rotation.y=Math.PI;g.add(sh_);
   const fo=new T.Mesh(new T.BoxGeometry(w+.2,.10,.42),new T.MeshBasicMaterial({color:'#ffffff'}));fo.position.set(0,-h+.05,-.98);g.add(fo);
   for(const e of[-1,1])for(let k=0;k<4;k++)rk.push([x0+e*(w/2+.35+k*.55),cf+(rnd()-.4)*1.3,.55+rnd()*.55,y0-.25-k*.18]);
   for(let k=0;k<3;k++)rk.push([x0+(rnd()-.5)*w*.8,cf+.35,.22+rnd()*.2,y0+.02])}}
 /* gaviones del 17 y rocas sueltas junto al agua */
 if(d.id==='VX'){const g=[];for(const p of[d.lake,...d.ponds]){for(let i=0;i<p.length;i++){const a=p[i],b=p[(i+1)%p.length];if(f.sd('green',a[0],a[1])<-13||f.sd('green',a[0],a[1])>0)continue;const l=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.round(l/1.5));for(let j=0;j<n;j++)g.push([lerp(a[0],b[0],(j+.5)/n),lerp(a[1],b[1],(j+.5)/n),Math.atan2(b[1]-a[1],b[0]-a[0]),l/n])}}
  if(g.length){const m=new T.InstancedMesh(new T.BoxGeometry(1,1,1),toon('#ffffff'),g.length),cs=['#b9ad99','#a79b88','#c8bda9'].map(c=>new T.Color(c));g.forEach(([X,F,r,l],i)=>{O.position.set(X,f.lvl(X,F)+.18,-F);O.rotation.set(0,r,0);O.scale.set(l*.97,.95,.8);O.updateMatrix();m.setMatrixAt(i,O.matrix);m.setColorAt(i,cs[i%3])});m.frustumCulled=false;root.add(m)}}
 for(const p of[d.lake,...d.ponds])for(let i=0;i<p.length;i+=2)if(rnd()<.5&&f.sd('green',...p[i])<-9)rk.push([p[i][0]+(rnd()-.5)*2,p[i][1]+(rnd()-.5)*2,.3+rnd()*.7]);
 if(rk.length){const m=new T.InstancedMesh(new T.DodecahedronGeometry(1,0),toon('#ffffff'),rk.length),cs=['#a99c8a','#bcb09c','#958a7b','#c9bfae'].map(c=>new T.Color(c));rk.forEach(([X,F,s,y],i)=>{O.position.set(X,(y??Math.max(f.H(X,F),f.wet(X,F)?f.lvl(X,F):-99))+s*.2,-F);O.rotation.set(rnd()*3,rnd()*6,rnd()*3);O.scale.set(s*1.2,s*.8,s);O.updateMatrix();m.setMatrixAt(i,O.matrix);m.setColorAt(i,cs[i%4])});m.frustumCulled=false;root.add(m)}
 /* nenúfares en los estanques pequeños, y patos */
 {const li=[],du=[];for(const p of[d.lake,...d.ponds]){if(!p.length)continue;const xs=p.map(q=>q[0]),fs=p.map(q=>q[1]),a=Math.min(...xs),b=Math.max(...xs),c=Math.min(...fs),e=Math.max(...fs);if((b-a)*(e-c)>26000)continue;const big=(b-a)*(e-c)>3000;for(let i=0,n=0;i<500&&n<(big?34:20);i++){const X=lerp(a,b,rnd()),F=lerp(c,e,rnd()),s=f.sd('water',X,F);if(s<.8||s>(big?5:3.5)||n2(X*.2,F*.2)<.42)continue;li.push([X,F,.45+rnd()*.5]);n++}for(let i=0,n=0;i<200&&n<(big?5:2);i++){const X=lerp(a,b,rnd()),F=lerp(c,e,rnd());if(f.sd('water',X,F)<2.4)continue;du.push([X,F,rnd()*6]);n++}}
  if(li.length){const m=new T.InstancedMesh(new T.CircleGeometry(1,9,.35,5.6).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:'#5fb04a',side:T.DoubleSide}),li.length),o=new T.InstancedMesh(V_.J([[V_.oc,'#ff9ac4','#fff0f6',[0,.16,0],[.24,.16,.24]],[V_.oc,'#ffd23f','#ffd23f',[0,.26,0],[.08,.08,.08]]]),vMat,li.length);li.forEach(([X,F,s],i)=>{const y=f.lvl(X,F)+.09;O.position.set(X,y,-F);O.rotation.set(0,rnd()*6,0);O.scale.setScalar(s);O.updateMatrix();m.setMatrixAt(i,O.matrix);O.scale.setScalar(i%3?0:1);O.updateMatrix();o.setMatrixAt(i,O.matrix)});m.frustumCulled=o.frustumCulled=false;root.add(m,o)}
  if(du.length){const g=V_.J([[V_.I1,'#8a6a4a','#c9ab84',[0,.16,0],[.42,.2,.24]],[V_.I1,'#1f7a4a','#2f9a5e',[.34,.42,0],[.14,.14,.13]],[V_.cy(.05,.08,.22,5),'#1f7a4a','#1f7a4a',[.3,.2,0]],[V_.oc,'#ffb02e','#ffb02e',[.52,.40,0],[.12,.035,.07]]]),m=new T.InstancedMesh(g,vMat,du.length);m.frustumCulled=false;root.add(m);an.push(()=>{du.forEach(([X,F,a],i)=>{const t=clock*.12+a;O.position.set(X+Math.cos(t)*1.3,f.lvl(X,F)+.04+.02*Math.sin(clock*2+a),-F+Math.sin(t)*1.3);O.rotation.set(0,-t-Math.PI/2,0);O.scale.setScalar(1);O.updateMatrix();m.setMatrixAt(i,O.matrix)});m.instanceMatrix.needsUpdate=true})}}
 /* la fuente del lago del 10 */
 {const p=[860,62],o={VX:[900,110],VW:[550,35],VY:[1160,150]}[d.id];if(o){const X=p[0]-o[0],F=p[1]-o[1];if(f.wet(X,F)){const y=f.lvl(X,F),n=84,m=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),new T.MeshBasicMaterial({color:'#ffffff'}),n),cs=['#ffffff','#d6f3ff','#aee4fa'].map(c=>new T.Color(c));for(let i=0;i<n;i++)m.setColorAt(i,cs[i%3]);m.frustumCulled=false;root.add(m);
   an.push(()=>{for(let i=0;i<n;i++){const t=(clock*.62+i/n*3.0)%1,k=i%4===0?0:1,a=i*2.399,R=k*(1.6+(i%3)*.7),h=k?4.2+(i%3)*.7:7.5;O.position.set(X+Math.cos(a)*R*t,y+h*4*t*(1-t)+.05,-F+Math.sin(a)*R*t);O.rotation.set(0,0,0);O.scale.setScalar((.20-.08*t)*(k?1:1.25));O.updateMatrix();m.setMatrixAt(i,O.matrix)}m.instanceMatrix.needsUpdate=true})}}}
 /* sierras en el horizonte: dos cordales, más bajos hacia el sur, donde está el mar */
 for(const[R,A,lo,hi,sd]of[[810,84,'#b9dbe2','#a3cbd9',2.1],[640,40,'#9fd0a4','#7dbb86',.4]]){const N=120,p=[],k=[],ix=[],a0=new T.Color(XM?'#e6eef5':lo),a1=new T.Color(XM?'#f4f8fb':hi),X0=d.x0+d.w/2,Z0=-(d.f0+d.h/2);
  for(let i=0;i<=N;i++){const t=i/N*6.28318,q=.5+.25*Math.sin(t*3+sd)+.16*Math.sin(t*7+sd*3)+.09*Math.sin(t*17+sd*5),so=Math.max(0,Math.sin(t)),y=d.hz+A*q*(1-.72*so*so)+6;p.push(X0+Math.cos(t)*R,d.hz-70,Z0+Math.sin(t)*R,X0+Math.cos(t)*R,y,Z0+Math.sin(t)*R);k.push(a0.r,a0.g,a0.b,a1.r,a1.g,a1.b);if(i<N){const j=i*2;ix.push(j,j+1,j+2,j+1,j+3,j+2)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(k,3));g.setIndex(ix);const m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,fog:false,side:T.DoubleSide}));m.frustumCulled=false;root.add(m)}
 /* el peñón de Gibraltar, al sur en el horizonte */
 {const p=[-150,0,-118,16,-96,30,-70,62,-44,54,-20,70,8,60,34,76,58,58,72,22,96,10,150,0],s=new T.Shape();for(let i=0;i<p.length;i+=2)i?s.lineTo(p[i],p[i+1]):s.moveTo(p[i],p[i+1]);const m=new T.Mesh(new T.ShapeGeometry(s),new T.MeshBasicMaterial({color:'#a9c8dc',fog:false,side:T.DoubleSide}));m.position.set(d.x0+d.w*.42,d.hz-2,-(d.f0+d.h/2)+740);m.rotation.y=Math.PI;root.add(m)}
 /* en cada imagen: solo las celdas que se ven; de lejos, la versión sencilla */
 const fr=new T.Frustum(),M=new T.Matrix4(),e=new T.Vector3();
 return c=>{M.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse).multiply(root.matrixWorld);fr.setFromProjectionMatrix(M);e.setFromMatrixPosition(c.matrixWorld).applyMatrix4(M.copy(root.matrixWorld).invert());const map=kMap>.35;
  for(const q of list){const v=fr.intersectsSphere(q.s);q.g.visible=v;if(!v)continue;const D=Math.max(0,q.s.center.distanceTo(e)-60);q.hi.visible=D<62&&!map;q.lo.visible=!q.hi.visible;q.un.visible=D<(map?0:150)}
  for(const a of an)a()}}
scene.onBeforeRender=(r,s,c)=>{if(zone==='hole'&&C16&&C16.va)C16.va(c)};
