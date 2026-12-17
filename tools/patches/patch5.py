s=open('v03.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,z,n):
    global s
    i=s.index(a);j=s.index(z,i);s=s[:i]+n+s[j:]
r("w:rpm*2*Math.PI/60,\n  ax:[0,-Math.sin(t),Math.cos(t)],mode","w:rpm*2*Math.PI/60,\n  ax:[0,-Math.sin(t),Math.cos(t)],W:null,mode")
cut("/* b.gnd(f,r) da el terreno","/* Cae si llega despacio","""/* ---------- Bola contra suelo ----------
   e: rebote · mu: agarre de la cara de la hierba en el bote · soft: cuánto se hunde el suelo y frena (cráter)
   keep: velocidad que deja pasar la hierba o la arena · hop: por debajo de ese salto ya rueda · roll: rodadura · slide: fricción mientras patina con spin */
const SURF={
 green:  {e:1,   mu:.46,soft:.85,keep:.96,hop:.80,roll:.066,slide:.34},
 fringe: {e:.95, mu:.44,soft:.85,keep:.93,hop:.95,roll:.12, slide:.40},
 tee:    {e:1,   mu:.42,soft:.60,keep:.93,hop:1.0,roll:.15, slide:.40},
 fairway:{e:1,   mu:.40,soft:.60,keep:.92,hop:1.1,roll:.17, slide:.40},
 semi:   {e:.80, mu:.36,soft:.90,keep:.80,hop:1.2,roll:.27, slide:.45},
 rough:  {e:.55, mu:.30,soft:1.1,keep:.56,hop:1.4,roll:.50, slide:.55},
 sand:   {e:.16, mu:.55,soft:1.6,keep:.22,hop:1.5,roll:.90, slide:.80},
 path:   {e:1.50,mu:.22,soft:0,  keep:.97,hop:.45,roll:.07, slide:.22},
 stone:  {e:1.35,mu:.25,soft:0,  keep:.86,hop:.60,roll:.35, slide:.30,rugged:1},
 water:  {e:.1,  mu:.1, soft:0,  keep:.1, hop:1,  roll:9,   slide:1}};
const dot=(a,c)=>a[0]*c[0]+a[1]*c[1]+a[2]*c[2],cross=(a,c)=>[a[1]*c[2]-a[2]*c[1],a[2]*c[0]-a[0]*c[2],a[0]*c[1]-a[1]*c[0]],len=a=>Math.hypot(a[0],a[1],a[2]);
/* ojo: en [f,u,r] el producto vectorial directo cumple f×u=r, u×r=f, r×f=u */
const CR=.075,FLAT={h:0,hf:0,hr:0,k:'fairway'},KEEPSPIN=.70,BITE=1.7; /* cuánto del spin teórico se gasta en cada bote: menos de 1 deja spin para el segundo. BITE exagera un poco el agarre para que se note */
const hash=(a,b)=>{const x=Math.sin(a*127.1+b*311.7)*43758.5453;return x-Math.floor(x)};
/* Bote: el suelo blando se hunde e inclina la superficie contra la bola; la fricción iguala bola y suelo
   hasta donde da el agarre. Con backspin el punto de contacto va hacia delante y la bola frena, muerde o vuelve. */
function bounce(b,g){
 const m=SURF[g.k]||SURF.fairway,l=Math.hypot(g.hf,1,g.hr);let n=[-g.hf/l,1/l,-g.hr/l];
 if(m.rugged){const a=hash(b.p[0],b.p[2])*6.283,q=.10+.26*hash(b.p[2],b.p[0]);n=[n[0]+Math.cos(a)*q,n[1],n[2]+Math.sin(a)*q];const t=len(n);n=n.map(x=>x/t)}
 let vn=-dot(b.v,n);if(vn<=0)return 0;
 let vt=b.v.map((x,i)=>x+n[i]*vn);const s=len(b.v),T=len(vt)||1e-6,phi=Math.atan2(T,vn),v0=vn;
 if(m.soft){const th=Math.min(phi*.75,.269*m.soft*Math.min(1.35,s/18.6)*(phi/.775)),c=Math.cos(th),q=Math.sin(th);n=n.map((x,i)=>x*c-vt[i]/T*q);vn=-dot(b.v,n);vt=b.v.map((x,i)=>x+n[i]*vn)}
 const e=Math.min(.78,(vn<20?.51-.0375*vn+.000903*vn*vn:.12)*m.e),arm=n.map(x=>-R*x),w=cross(b.W,arm).map(x=>x*BITE),vc=vt.map((x,i)=>x+w[i]),C=len(vc)||1e-6;
 const j=Math.min(2/7*C,m.mu*(1+e)*vn),dv=vc.map(x=>-j*x/C),t=cross(n,dv);
 b.v=vt.map((x,i)=>(x+dv[i])*m.keep+n[i]*e*vn);b.W=b.W.map((x,i)=>x-2.5/R*t[i]*KEEPSPIN);
 if(m.keep<.9)b.W=b.W.map(x=>x*m.keep);
 const z=[-g.hf/l,1/l,-g.hr/l],up=dot(b.v,z);return{vn:v0,up,bite:j,skid:C}}
/* b.gnd(f,r) da el terreno en ese punto {h,hf,hr,k}. Sin él, calle llana. b.cup = [f,r] del hoyo. */
function step(b,h){
 b.ev=null;b.t+=h;if(!b.W)b.W=b.mode==='roll'?[b.v[2]/R,0,-b.v[0]/R]:b.ax.map(x=>x*b.w); /* el putt sale ya rodando */
 if(b.mode==='air'){
  const a=acc(b.v,b.w,b.ax),m=b.v.map((x,i)=>x+a[i]*h/2),a2=acc(m,b.w,b.ax);
  for(let i=0;i<3;i++){b.p[i]+=m[i]*h;b.v[i]+=a2[i]*h}
  b.w*=1-h/24;b.W=b.ax.map(x=>x*b.w);if(b.p[1]>b.apex)b.apex=b.p[1];
  if(b.gnd&&b.gnd.wet&&(b.n=(b.n|0)+1)%5===0&&!b.gnd.wet(b.p[0],b.p[2]))b.dry=[b.p[0],b.p[2]];
  const g=b.gnd?b.gnd.y&&b.p[1]>b.gnd.y(b.p[0],b.p[2])?null:b.gnd(b.p[0],b.p[2]):FLAT;
  if(g&&g.k==='water'&&b.p[1]<=g.h){if(!b.bounces)b.carry=Math.hypot(b.p[0],b.p[2]);b.p[1]=g.h;b.ev={type:'water',vn:-b.v[1]};b.v=[0,0,0];b.mode='water';return b}
  if(g&&b.p[1]<=g.h){
   const land=-b.v[1],o=bounce(b,g);
   if(o){
    if(!b.bounces){b.carry=Math.hypot(b.p[0],b.p[2]);b.land={k:g.k,vn:land,spin:b.w*60/6.2832}}
    b.bounces++;b.p[1]=g.h;b.w=len(b.W);b.ax=b.w>1?b.W.map(x=>x/b.w):[0,0,1];
    b.ev={type:'bounce',vn:o.vn,k:g.k,sand:g.k==='sand',bite:o.bite,back:b.v[0]<-.25};
    if(g.k==='sand')b.plug=Math.max(b.plug||0,land);
    if(o.up<(SURF[g.k]||SURF.fairway).hop){b.v[1]=0;b.mode='roll'}
   }else b.p[1]=g.h
  }
 }else if(b.mode==='roll'){
  const g=b.gnd?b.gnd(b.p[0],b.p[2]):FLAT,m=SURF[g.k]||SURF.fairway,mu=b.gnd?m.roll:b.mu,hold=Math.hypot(g.hf,g.hr)<=mu,d=mu*G*h;
  /* contacto patinando: el spin que queda empuja, frena o tuerce la bola hasta que rueda limpia */
  const cf=b.v[0]+R*b.W[2],cr=b.v[2]-R*b.W[0],C=Math.hypot(cf,cr);let s=Math.hypot(b.v[0],b.v[2]);
  if(C>.06){const j=Math.min(m.slide*G*h,2/7*C),a=-j*cf/C,q=-j*cr/C;b.v[0]+=a;b.v[2]+=q;b.W[2]+=2.5/R*a;b.W[0]-=2.5/R*q;b.slip=C;s=Math.hypot(b.v[0],b.v[2])}
  else{b.slip=0;b.W[2]=-b.v[0]/R;b.W[0]=b.v[2]/R}
  b.W[1]*=1-2*h;
  if(s<=d&&hold&&C<=.25){b.v=[0,0,0];b.mode='stop';b.ev={type:'stop'}}
  else{b.v[0]-=G*g.hf*h;b.v[2]-=G*g.hr*h;s=Math.hypot(b.v[0],b.v[2]);const k=C>.06?.35:1,q=s>d*k?(s-d*k)/s:0;b.v[0]*=q;b.v[2]*=q;b.p[0]+=b.v[0]*h;b.p[2]+=b.v[2]*h;
   if(b.gnd){const t=b.gnd(b.p[0],b.p[2]);b.p[1]=t.h;if(t.k==='water'){b.ev={type:'water',vn:s};b.v=[0,0,0];b.mode='water'}else if(b.gnd.wet)b.dry=[b.p[0],b.p[2]]}}
  b.w=len(b.W)
 }
 if(b.cup&&(b.mode==='air'||b.mode==='roll'))cupTest(b);
 return b}
""")
r("b.v[1]*=.3;b.w*=.2;","b.v[1]*=.3;b.w*=.2;b.W=b.W.map(x=>x*.2);")
# ---------- contacto palo-bola por sitio y golpe corto ----------
r("const launch=(o,green)=>newBall(","""const launch=(o,green)=>""" if False else "const launch=(o,green)=>newBall(")
cut("const SMU={green","/* terreno visto desde la bola","""/* ---------- Palo contra bola según el sitio ----------
   d = cómo ha quedado la bola: 0 alta sobre la hierba, 1 hundida o enterrada. x = 0 driver … 1 sand */
const face=(c,k,d=.4)=>{const x=CLUBS.indexOf(c)/8,mix=(a,b)=>a+(b-a)*d;
 if(c.kind==='putt')return{v:k==='green'||k==='fringe'?1:.8,s:1,la:0,pull:0};
 if(k==='semi')return{v:.97,s:.80,la:.6,pull:0};
 if(k==='rough')return{v:1-mix(.02,.34)*(1.3-.62*x),s:mix(.50,.30),la:mix(2.2,-1.5)+x*2,pull:mix(0,4.2)*(1.2-.7*x)};
 if(k==='sand')return c.id==='SW'?{v:mix(.90,.56),s:mix(.85,.15),la:mix(7,-5),pull:0}:c.kind==='wedge'?{v:mix(.82,.44),s:mix(.75,.15),la:mix(4,-4),pull:0}:{v:mix(.90,.42)*(c.kind==='wood'?.88:1),s:mix(.80,.2),la:mix(0,-5),pull:0};
 if(k==='stone')return{v:.88,s:1.05,la:-4.5,pull:(d-.5)*9};
 if(k==='path')return{v:.97,s:1.12,la:-2,pull:0};
 return{v:1,s:k==='green'?1.06:k==='fringe'?.95:1,la:0,pull:0}};
function contact(o,c,k,d,hand=1){const f=face(c,k,d),q=Math.min(1.2,o.strike*o.strike);
 o.v*=f.v*(1-q*(k==='sand'?.22:k==='rough'?.12:0));o.rpm*=f.s;o.la+=f.la;o.dir-=f.pull*hand;o.lie=k;o.nest=d;return o}
/* Golpe corto: manda la longitud de la subida (doble de largo, doble de velocidad de bola).
   lr = ritmo: logaritmo de lo rápido que pasas frente a tu ritmo normal. Dentro de la zona buena no cambia nada.
   Pasarse es un tirón (filo: baja y sin spin); frenarse es una pesada (corta). */
const TEMPO={easy:{w:.16,dead:.34,mis:0},mid:{w:.34,dead:.24,mis:.65},real:{w:.75,dead:.10,mis:1}};
function short(c,bs,lr,path,strike,hand=1,A='mid'){
 const t=TEMPO[A],x=Math.sign(lr)*Math.max(0,Math.abs(lr)-t.dead),o=shot(c,1,1,path,strike,hand);if(o.whiff)return o;
 const p=Math.min(1.06,bs)*Math.exp(Math.max(-.5,Math.min(.25,t.w*x)));o.bs=bs;o.lr=lr;o.sp=Math.exp(lr);o.power=p;o.v*=p;
 if(c.kind==='putt')return o;
 if(!o.shank){o.la+=7*(1-Math.min(1,p));o.rpm=o.rpm*Math.pow(p,.72);
  const thin=Math.min(1,Math.max(0,(lr-.62)/.6))*t.mis,fat=Math.min(1,Math.max(0,(-lr-.62)/.6))*t.mis;
  if(thin){o.la*=1-.5*thin;o.rpm*=1-.7*thin;o.thin=thin}if(fat){o.v*=1-.35*fat;o.rpm*=1-.4*fat;o.fat=fat}}
 return o}
""")
r("[h,gx,gf]=w?[q.lvl(X),0,0]:q.hg(X,F);return{h:h-h0,hf:gx*s+gf*c,hr:gx*c-gf*s,mu:CMU[k],e:CE[k],k}};","[h,gx,gf]=w?[q.lvl(X),0,0]:q.hg(X,F);return{h:h-h0,hf:gx*s+gf*c,hr:gx*c-gf*s,k}};")
i=s.index(" const c=Math.cos(a),s=Math.sin(a),h0=H(g,x,f);return(pf,pr)=>");j=s.index("\n",i)
s=s[:i]+""" const c=Math.cos(a),s=Math.sin(a),h0=H(g,x,f),t=(pf,pr)=>{const X=x+pr*c+pf*s,F=f-pr*s+pf*c,d=grad(g,X,F),k=surf(g,X,F);return{h:H(g,X,F)-h0,hf:d[0]*s+d[1]*c,hr:d[0]*c-d[1]*s,k:k==='rough'?'semi':k}};t.y=(pf,pr)=>H(g,x+pr*c+pf*s,f-pr*s+pf*c)-h0;return t};"""+s[j:]
r("return{course,LIE,CLUBS,shot,","return{course,SURF,TEMPO,face,contact,short,bounce,hash,CLUBS,shot,")
open('p5.html','w').write(s);print(len(s))
