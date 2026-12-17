s=open('v01.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90])
    s=s.replace(a,b)
# ---------- física con relieve, hoyo y bandera ----------
a=s.index("function step(b,h){");z=s.index("const run=b=>{")
s=s[:a]+r'''/* b.gnd(f,r) da el terreno en ese punto {h,hf,hr,mu,e}. Sin él, campo llano. b.cup = [f,r] del hoyo. */
const CR=.075,dot=(a,c)=>a[0]*c[0]+a[1]*c[1]+a[2]*c[2];
function step(b,h){
 b.ev=null;b.t+=h;
 if(b.mode==='air'){
  const a=acc(b.v,b.w,b.ax),m=b.v.map((x,i)=>x+a[i]*h/2),a2=acc(m,b.w,b.ax);
  for(let i=0;i<3;i++){b.p[i]+=m[i]*h;b.v[i]+=a2[i]*h}
  b.w*=1-h/24;if(b.p[1]>b.apex)b.apex=b.p[1];
  const g=b.gnd?b.gnd(b.p[0],b.p[2]):{h:0,hf:0,hr:0,e:1};
  if(b.p[1]<=g.h){
   const l=Math.hypot(g.hf,1,g.hr),n=[-g.hf/l,1/l,-g.hr/l],vn=-dot(b.v,n);
   if(vn>0){
    if(!b.bounces)b.carry=Math.hypot(b.p[0],b.p[2]);
    b.bounces++;b.p[1]=g.h;
    const t=b.v.map((x,i)=>x+n[i]*vn),e=Math.max(.14,.46-.011*vn)*g.e,vt=Math.hypot(t[0],t[1],t[2])||1e-6;
    const q=(vt*.66*(g.e<.3?.35:1)-.24*b.w*R*b.ax[2])/vt;
    b.v=t.map((x,i)=>x*q+n[i]*vn*e);b.w*=.4;b.ev={type:'bounce',vn,sand:g.e<.3};
    if(vn*e<.7){b.v[1]=0;b.mode='roll'}
   }
  }
 }else if(b.mode==='roll'){
  const g=b.gnd?b.gnd(b.p[0],b.p[2]):{h:0,hf:0,hr:0,mu:b.mu},hold=Math.hypot(g.hf,g.hr)<=g.mu,d=g.mu*G*h;
  let s=Math.hypot(b.v[0],b.v[2]);
  if(s<=d&&hold){b.v=[0,0,0];b.mode='stop';b.ev={type:'stop'}}
  else{b.v[0]-=G*g.hf*h;b.v[2]-=G*g.hr*h;s=Math.hypot(b.v[0],b.v[2]);const q=s>d?(s-d)/s:0;b.v[0]*=q;b.v[2]*=q;b.p[0]+=b.v[0]*h;b.p[2]+=b.v[2]*h;
   if(b.gnd)b.p[1]=b.gnd(b.p[0],b.p[2]).h}
 }
 if(b.cup&&(b.mode==='air'||b.mode==='roll'))cupTest(b);
 return b}
/* Cae si llega despacio y centrada; si entra de refilón, corbata. Con bandera, puede pegar en el palo. */
function cupTest(b){
 const dx=b.cup[0]-b.p[0],dz=b.cup[1]-b.p[2],d=Math.hypot(dx,dz);
 if(d<(b.near??1e9)){b.near=d;b.nearP=[b.p[0],b.p[2]]}
 if(d>1){b.al=1;return}
 const s=Math.hypot(b.v[0],b.v[2])||1e-6,hg=b.p[1]-(b.gnd?b.gnd(b.p[0],b.p[2]).h:0),al=(dx*b.v[0]+dz*b.v[2])/s,off=Math.abs(dx*b.v[2]-dz*b.v[0])/s;
 if(b.pole&&!b.poled&&hg<1.9&&off<.045&&al<=0&&b.al>0&&s>2){b.poled=1;b.v[0]*=-.14;b.v[2]*=-.14;b.v[1]*=.3;b.w*=.2;b.p[0]=b.cup[0]-b.v[0]*.005;b.p[2]=b.cup[1]-b.v[2]*.005;b.ev={type:'pole'}}
 b.al=al;
 if(d>=CR||hg>.03)return;
 const k=off/CR,sp=Math.hypot(b.v[0],b.v[2]);
 if(sp<2.5*(1-k*k)+.25){b.mode='hole';b.v=[0,0,0];b.p[0]=b.cup[0];b.p[2]=b.cup[1];b.ev={type:'hole'}}
 else if(!b.lip){b.lip=1;
  if(k>.4){const a=Math.sign(b.v[0]*dz-b.v[2]*dx)*.75*k,c=Math.cos(a),n=Math.sin(a),f=b.v[0],q=b.v[2];b.v[0]=(f*c-q*n)*.7;b.v[2]=(f*n+q*c)*.7;b.ev={type:'lip'}}
  else{b.v[0]*=.86;b.v[2]*=.86;b.ev={type:'hop'}}}}
const over=b=>b.mode==='stop'||b.mode==='hole';
'''+s[z:]
r("while(b.mode!=='stop'&&n++<9000)step(b,1/240)","while(!over(b)&&n++<12000)step(b,1/240);b.mode==='hole'||(b.mode='stop')")
r("const launch=(o,green)=>",r'''/* ---------- Greens: x,y relativos al centro, y hacia el fondo. Alturas en metros ---------- */
const bl=(x,y,k)=>{const a=Math.atan2(y,x);return 1+.1*Math.sin(2*a+k)+.06*Math.sin(3*a+2*k)},bump=(x,y,s)=>Math.exp(-(x*x+y*y)/s),
 ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const GR={
 putt:{c:[0,40],R:9.5,z:(x,y)=>.34+.015*y+.005*x+.1*bump(x+3.4,y-1.2,17)-.1*bump(x-3.2,y+2.2,15)+.04*bump(x-4.5,y-5,10)},
 chip:{c:[0,40],R:9,z:(x,y)=>.42+.016*y-.009*x+.09*bump(x-2.5,y-3,15)-.07*bump(x+3,y+1.5,13),sand:[8.6,-8.4,3.1]}};
const rr=(g,X,F)=>{const x=X-g.c[0],y=F-g.c[1];return Math.hypot(x,y)/(g.R*bl(x,y,.6))};
const sq=(g,X,F)=>{if(!g.sand)return 9;const x=X-g.c[0]-g.sand[0],y=F-g.c[1]-g.sand[1];return Math.hypot(x,y)/(g.sand[2]*bl(x,y,2.1))};
const H=(g,X,F)=>{if(!g)return 0;const q=rr(g,X,F);if(q>2.2)return 0;return g.z(X-g.c[0],F-g.c[1])*(1-ss(1.1,2,q))-.42*(1-ss(.45,1.08,sq(g,X,F)))};
const grad=(g,X,F,e=.06)=>[(H(g,X+e,F)-H(g,X-e,F))/(2*e),(H(g,X,F+e)-H(g,X,F-e))/(2*e)];
const surf=(g,X,F)=>{if(sq(g,X,F)<1)return'sand';const q=rr(g,X,F);return q<1?'green':q<1.12?'fringe':'rough'};
const SMU={green:.066,fringe:.12,rough:.24,sand:.9},SE={green:1,fringe:.9,rough:.75,sand:.12};
/* terreno visto desde la bola: x,f,a = posición y rumbo en el campo */
const terrain=(g,x,f,a)=>{const c=Math.cos(a),s=Math.sin(a),h0=H(g,x,f);return(pf,pr)=>{const X=x+pr*c+pf*s,F=f-pr*s+pf*c,d=grad(g,X,F),k=surf(g,X,F);return{h:H(g,X,F)-h0,hf:d[0]*s+d[1]*c,hr:d[0]*c-d[1]*s,mu:SMU[k],e:SE[k]}}};
const launch=(o,green)=>''')
r("return{CLUBS,shot,launch,step,run,YD,MPH,MU}","return{CLUBS,shot,launch,step,run,over,YD,MPH,MU,CR,GR,H,grad,surf,rr,terrain}")
open('p1.html','w').write(s)
