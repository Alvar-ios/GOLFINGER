/* ---------- Pebble Beach: lo que rodea al campo ----------
   Las seis teselas comparten campos/pb/alrededor.json: relieve del LiDAR a 12 m y el lejano a 60 m, horizonte real por rumbo, casas, bosque,
   rompientes, playa y animales. suelo.webp es la foto aérea pasada a manchas lisas (tierra y color del mar) y costa.webp, los metros que hay hasta la orilla. */
const MR={},marH=()=>zone==='hole'&&HO.tile[0]==='M',fogN=()=>marH()?420:180,fogF=()=>marH()?3800:800;
const marBaja=()=>MR.p??=(async()=>{const im=n=>new Promise((y,x)=>{const i=new Image();i.onload=()=>y(i);i.onerror=()=>x(Error('imagen'));i.src='campos/pb/'+n+'.webp?v=1'}),
  [j,s,c]=await Promise.all([fetch('campos/pb/alrededor.json?v=1').then(r=>{if(!r.ok)throw Error('alrededor');return r.json()}),im('suelo'),im('costa')]);
 for(const[g,k]of[[j.n,.1],[j.l,1]]){const t=atob(g.z),b=new Uint8Array(t.length);for(let i=0;i<t.length;i++)b[i]=t.charCodeAt(i);const u=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()),W=g.w,N=W*g.h,q=new Int32Array(N);g.d=new Float32Array(N);
  for(let i=0;i<N;i++){let v=u[i]<<8|u[N+i];if(v>32767)v-=65536;q[i]=v}for(let i=W;i<N;i++)q[i]+=q[i-W];for(let i=0;i<N;i++){if(i%W)q[i]+=q[i-1];g.d[i]=q[i]*k}g.z=0}
 MR.t=[s,c].map(i=>{const t=new T.Texture(i);t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.anisotropy=4;t.needsUpdate=true;return t});MR.j=j})().catch(e=>{MR.p=null;throw e});
/* altura sobre el mar en cualquier punto (metros del campo) */
const marZ=(X,F)=>{const g=MR.j.n,b=(g,u,v)=>{const i=Math.min(g.w-2,u|0),j=Math.min(g.h-2,v|0),s=u-i,t=v-j,k=j*g.w+i,d=g.d;return(d[k]*(1-s)+d[k+1]*s)*(1-t)+(d[k+g.w]*(1-s)+d[k+g.w+1]*s)*t},u=(X-g.x)/g.q,v=(F-g.f)/g.q;
 if(u>=0&&v>=0&&u<=g.w-1&&v<=g.h-1)return b(g,u,v);const l=MR.j.l;return b(l,clamp((X-l.x)/l.q,0,l.w-1),clamp((F-l.f)/l.q,0,l.h-1))};
const MARH='float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture2D(rz,(i+f+.5)/256.).r;}',
 MARZE='c=mix(c,haze,smoothstep(420.,4600.,d)*.80*fg);';
function pbDeco(d,f,root,at,V_){
 const j=MR.j,[OX,OF]=d.o,hz=d.hz,X0=d.x0+OX,X1=X0+d.w,F0=d.f0+OF,F1=F0+d.h,cX=(X0+X1)/2,cF=(F0+F1)/2,an=[],O=new T.Object3D(),J=V_.J,I1=V_.I1,oc=V_.oc,cy=V_.cy,bx=new T.BoxGeometry(1,1,1).translate(0,.5,0),
  cerca=(X,F,m)=>X>X0-m&&X<X1+m&&F>F0-m&&F<F1+m,y_=(X,F)=>Math.max(at(X-OX,F-OF),hz),U={rz:RZ,...hB,tA:{value:null},o:{value:new T.Vector4(d.x0,d.f0,d.w,d.h)},og:{value:new T.Vector2(OX,OF)},tC:{value:MR.t[0]},tD:{value:MR.t[1]},ey:{value:new T.Vector3()},hz_:{value:hz}};
 const Q=(X,F,r,y)=>(l,p,s,r2=[0,0,0])=>{const c=Math.cos(r),q=Math.sin(r);return[l[0],l[1],l[2]||l[1],[X-OX+p[0]*c+p[2]*q,y+p[1],-(F-OF)-p[0]*q+p[2]*c],s,[r2[0],r+r2[1],r2[2]]]},
  pon=L=>{if(!L.length)return;const m=new T.Mesh(J(L),vMat);m.frustumCulled=false;root.add(m)},
  inst=(g,m,L,fn,tint)=>{if(!L.length)return null;const M=new T.InstancedMesh(g,m,L.length),c=new T.Color();L.forEach((q,i)=>{fn(q,i);O.updateMatrix();M.setMatrixAt(i,O.matrix);M.setColorAt(i,tint?tint(q,c):c.set('#ffffff'))});M.frustumCulled=false;root.add(M);return M},
  pos=(X,F,y,r=0,s=1)=>{O.position.set(X-OX,y,-(F-OF));O.rotation.set(0,r,0);O.scale.setScalar(s)};
 /* ---- terreno de alrededor: el cercano con el color de la foto; el lejano, monte */
 const malla=(g,hx,m1,m2,baja,lejos)=>{const W=g.w,N=W*g.h,p=new Float32Array(N*3),sl=new Float32Array(N*2),tz=new Map(),den=(X,F,m)=>X>hx[0]+m&&X<hx[1]-m&&F>hx[2]+m&&F<hx[3]-m;
  for(let k=0,j_=0;j_<g.h;j_++)for(let i=0;i<W;i++,k++){const X=g.x+i*g.q,F=g.f+j_*g.q;p[k*3]=X-OX;p[k*3+1]=g.d[k]+hz-(den(X,F,-1)?baja:den(X,F,m1)?.4:0);p[k*3+2]=-(F-OF);sl[k*2]=(g.d[k+(i<W-1?1:0)]-g.d[k-(i?1:0)])/(2*g.q);sl[k*2+1]=(g.d[k+(j_<g.h-1?W:0)]-g.d[k-(j_?W:0)])/(2*g.q)}
  for(let j_=0;j_<g.h-1;j_++)for(let i=0;i<W-1;i++){const a=j_*W+i,b=a+W,X=g.x+i*g.q,F=g.f+j_*g.q;if(g.d[a]<-1&&g.d[a+1]<-1&&g.d[b]<-1&&g.d[b+1]<-1)continue;if(den(X,F,m2)&&den(X+g.q,F+g.q,m2))continue;if(lejos&&Math.hypot(X-cX,F-cF)>5600)continue;const z=(i/26|0)*100+(j_/26|0);let ix=tz.get(z);if(!ix)tz.set(z,ix=[]);ix.push(a,a+1,b,a+1,b+1,b)}
  /* en trozos, para no dibujar lo que queda a la espalda */
  const ps=new T.BufferAttribute(p,3),ss=new T.BufferAttribute(sl,2),bo=new T.Box3(),v3=new T.Vector3(),mt=new T.ShaderMaterial({uniforms:U,defines:lejos?{LEJOS:1}:{},vertexShader:'attribute vec2 slope;varying vec2 w,sl;varying float d,y;uniform float hz_;void main(){w=vec2(position.x,-position.z);y=position.y-hz_;sl=slope;vec4 m=modelViewMatrix*vec4(position,1.);d=-m.z;gl_Position=projectionMatrix*m;}',
   fragmentShader:'precision highp float;varying vec2 w,sl;varying float d,y;uniform sampler2D tC,tD,rz;uniform vec2 og;uniform vec3 haze;uniform float fg,ng;'+MARH+`void main(){vec2 W=w+og;float g1=n(W*.045),g2=n(W*.21),g3=n(W*1.3);vec3 c;
#ifdef LEJOS
c=mix(vec3(.30,.46,.27),vec3(.40,.56,.30),smoothstep(.35,.65,n(W*.012)));c=mix(c,vec3(.78,.72,.45),smoothstep(.50,.66,n(W*.0042+3.)*.7+n(W*.02)*.3)*smoothstep(-2500.,-4200.,W.y+W.x*.25)*.85);c=mix(vec3(.98,.95,.86),c,smoothstep(3.,9.,y));
#else
vec2 uc=(W+100.*vec2(1.,1.5))/vec2(2500.,2050.)+(vec2(n(W*.35),n(W*.35+19.))-.5)*.0014;c=texture2D(tC,uc).rgb;float ar=smoothstep(.72,.82,c.b)*step(.9,c.r);c*=1.+(.16*(g3-.5)*(1.-smoothstep(60.,300.,d))+.12*(g2-.5))*(1.-ar);
#endif
float rk=smoothstep(.55,.95,length(sl));
#ifndef LEJOS
rk*=1.-smoothstep(38.,85.,texture2D(tD,uc).g*100.);
#endif
vec3 ro=mix(vec3(.82,.69,.50),vec3(.60,.49,.38),n(vec2((W.x+W.y)*.22,y*1.3)));c=mix(c,ro,rk*(1.-smoothstep(16.,34.,y)));c*=mix(1.,.72,1.-smoothstep(.3,1.3,y));
c*=1.+clamp(dot(sl,vec2(.62,-.78))*1.4,-.20,.22);if(ng>.5)c*=vec3(.12,.17,.32);${MARZE}gl_FragColor=vec4(c,1.);}`});
  for(const ix of tz.values()){const q=new T.BufferGeometry();q.setAttribute('position',ps);q.setAttribute('slope',ss);q.setIndex(new T.Uint32BufferAttribute(ix,1));bo.makeEmpty();for(const i of ix)bo.expandByPoint(v3.fromArray(p,i*3));q.boundingSphere=bo.getBoundingSphere(new T.Sphere());const m=new T.Mesh(q,mt);m.renderOrder=.6;root.add(m)}};
 malla(j.n,[X0,X1,F0,F1],-30,14,3);const nX=j.n.x+(j.n.w-1)*j.n.q,nF=j.n.f+(j.n.h-1)*j.n.q;malla(j.l,[j.n.x,nX,j.n.f,nF],0,0,14,1);
 /* horizonte: los cordales de verdad (Santa Lucía al sureste, el valle de Carmel al este), en su rumbo y con su altura */
 [[1,5900,'#a9cfc6','#7fb3ae'],[2,6300,'#bfdde8','#9cc3d8']].forEach(([k,R,c0,c1])=>{const H=j.hz[k],n=H.length,p=[],q=[],ix=[],a=new T.Color(c0),b=new T.Color(c1);for(let i=0;i<=n;i++){const t=i/n*6.28319,e=H[i%n],h=e>.05?hz+20+Math.tan(e*.01745*1.25)*R:hz-60;p.push(cX-OX+Math.sin(t)*R,hz-60,-(cF-OF+Math.cos(t)*R),cX-OX+Math.sin(t)*R,h,-(cF-OF+Math.cos(t)*R));q.push(a.r,a.g,a.b,b.r,b.g,b.b);if(i<n){const v=i*2;ix.push(v,v+1,v+2,v+1,v+3,v+2)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(q,3));g.setIndex(ix);const m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,fog:false,side:T.DoubleSide}));m.frustumCulled=false;m.renderOrder=.7;root.add(m)});
 /* banco de niebla de la bahía, tumbado en el horizonte del mar */
 {const p=[],k=[],ix=[],n=60;for(let i=0;i<=n;i++){const u=i/n,t=(205+u*95)*.01745,R=5000,e=Math.sin(u*3.1416),h=70+60*Math.sin(u*9+1)*Math.sin(u*23)+90*e;for(const[y,a]of[[-10,.0],[14,.75*e],[Math.max(30,h*.55),.60*e],[Math.max(50,h),0]]){p.push(cX-OX+Math.sin(t)*R,hz+y,-(cF-OF+Math.cos(t)*R));k.push(1,1,1,a)}if(i<n)for(let v=0;v<3;v++){const s=i*4+v;ix.push(s,s+1,s+4,s+1,s+5,s+4)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(k,4));g.setIndex(ix);const m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,fog:false,side:T.DoubleSide}));m.frustumCulled=false;m.renderOrder=1;root.add(m)}
 /* ---- el mar: color de la foto, mar de fondo del oeste, brillo del sol, rompientes que se acercan a la orilla y espuma en las rocas */
 {U.tA=root.mar;const m=new T.Mesh(new T.PlaneGeometry(15000,15000,1,1).rotateX(-Math.PI/2),new T.ShaderMaterial({uniforms:U,transparent:true,vertexShader:'varying vec2 w;varying float d;void main(){vec4 q=modelMatrix*vec4(position,1.);vec4 l=vec4(position,1.);w=vec2(l.x+'+(cX-OX).toFixed(1)+',-l.z+'+(cF-OF).toFixed(1)+');vec4 m=modelViewMatrix*l;d=-m.z;gl_Position=projectionMatrix*m;}',
  fragmentShader:'precision highp float;varying vec2 w;varying float d;uniform sampler2D tA,tC,tD,rz;uniform vec4 o;uniform vec2 og;uniform vec3 haze,ey;uniform float fg,time,ng;'+MARH+`
  void main(){vec2 W=w+og,uv=(w-o.xy)/o.zw,uc=(W+100.*vec2(1.,1.5))/vec2(2500.,2050.);float bo=max(max(-uc.x,uc.x-1.),max(-uc.y,uc.y-1.)),fu=smoothstep(-.05,.02,bo),D=mix(texture2D(tD,clamp(uc,.002,.998)).r*100.,100.,fu),s=D;
   if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){float q=(texture2D(tA,uv).b*255.-128.)/10.;if(q<-.3)discard;s=mix(q,max(D,q),smoothstep(7.,12.,q));}
   vec3 c=mix(texture2D(tC,clamp(uc,.002,.998)).rgb,vec3(.10,.47,.72),fu);c=mix(vec3(.47,.89,.87),c,smoothstep(1.2,5.5,s));
   float a=dot(W,vec2(.94,-.34)),b=dot(W,vec2(.34,.94)),k=1.-smoothstep(260.,1000.,d),k2=1.-smoothstep(900.,3200.,d);
   /* mar de fondo largo y rizo del viento */
   float sw=sin(a*.17+n(W*.016)*7.-time*.95),r=n(vec2(a*.20-time*.55,b*.065))+.5*n(vec2(a*.52-time*.9,b*.21+time*.12));
   c*=1.+.055*sw*k2;c=mix(c,c*1.10+vec3(.03,.06,.06),smoothstep(.98,1.03,r)*.75*k);c=mix(c,c*.90,smoothstep(.56,.50,r)*.55*k);
   float cr=smoothstep(1.20,1.24,r+.05*sw)*smoothstep(14.,45.,s);c=mix(c,vec3(1.),cr*.85*(1.-smoothstep(500.,1700.,d)));
   /* el sol, sobre el océano: camino de chispas */
   vec2 v=normalize(w-ey.xz*vec2(1.,-1.));float gl=pow(max(dot(v,vec2(-.819,-.574)),0.),14.);float ch=n(vec2(a*2.1-time*1.7,b*.95))*n(vec2(b*1.7+time*.8,a*1.2));c=mix(c,vec3(1.,.985,.90),gl*(.10+.80*smoothstep(.40,.46,ch)*(1.-smoothstep(300.,2600.,d)))+gl*.20*smoothstep(500.,2600.,d));
   /* rompientes: más grandes y con más recorrido en la playa de Carmel */
   float B=smoothstep(1390.,1500.,W.x)*smoothstep(560.,440.,W.y),L=mix(9.,21.,B),R=mix(20.,88.,B),ph=s/L+time*mix(.20,.15,B)+n(W*.03)*1.5+n(W*.011)*2.4,fr=fract(ph),id=floor(ph),lz=n(W*.55+vec2(time*.12,0.))*.6+n(W*1.7-vec2(0.,time*.2))*.4;
   float br=smoothstep(.30,.58,n(vec2(b*mix(.030,.018,B)+id*7.3,id*3.1+a*.012)))*(1.-smoothstep(R*.55,R,s))*smoothstep(.4,2.5,s);
   float ca=smoothstep(0.,.09,fr)*(1.-smoothstep(.16,.62,fr)),fre=smoothstep(0.,.05,fr)*(1.-smoothstep(.07,.15,fr));
   c=mix(c,vec3(.62,.94,.90),br*ca*.45*k2);c=mix(c,vec3(1.),br*(fre+ca*.72*smoothstep(.44,.60,lz))*mix(.8,1.,B)*(1.-smoothstep(900.,2600.,d)));
   /* orilla */
   float f1=.75+.55*sin(time*.85+n(W*.07)*8.)+1.1*n(W*.45),e=max(fwidth(s),.05);c=mix(c,vec3(1.),(1.-smoothstep(f1,f1+.35+e,s))*.96);c=mix(c,vec3(1.),smoothstep(.50,.62,lz)*(1.-smoothstep(1.5,7.,s))*.75*k2);
   if(ng>.5)c*=vec3(.13,.19,.34);${MARZE}gl_FragColor=vec4(c,smoothstep(-.3,-.06,s));}`}));m.position.set(cX-OX,hz+.03,-(cF-OF));m.frustumCulled=false;m.renderOrder=.8;root.add(m);an.push(e=>U.ey.value.copy(e))}
 /* ---- casas: tamaño, altura y color de tejado de verdad */
 {const Z={},wl=['#fbf3e2','#efe2c9','#dccdb2','#f7f1e6','#c9b797','#b39c7c'],rf=[['#76818b','#9aa6b0'],['#c4663f','#e08a5c'],['#86694c','#a98a66'],['#e4e2da','#ffffff'],['#6b98a6','#93bcc6']],hip=new T.CylinderGeometry(.40,.72,1,4).rotateY(Math.PI/4).translate(0,.5,0);
  for(const[X,F,a,b,h,r,k]of j.ca){const D=Math.hypot(Math.max(X0-X,0,X-X1),Math.max(F0-F,0,F-F1));if(D>620)continue;let y=1e9;for(const u of[-1,1])for(const v of[-1,1])y=Math.min(y,at(X-OX+u*a/2*Math.cos(r)-v*b/2*Math.sin(r),F-OF+u*a/2*Math.sin(r)+v*b/2*Math.cos(r)));if(y<hz+.6)y=hz+.6;const L=Z[(X/260|0)+','+(F/260|0)]??=[];
   const top=at(X-OX,F-OF)+h*.72,H=Math.max(2.8,top-y+.4),q=Q(X,F,r,y-.4),w=wl[rnd()*6|0],[c0,c1]=rf[k];L.push(q([bx,w],[0,0,0],[a,H,b]));if(k===3||b<4)L.push(q([bx,c0,c1],[0,H,0],[a+.9,.5,b+.9]));else L.push(q([hip,c0,c1],[0,H-.05,0],[a*1.04+.8,Math.min(3.8,b*.30),b*1.04+.8]));
   if(D<300&&b>5){const n=Math.max(1,Math.min(D<140?12:6,a/(D<140?3.9:6)|0)),m=D<140?Math.max(1,Math.min(5,b/4.4|0)):0,p2=H>7.2;for(const h of p2?[H-2.5,H-5.7]:[H-2.5]){for(let i=0;i<n;i++)L.push(q([bx,'#3f6f86','#a9dcea'],[(i-(n-1)/2)*(a/n),h,0],[1.5,1.6,b+.14]));for(let i=0;i<m;i++)L.push(q([bx,'#3f6f86','#a9dcea'],[0,h,(i-(m-1)/2)*(b/m)],[a+.14,1.6,1.5]))}if(D<140)L.push(q([bx,'#8d7a63','#a08c73'],[0,0,0],[a+.16,Math.max(1.2,H-4.2),b+.16]));if(k!==3&&a>13)L.push(q([bx,'#b99a7c','#cdb294'],[a*.24,H,b*.1],[1.2,Math.min(3.8,b*.30)+.9,1.1]))}}
  /* el muelle del club de playa, en Stillwater Cove */
  const pq=Q(790,1068,Math.PI/2,hz);if(cerca(790,1068,420)){const L=Z.mu=[];L.push(pq([bx,'#a98a66','#c4a684'],[0,2.5,0],[76,.35,4.2]),pq([bx,'#a98a66','#c4a684'],[-37,2.5,0],[9,.36,10]));for(let i=0;i<12;i++)for(const e of[-1,1])L.push(pq([cy(.2,.24,5.6,6),'#6b5746','#8a7159'],[(i-5.5)*6.5,-2.6,e*1.8],[1,1,1]));for(const e of[-1,1])L.push(pq([bx,'#e9e2d2'],[4,3.5,e*2],[66,.12,.12]),pq([bx,'#e9e2d2'],[4,3.15,e*2],[66,.08,.08]))}
  for(const k in Z){const m=new T.Mesh(J(Z[k]),vMat);m.geometry.computeBoundingSphere();root.add(m)}}
 /* ---- bosque de lejos: una copa por cada árbol grande que ve el LiDAR, donde no llegan los de la tesela */
 {const t=atob(j.bo),n=t.length/6,g=i=>{const v=t.charCodeAt(i)|t.charCodeAt(i+1)<<8;return v>32767?v-65536:v},H=new Set(),C={},k_=(X,F)=>(X/11|0)*5000+(F/11|0),u=atob(d.tr);for(let i=0;i<u.length;i+=6){const s=i=>{const v=u.charCodeAt(i)|u.charCodeAt(i+1)<<8;return v>32767?v-65536:v},X=s(i)/10+OX+1000,F=s(i+2)/10+OF+1000;for(const a of[-6,6])for(const b of[-6,6])H.add(k_(X+a,F+b))}
  for(let i=0;i<n;i++){const X=g(i*6)/10,F=g(i*6+2)/10,v=g(i*6+4)&65535;if(Math.hypot(X-cX,F-cF)>1000||H.has(k_(X+1000,F+1000)))continue;if(X>X0&&X<X1&&F>F0&&F<F1&&(f.sd('in16',X-OX,F-OF)>-9||f.sd('fairway',X-OX,F-OF)>-9||f.sd('path',X-OX,F-OF)>-2))continue;(C[(X/230|0)+','+(F/230|0)]??=[]).push([X,F,(v&255)/20,(v>>8)/4])}
  const cs=['#3f6b3c','#4a7a45','#587f42','#45703a','#64914c','#38603a'];for(const k in C){const l=C[k],m=inst(farG,vMat,l,([X,F,r,h])=>{pos(X,F,at(X-OX,F-OF)+h*.55,rnd()*6,1);O.scale.set(r,Math.max(3,h*.62),r)},(q,c)=>c.set(cs[rnd()*6|0]).offsetHSL(0,0,(rnd()-.5)*.05)),c=l.reduce((a,q)=>[a[0]+q[0]/l.length,a[1]+q[1]/l.length],[0,0]);
   m.frustumCulled=true;m.geometry=farG.clone();m.geometry.boundingSphere=new T.Sphere(new T.Vector3(c[0]-OX,at(c[0]-OX,c[1]-OF)+6,-(c[1]-OF)),190)}}
 vida(d,f,root,at,{an,O,J,I1,oc,cy,bx,Q,pon,inst,pos,cerca,y_,U,OX,OF,hz,cX,cF,X0,X1,F0,F1,j});return an}
