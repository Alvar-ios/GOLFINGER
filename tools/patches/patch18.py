s=open('v10.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- hoyo con borde, pared, fondo y palo de verdad
i=s.index("/* Cae si llega despacio y centrada; si entra de refilón, corbata.");j=s.index("const over=b=>b.mode==='stop'")
s=s[:i]+"""/* ---------- El hoyo ----------
   Cerca del hoyo la bola deja de ser un punto: es una esfera que toca la hierba, el canto del borde, la pared, el fondo y el palo.
   No hay ninguna regla de «entra o no entra»: cae si la gravedad la baja lo bastante antes de llegar al otro lado.
   De ahí salen solas la corbata, el golpe en la pared de atrás, la vuelta por dentro y el rebote en el fondo. */
const RC=.0285,CD=.14,RP=.012; /* radio de la bola, fondo del hoyo y radio del palo, a la escala de este hoyo */
function cupIn(b,y){const g=b.gnd?b.gnd(...b.cup):FLAT;b.cg=g;b.mode='cup';b.low=9;b.crossed=0;b.W=(b.W||[0,0,0]).map(x=>x*R/RC);b.cy=RC+y;b.h0=Math.atan2(b.v[2],b.v[0]);b.s0=Math.hypot(b.v[0],b.v[2])}
const plane=(b,g)=>g.h+g.hf*(b.p[0]-b.cup[0])+g.hr*(b.p[2]-b.cup[1]);
function cupStep(b,h){
 const g=b.cg,N=8,t=h/N,v=b.v;let top=0,part='',floor=0;
 /* choque con una superficie de normal n: rebota, roza y cambia de giro */
 const hit=(n,pen,e,mu,name)=>{b.p[0]+=n[0]*pen;b.cy+=n[1]*pen;b.p[2]+=n[2]*pen;const vn=dot(v,n);if(vn>=0)return;
  const q=vn<-.14?e/(1-.12*vn):0,J=-(1+q)*vn;for(let i=0;i<3;i++)v[i]+=J*n[i];
  const arm=n.map(x=>-RC*x),w=cross(b.W,arm),k=dot(v,n),c=v.map((x,i)=>x-k*n[i]+w[i]),C=len(c);if(C>1e-5){const j=Math.min(mu*J,2/7*C),d=c.map(x=>-j*x/C),a=cross(n,d);for(let i=0;i<3;i++){v[i]+=d[i];b.W[i]-=2.5/RC*a[i]}}
  if(-vn>top){top=-vn;part=name}};
 for(let i=0;i<N;i++){
  v[0]-=G*g.hf*t;v[1]-=G*t;v[2]-=G*g.hr*t;b.p[0]+=v[0]*t;b.cy+=v[1]*t;b.p[2]+=v[2]*t;
  let x=b.p[0]-b.cup[0],z=b.p[2]-b.cup[1],d=Math.hypot(x,z)||1e-6;const ux=x/d,uz=z/d;
  if(d>=CR&&b.cy>0){if(b.cy<RC){hit([0,1,0],RC-b.cy,.3,SURF.green.slide,'');const s=Math.hypot(v[0],v[2]),q=SURF.green.roll*G*t;
     if(s<=q*1.5&&Math.hypot(g.hf,g.hr)<=SURF.green.roll){b.v=[0,0,0];b.mode='stop';b.ev={type:b.crossed?'lip':'stop'};if(b.crossed)b.lip=1;break}v[0]*=1-q/s;v[2]*=1-q/s}}
  else{if(d<CR-.006)b.crossed=1;
   if(b.cy>=0){const a=d-CR,L=Math.hypot(a,b.cy)||1e-6;if(L<RC)hit([a/L*ux,b.cy/L,a/L*uz],RC-L,.32,.30,'rim')}
   else if(d>CR-RC)hit([-ux,0,-uz],d-CR+RC,.42,.28,'wall');
   if(b.cy<RC-CD){floor=1;hit([0,1,0],RC-CD-b.cy,.52,.4,'floor');const s=Math.hypot(v[0],v[2]),q=.42*G*t;if(s>0){v[0]*=Math.max(0,1-q/s);v[2]*=Math.max(0,1-q/s)}b.W=b.W.map(w=>w*(1-5*t))}}
  if(b.pole&&b.cy>RC-CD-.01){x=b.p[0]-b.cup[0];z=b.p[2]-b.cup[1];d=Math.hypot(x,z)||1e-6;if(d<RC+RP)hit([x/d,0,z/d],RC+RP-d,.16,.2,'pole')}
  b.low=Math.min(b.low,b.cy)}
 const d=Math.hypot(b.p[0]-b.cup[0],b.p[2]-b.cup[1]),s=len(b.v);b.p[1]=plane(b,g)+b.cy-RC;b.w=len(b.W);b.slip=0;
 if(d<(b.near??1e9)){b.near=d;b.nearP=[b.p[0],b.p[2]]}
 if(b.mode!=='cup')return;
 if(!b.in&&b.cy<-RC*.9&&v[1]*v[1]<2*G*(RC-b.cy)){b.in=b.t;b.ev={type:'hole',vn:top,s:b.s0}}
 else if(top>.16)b.ev={type:'cup',vn:top,part};
 if(b.in){if((floor&&s<.07)||b.t-b.in>1.7){b.v=[0,0,0];b.W=[0,0,0];b.w=0;b.mode='hole';b.p[1]=plane(b,g)-CD}return}
 if(d>CR+RC*2.2&&(b.cy>RC*.98)){ /* ha salido: vuelve a rodar, o vuela si ha saltado */
  const tn=Math.abs(Math.atan2(Math.sin(Math.atan2(v[2],v[0])-b.h0),Math.cos(Math.atan2(v[2],v[0])-b.h0)));
  if(b.crossed){b.ev={type:b.low<RC*.62||tn>.22?'lip':'hop',turn:tn};b.lip=1}
  b.W=b.W.map(x=>x*RC/R);b.w=len(b.W);b.al=-1;
  if(b.cy>RC+.004||v[1]>.12){b.mode='air';b.bounces=Math.max(1,b.bounces);b.ax=b.w>1?b.W.map(x=>x/b.w):[0,0,1]}else{v[1]=0;b.mode='roll';b.p[1]=b.gnd?b.gnd(b.p[0],b.p[2]).h:0}}}
function cupTest(b){
 const dx=b.cup[0]-b.p[0],dz=b.cup[1]-b.p[2],d=Math.hypot(dx,dz);
 if(d<(b.near??1e9)){b.near=d;b.nearP=[b.p[0],b.p[2]]}
 if(d>1){b.al=1;return}
 const s=Math.hypot(b.v[0],b.v[2])||1e-6,al=(dx*b.v[0]+dz*b.v[2])/s,off=Math.abs(dx*b.v[2]-dz*b.v[0])/s;
 if(b.mode==='roll'){if(d<CR+RC*2&&al>0)cupIn(b,0);b.al=al;return}
 const hg=b.p[1]-(b.gnd?b.gnd(b.p[0],b.p[2]).h:0);
 if(b.pole&&!b.poled&&hg<1.9&&off<.045&&al<=0&&b.al>0&&s>2){b.poled=1;b.v[0]*=-.14;b.v[2]*=-.14;b.v[1]*=.3;b.w*=.2;b.W=b.W.map(x=>x*.2);b.p[0]=b.cup[0]-b.v[0]/s*.045;b.p[2]=b.cup[1]-b.v[2]/s*.045;b.ev={type:'pole'}}
 b.al=al}
"""+s[j:]
r(" if(b.cup&&(b.mode==='air'||b.mode==='roll'))cupTest(b);"," else if(b.mode==='cup'){cupStep(b,h);return b}\n if(b.cup&&(b.mode==='air'||b.mode==='roll'))cupTest(b);")
# bajando del aire directa al hoyo
r("  if(g&&b.p[1]<=g.h){\n   const land","""  if(g&&b.cup&&b.p[1]<=g.h&&b.v[1]<0){const k=Math.min(h,(g.h-b.p[1])/-b.v[1]),x=b.p[0]-b.v[0]*k,z=b.p[2]-b.v[2]*k;
   if(Math.hypot(x-b.cup[0],z-b.cup[1])<CR){if(!b.bounces){b.carry=Math.hypot(x,z);b.land={k:g.k,vn:-b.v[1],spin:b.w*60/6.2832,p:[x,z]};b.bounces=1}b.p[0]=x;b.p[1]=g.h;b.p[2]=z;cupIn(b,0);return b}}
  if(g&&b.p[1]<=g.h){
   const land""")
# ---------- el suelo no es una mesa: cada sitio bota un poco distinto, siempre igual en el mismo punto
for k,v in dict(green='.006',fringe='.012',fairway='.022',semi='.045',rough='.085',sand='.05').items():
    import re
    s,n=re.subn(r"(\n "+k+r":\s*\{e:[^}]*)\}",r"\1,bump:"+v+"}",s,count=1);assert n==1,k
r(" let vn=-dot(b.v,n);if(vn<=0)return 0;"," if(m.bump){const a=hash(Math.round(b.p[0]*9),Math.round(b.p[2]*9))*6.283,q=m.bump*(.3+.7*hash(Math.round(b.p[2]*9)+7,Math.round(b.p[0]*9)));n=[n[0]+Math.cos(a)*q,n[1],n[2]+Math.sin(a)*q];const t=len(n);n=n.map(x=>x/t)}\n let vn=-dot(b.v,n);if(vn<=0)return 0;")
r("return{high,windNew,","return{RC,CD,cupIn,high,windNew,")
open('p18.html','w').write(s)
