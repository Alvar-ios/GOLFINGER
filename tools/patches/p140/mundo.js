/* ---------- Los 18 pares 3 más famosos ----------
   Una tesela por hoyo (campos/mu/W01 a W18; el 7 es el de Pebble Beach). Cada una trae lo suyo: relieve de alrededor (n a 6 m, l a 100 m), horizonte (hr),
   casas (ca), bosque de lejos (bo), plantas y detalles (K); W..s.webp es el suelo pintado y W..c.webp, los metros que hay hasta la orilla. */
const rejD=(g,k)=>{const t=atob(g.z),b=new Uint8Array(t.length);for(let i=0;i<t.length;i++)b[i]=t.charCodeAt(i);return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer().then(a=>{const u=new Uint8Array(a),W=g.w,N=W*g.h,q=new Int32Array(N);g.d=new Float32Array(N);
  for(let i=0;i<N;i++){let v=u[i]<<8|u[N+i];if(v>32767)v-=65536;q[i]=v}for(let i=W;i<N;i++)q[i]+=q[i-W];for(let i=0;i<N;i++){if(i%W)q[i]+=q[i-1];g.d[i]=q[i]*k}g.z=0})};
const muBaja=async d=>{const im=n=>new Promise((y,x)=>{const i=new Image();i.onload=()=>y(i);i.onerror=()=>x(Error('imagen'));i.src='campos/mu/'+d.id+n+'.webp?v=1'}),[s,c]=await Promise.all([im('s'),im('c'),rejD(d.n,.1),rejD(d.l,1)]);
 d.mr={j:d,t:[s,c].map(i=>{const t=new T.Texture(i);t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.anisotropy=4;t.needsUpdate=true;return t})}};
/* agua del hoyo: 1 estanque o arroyo, 2 mar, 3 lago grande. Arena de cada sitio y tinte de lo que se ve lejos */
const MUA={1:[.97,.89,.76],2:[1,.95,.82],3:[1,.95,.82],5:[1,.95,.82],6:[1,.97,.90],8:[1,.94,.80],9:[1,.95,.84],10:[.98,.89,.72],11:[1,.94,.80],15:[1,.94,.80],16:[1,.99,.94],18:[.98,.80,.60]};
const MUH={1:['#b59a94','#8d7f92','#c9b6b0','#a89cb0'],18:['#b9a07c','#94805f','#d0bfa6','#b0a08c'],4:['#8fa9b8','#5f7f94','#a9c0cc','#7f9bae'],14:['#8fb3ae','#5f8d86','#a9c9cc','#7fa6ac'],0:['#a9c8b8','#7fa997','#bfd8dd','#9cbccb']};
function muDeco(d,f,root,at,V_){
 const PI=Math.PI,hz=d.hz,X0=d.x0,X1=X0+d.w,F0=d.f0,F1=F0+d.h,cX=(X0+X1)/2,cF=(F0+F1)/2,an=[],O=new T.Object3D(),J=V_.J,I1=V_.I1,oc=V_.oc,cy=V_.cy,bx=new T.BoxGeometry(1,1,1).translate(0,.5,0),C=c=>{const q=new T.Color(c);return new T.Vector3(q.r,q.g,q.b)},K=d.K,n_=d.mu,agu=d.agu,
  y_=(X,F)=>Math.max(at(X,F),agu?hz:-1e9),U={rz:RZ,...hB,tA:{value:root.mar.value},o:{value:new T.Vector4(d.x0,d.f0,d.w,d.h)},ar_:{value:new T.Vector4(...d.ar_)},tC:{value:d.mr.t[0]},tD:{value:d.mr.t[1]},ey:{value:new T.Vector3()},hz_:{value:hz},la:{value:C(d.pal.l[0])},lb:{value:C(d.pal.l[1])},lc:{value:C(d.pal.l[2])},ra:{value:C(d.pal.r[0])},rb:{value:C(d.pal.r[1])},nq:{value:new T.Vector2(d.pal.n,d.pal.q)},cal:{value:agu===2?0:1}},
  Q=(X,F,r,y)=>(l,p,s,r2=[0,0,0])=>{const c=Math.cos(r),q=Math.sin(r);return[l[0],l[1],l[2]||l[1],[X+p[0]*c+p[2]*q,y+p[1],-F-p[0]*q+p[2]*c],s,[r2[0],r+r2[1],r2[2]]]},
  pon=(L,m=vMat)=>{if(!L.length)return;const q=new T.Mesh(J(L),m);q.geometry.computeBoundingSphere();root.add(q);return q},
  inst=(g,m,L,fn,tint)=>{if(!L.length)return null;const M=new T.InstancedMesh(g,m,L.length),c=new T.Color();L.forEach((q,i)=>{fn(q,i);O.updateMatrix();M.setMatrixAt(i,O.matrix);M.setColorAt(i,tint?tint(q,c,i):c.set('#ffffff'))});M.frustumCulled=false;root.add(M);return M},
  pos=(X,F,y,r=0,s=1)=>{O.position.set(X,y,-F);O.rotation.set(0,r,0);O.scale.setScalar(s)};
 /* ---- terreno de alrededor */
 const malla=(g,hx,m1,m2,baja,lejos)=>{const W=g.w,N=W*g.h,p=new Float32Array(N*3),sl=new Float32Array(N*2),tz=new Map(),den=(X,F,m)=>X>hx[0]+m&&X<hx[1]-m&&F>hx[2]+m&&F<hx[3]-m;
  for(let k=0,j=0;j<g.h;j++)for(let i=0;i<W;i++,k++){const X=g.x+i*g.q,F=g.f+j*g.q;p[k*3]=X;p[k*3+1]=g.d[k]+hz-(den(X,F,-1)?baja:den(X,F,m1)?.4:0);p[k*3+2]=-F;sl[k*2]=(g.d[k+(i<W-1?1:0)]-g.d[k-(i?1:0)])/(2*g.q);sl[k*2+1]=(g.d[k+(j<g.h-1?W:0)]-g.d[k-(j?W:0)])/(2*g.q)}
  for(let j=0;j<g.h-1;j++)for(let i=0;i<W-1;i++){const a=j*W+i,b=a+W,X=g.x+i*g.q,F=g.f+j*g.q;if(agu&&g.d[a]<-1&&g.d[a+1]<-1&&g.d[b]<-1&&g.d[b+1]<-1)continue;if(den(X,F,m2)&&den(X+g.q,F+g.q,m2))continue;if(lejos&&Math.hypot(X-cX,F-cF)>5700)continue;const z=(i/24|0)*100+(j/24|0);let ix=tz.get(z);if(!ix)tz.set(z,ix=[]);ix.push(a,a+1,b,a+1,b+1,b)}
  const ps=new T.BufferAttribute(p,3),ss=new T.BufferAttribute(sl,2),bo=new T.Box3(),v3=new T.Vector3(),mt=new T.ShaderMaterial({uniforms:U,defines:lejos?{LEJOS:1}:{},vertexShader:'attribute vec2 slope;varying vec2 w,sl;varying float d,y;uniform float hz_;void main(){w=vec2(position.x,-position.z);y=position.y-hz_;sl=slope;vec4 m=modelViewMatrix*vec4(position,1.);d=-m.z;gl_Position=projectionMatrix*m;}',
   fragmentShader:'precision highp float;varying vec2 w,sl;varying float d,y;uniform sampler2D tC,tD,rz;uniform vec4 ar_;uniform vec3 haze,la,lb,lc,ra,rb;uniform vec2 nq;uniform float fg,ng;'+MARH+`void main(){vec2 W=w;float g1=n(W*.045),g2=n(W*.21),g3=n(W*1.3);vec3 c;
#ifdef LEJOS
float a1=n(W*.0065),a2=n(W*.021);c=mix(la,lb,smoothstep(.40,.60,a1*.6+a2*.4));c=mix(c,lc,smoothstep(.54,.66,n(W*.0043+7.)*.65+a2*.35)*.85);
float pe=length(sl),ro=smoothstep(.62,.95,pe+.35*(n(W*.03)-.5));vec3 r=mix(ra,rb,smoothstep(.3,.7,n(vec2((W.x+W.y)*.02,y*.05))));ro=max(ro,smoothstep(nq.y-160.,nq.y+90.,y+240.*(a2-.5)));c=mix(c,r,ro);c=mix(c,vec3(.97,.985,1.),smoothstep(nq.x-120.,nq.x+140.,y+380.*(a2-.5)-190.*smoothstep(.9,1.6,pe)));
#else
vec2 uc=(W-ar_.xy)/ar_.zw+(vec2(n(W*.35),n(W*.35+19.))-.5)*.0030;c=texture2D(tC,uc).rgb;c*=1.+.16*(g3-.5)*(1.-smoothstep(60.,300.,d))+.12*(g2-.5);
float rk=smoothstep(.55,.95,length(sl))*(1.-smoothstep(38.,85.,texture2D(tD,uc).g*100.));c=mix(c,mix(ra,rb,smoothstep(.3,.7,n(vec2((W.x+W.y)*.22,y*1.3)))),rk);
#endif
c*=1.+clamp(dot(sl,vec2(.62,-.78))*1.4,-.24,.22);if(ng>.5)c*=vec3(.12,.17,.32);${MARZE}gl_FragColor=vec4(c,1.);}`});
  for(const ix of tz.values()){const q=new T.BufferGeometry();q.setAttribute('position',ps);q.setAttribute('slope',ss);q.setIndex(new T.Uint32BufferAttribute(ix,1));bo.makeEmpty();for(const i of ix)bo.expandByPoint(v3.fromArray(p,i*3));q.boundingSphere=bo.getBoundingSphere(new T.Sphere());const m=new T.Mesh(q,mt);m.renderOrder=.6;root.add(m)}};
 malla(d.n,[X0,X1,F0,F1],-16,8,2.5);malla(d.l,[d.n.x,d.n.x+(d.n.w-1)*d.n.q,d.n.f,d.n.f+(d.n.h-1)*d.n.q],0,0,n_===4||n_===18?26:12,1);
 {const c=MUH[n_]||MUH[0];[[0,5900,c[0],c[1]],[1,6300,c[2],c[3]]].forEach(([k,R,c0,c1])=>{const H=d.hr[k],n=H.length;if(Math.max(...H)<.2)return;const p=[],q=[],ix=[],a=new T.Color(c0),b=new T.Color(c1),b0=hz-60;for(let i=0;i<=n;i++){const t=i/n*6.28319,e=H[i%n],h=e>.05?Math.max(0,at(0,20))+10+Math.tan(e*.01745*1.2)*R:b0;p.push(cX+Math.sin(t)*R,b0,-(cF+Math.cos(t)*R),cX+Math.sin(t)*R,h,-(cF+Math.cos(t)*R));q.push(a.r,a.g,a.b,b.r,b.g,b.b);if(i<n){const v=i*2;ix.push(v,v+1,v+2,v+1,v+3,v+2)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(q,3));g.setIndex(ix);const m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,fog:false,side:T.DoubleSide}));m.frustumCulled=false;m.renderOrder=.7;root.add(m)})}
 /* ---- el agua: mar con olas y rompientes, o agua mansa en lagos, estanques y arroyos */
 if(agu){const S=agu===1?0:15000,A=d.ar_,g=S?new T.PlaneGeometry(S,S,1,1):new T.PlaneGeometry(A[2],A[3],1,1),px=S?cX:A[0]+A[2]/2,pf=S?cF:A[1]+A[3]/2,m=new T.Mesh(g.rotateX(-PI/2),new T.ShaderMaterial({uniforms:U,transparent:true,defines:agu===1?{CHARCO:1}:{},vertexShader:'varying vec2 w;varying float d;void main(){vec4 l=vec4(position,1.);w=vec2(l.x+'+px.toFixed(1)+',-l.z+'+pf.toFixed(1)+');vec4 m=modelViewMatrix*l;d=-m.z;gl_Position=projectionMatrix*m;}',
  fragmentShader:'precision highp float;varying vec2 w;varying float d;uniform sampler2D tA,tC,tD,rz;uniform vec4 o,ar_;uniform vec3 haze,ey;uniform float fg,time,ng,cal;'+MARH+`
  void main(){vec2 W=w,uv=(w-o.xy)/o.zw,uc=(W-ar_.xy)/ar_.zw;float bo=max(max(-uc.x,uc.x-1.),max(-uc.y,uc.y-1.)),fu=smoothstep(-.04,.02,bo),D=mix(texture2D(tD,clamp(uc,.002,.998)).r*100.,100.,fu),s=D;
   if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){float q=(texture2D(tA,uv).b*255.-128.)/10.;if(q<-.3)discard;s=mix(q,max(D,q),smoothstep(7.,12.,q));}
#ifdef CHARCO
   else if(D<.4)discard;
#endif
   vec3 hondo=cal>.5?vec3(.13,.50,.62):vec3(.10,.47,.72);
   vec3 c=mix(texture2D(tC,clamp(uc,.002,.998)).rgb,hondo,fu);c=mix(mix(vec3(.47,.89,.87),c*1.35+vec3(.05),cal),c,smoothstep(1.2,5.5,s));
   float a=dot(W,vec2(.94,-.34)),b=dot(W,vec2(.34,.94)),k=1.-smoothstep(260.,1000.,d),k2=1.-smoothstep(900.,3200.,d);
   if(cal>.5){float r=n(W*vec2(.16,.5)+vec2(time*.22,time*.10))+n(W*vec2(.3,.8)-vec2(time*.18,0.))*.5,k3=1.-smoothstep(160.,520.,d);c=mix(c,c*1.18+vec3(.05,.08,.09),smoothstep(.98,1.03,r)*.6*k3);c=mix(c,vec3(1.),smoothstep(1.24,1.27,r)*.7*k3);c=mix(c,c*.86,smoothstep(.55,.48,r)*.5*k3);
    float f1=.42+.20*sin(time*1.2+n(W*.4)*7.),e=max(fwidth(s),.04);c=mix(c,vec3(1.),(1.-smoothstep(f1,f1+e,s))*.85);float f2=f1+1.2+.3*sin(time+W.y*.3);c=mix(c,c*1.2+vec3(.08),.6*(1.-smoothstep(.08,.08+e,abs(s-f2)))*k3);}
   else{
   float sw=sin(a*.17+n(W*.016)*7.-time*.95),r=n(vec2(a*.20-time*.55,b*.065))+.5*n(vec2(a*.52-time*.9,b*.21+time*.12));
   c*=1.+.055*sw*k2;c=mix(c,c*1.10+vec3(.03,.06,.06),smoothstep(.98,1.03,r)*.75*k);c=mix(c,c*.90,smoothstep(.56,.50,r)*.55*k);
   c=mix(c,vec3(1.),smoothstep(1.20,1.24,r+.05*sw)*smoothstep(14.,45.,s)*.85*(1.-smoothstep(500.,1700.,d)));
   vec2 v=normalize(w-ey.xz*vec2(1.,-1.));float gl=pow(max(dot(v,vec2(-.819,-.574)),0.),14.),ch=n(vec2(a*2.1-time*1.7,b*.95))*n(vec2(b*1.7+time*.8,a*1.2));c=mix(c,vec3(1.,.985,.90),gl*(.10+.80*smoothstep(.40,.46,ch)*(1.-smoothstep(300.,2600.,d)))+gl*.20*smoothstep(500.,2600.,d));
   float L=10.,R=24.,ph=s/L+time*.19+n(W*.03)*1.5+n(W*.011)*2.4,fr=fract(ph),id=floor(ph),lz=n(W*.55+vec2(time*.12,0.))*.6+n(W*1.7-vec2(0.,time*.2))*.4;
   float br=smoothstep(.30,.58,n(vec2(b*.03+id*7.3,id*3.1+a*.012)))*(1.-smoothstep(R*.55,R,s))*smoothstep(.4,2.5,s),ca=smoothstep(0.,.09,fr)*(1.-smoothstep(.16,.62,fr)),fre=smoothstep(0.,.05,fr)*(1.-smoothstep(.07,.15,fr));
   c=mix(c,vec3(.62,.94,.90),br*ca*.45*k2);c=mix(c,vec3(1.),br*(fre+ca*.72*smoothstep(.44,.60,lz))*.85*(1.-smoothstep(900.,2600.,d)));
   float f1=.75+.55*sin(time*.85+n(W*.07)*8.)+1.1*n(W*.45),e=max(fwidth(s),.05);c=mix(c,vec3(1.),(1.-smoothstep(f1,f1+.35+e,s))*.96);c=mix(c,vec3(1.),smoothstep(.50,.62,lz)*(1.-smoothstep(1.5,7.,s))*.75*k2);}
   if(ng>.5)c*=vec3(.13,.19,.34);${MARZE}gl_FragColor=vec4(c,smoothstep(-.3,-.06,s));}`}));m.position.set(px,hz+.03,-pf);m.frustumCulled=false;m.renderOrder=.8;root.add(m);an.push(e=>{if(e)U.ey.value.copy(e)})}
 /* ---- casas de verdad, con su planta */
 {const Z={},wl=n_===6?['#fdf3df','#f4e2c4','#efe0cf']:['#fbf3e2','#efe2c9','#ffffff','#f7f1e6','#dcd0bb'],rf=n_===6?[['#c4663f','#e08a5c'],['#c4663f','#e08a5c'],['#b9532f','#d77a4d']]:[['#76818b','#9aa6b0'],['#b5623f','#d58a60'],['#6b6058','#8f8378']],hip=new T.CylinderGeometry(.40,.72,1,4).rotateY(PI/4).translate(0,.5,0);
  for(const[X,F,a,b,h,r,k]of d.ca){const D=Math.hypot(Math.max(X0-X,0,X-X1),Math.max(F0-F,0,F-F1));let y=1e9;for(const u of[-1,1])for(const v of[-1,1])y=Math.min(y,at(X+u*a/2*Math.cos(r)-v*b/2*Math.sin(r),F+u*a/2*Math.sin(r)+v*b/2*Math.cos(r)));if(agu)y=Math.max(y,hz+.5);const L=Z[(X/260|0)+','+(F/260|0)]??=[],top=at(X,F)+h*.72,H=Math.max(2.8,top-y+.4),q=Q(X,F,r,y-.4),w=wl[rnd()*wl.length|0],[c0,c1]=rf[k];
   L.push(q([bx,w],[0,0,0],[a,H,b]));if(a*b>1400)L.push(q([bx,'#e9e4d8','#ffffff'],[0,H,0],[a+.8,.5,b+.8]));else L.push(q([hip,c0,c1],[0,H-.05,0],[a*1.04+.8,Math.min(4,b*.36),b*1.04+.8]));
   if(D<260&&b>4.5){const n=Math.max(1,Math.min(D<120?10:5,a/(D<120?4:6)|0)),m=D<120?Math.max(1,Math.min(4,b/4.4|0)):0;for(const h2 of H>7.2?[H-2.5,H-5.7]:[H-2.5]){for(let i=0;i<n;i++)L.push(q([bx,'#3f6f86','#a9dcea'],[(i-(n-1)/2)*(a/n),h2,0],[1.4,1.5,b+.14]));for(let i=0;i<m;i++)L.push(q([bx,'#3f6f86','#a9dcea'],[0,h2,(i-(m-1)/2)*(b/m)],[a+.14,1.5,1.4]))}if(a<60)L.push(q([bx,'#b99a7c','#cdb294'],[a*.30,H,b*.1],[1.1,Math.min(4,b*.36)+.9,1.0]))}}
  for(const k in Z)pon(Z[k])}
 /* ---- bosque de lejos */
 {const t=atob(d.bo),n=t.length/6,g=i=>{const v=t.charCodeAt(i)|t.charCodeAt(i+1)<<8;return v>32767?v-65536:v},Z={};for(let i=0;i<n;i++){const X=g(i*6)/10,F=g(i*6+2)/10,v=g(i*6+4)&65535;(Z[(X/230|0)+','+(F/230|0)]??=[]).push([X,F,(v&255)/20,(v>>8)/4])}
  const co=n_===4||n_===14,cs=co?['#2f5a3c','#386648','#2a5038','#44704a']:n_===9?['#c9622e','#e0a33a','#a8492c','#7d8f42','#d98436','#8f9a45']:['#3f6b3c','#4a7a45','#587f42','#45703a','#64914c','#38603a'],ge=co?new T.ConeGeometry(1,2.5,6):farG;for(const k in Z){const l=Z[k],m=inst(ge,vMat,l,([X,F,r,h])=>{pos(X,F,at(X,F)+h*(co?.75:.55),rnd()*6,1);O.scale.set(co?r*.62:r,co?h*.75:Math.max(3,h*.62),co?r*.62:r)},(q,c)=>c.set(cs[rnd()*cs.length|0]).offsetHSL(0,0,(rnd()-.5)*.05)),c=l.reduce((a,q)=>[a[0]+q[0]/l.length,a[1]+q[1]/l.length],[0,0]);
   m.frustumCulled=true;m.geometry=ge.clone();if(co)colV(m.geometry);m.geometry.boundingSphere=new T.Sphere(new T.Vector3(c[0],at(c[0],c[1])+6,-c[1]),210)}}
 muVida(d,f,root,at,{an,O,J,I1,oc,cy,bx,Q,pon,inst,pos,y_,U,hz,cX,cF,X0,X1,F0,F1,K,n_});return an}
/* color blanco por vértice, para las geometrías sin pintar */
const colV=g=>{const n=g.attributes.position.count,a=new Float32Array(n*3).fill(1);g.setAttribute('color',new T.BufferAttribute(a,3));return g};
