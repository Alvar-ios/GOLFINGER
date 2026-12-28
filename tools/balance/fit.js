// Recupera velocidad, ángulo, spin e inclinación de cada golpe real a partir de su vuelo
const fs=require('fs'),R=.02135,M=.0459,GR=9.81,K=.5*1.2*Math.PI*R*R/M,D2=Math.PI/180;
const D=JSON.parse(fs.readFileSync('rep.json'));
const sim=(q,ts,out)=>{ // q: v,la,rumbo,krpm,inclinación,viento X, viento F. Ejes: f=F, u=arriba, r=X
 const[v,la,hd,kr,ti,wx,wf]=q,cl=Math.cos(la*D2),ch=Math.cos(hd),sh=Math.sin(hd);let x=0,y=0,z=0,vx=v*cl*sh,vy=v*Math.sin(la*D2),vz=v*cl*ch,w=kr*1000*2*Math.PI/60;
 const c=Math.cos(ti*D2),s=Math.sin(ti*D2),af=-sh*c,au=-s,ar=ch*c,h=1/80,dk=Math.pow(1-1/240/24,3);let t=0,i=0;
 const A=[0,0,0],acc=(vx,vy,vz,y)=>{const k=Math.min(1.25,Math.pow(Math.max(.6,y+1)/10,.16)),r=vx-wx*k,f=vz-wf*k,u=vy,V=Math.hypot(r,u,f)||1e-6,S=Math.min(.6,w*R/V),Cd=.212+.25*S,Cl=.36*(1-Math.exp(-6*S)),a=K*V;
  A[2]=-a*Cd*f+a*Cl*(au*r-ar*u);A[1]=-a*Cd*u+a*Cl*(ar*f-af*r)-GR;A[0]=-a*Cd*r+a*Cl*(af*u-au*f)};
 while(i<ts.length){acc(vx,vy,vz,y);const a0=A[0],a1=A[1],a2=A[2];
  while(i<ts.length&&ts[i]<=t+h+1e-9){const f=ts[i]-t;out[i*3]=x+vx*f+a0*f*f/2;out[i*3+1]=y+vy*f+a1*f*f/2;out[i*3+2]=z+vz*f+a2*f*f/2;i++}
  const mx=vx+a0*h/2,my=vy+a1*h/2,mz=vz+a2*h/2;acc(mx,my,mz,y);x+=mx*h;y+=my*h;z+=mz*h;vx+=A[0]*h;vy+=A[1]*h;vz+=A[2]*h;w*=dk;t+=h}
 return out};
let SG=1;
function solve(A,b){const n=b.length;for(let i=0;i<n;i++){let p=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;[A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]];for(let j=i+1;j<n;j++){const f=A[j][i]/A[i][i];for(let k=i;k<n;k++)A[j][k]-=f*A[i][k];b[j]-=f*b[i]}}const x=Array(n);for(let i=n-1;i>=0;i--){let s=b[i];for(let k=i+1;k<n;k++)s-=A[i][k]*x[k];x[i]=s/A[i][i]}return x}
const V0=[63,58,53,50,46,43.5,40.5,36.5,25.4],L0=[13.2,12.6,13.6,14.8,18.2,20.8,23.8,27.5,35],S0=[3.36,3.8,4.8,6,7.6,8.5,9.2,9.7,9.6];
function fit(c,p){const n=p.length/4,T=[],P=[];let end=n;
 for(let i=1;i<n-1;i++){const a=(p[i*4+3]-p[i*4-1])/(p[i*4]-p[i*4-4]),b=(p[i*4+7]-p[i*4+3])/(p[i*4+4]-p[i*4]);if(a<-.5&&b-a>Math.max(2.2,.3*-a)&&i>1){end=i;break}}
 const m=end-1;if(m<6)return null;const st=Math.max(1,Math.floor(m/11));for(let i=1;i<=m;i+=st){T.push(p[i*4]/100);P.push((p[i*4+1]-p[1])/100,(p[i*4+3]-p[3])/100,(p[i*4+2]-p[2])/100)}
 const dx=P[0],dz=P[2],dy=P[1],t0=T[0],vh=Math.hypot(dx,dz)/t0;let q=[Math.hypot(vh,dy/t0)*1.03,Math.atan2(dy,Math.hypot(dx,dz))/D2,Math.atan2(dx,dz),S0[c]*.9,0,0,0],lam=1e-2;
 const N=P.length,o=new Float64Array(N),o2=new Float64Array(N),dq=[.05,.05,.001,.05,.5,.3,.3];let e=1e18;const er=q=>{sim(q,T,o);let s=0;for(let i=0;i<N;i++)s+=(o[i]-P[i])**2;const pr=((q[4])/25)**2*.02+((q[5])/8)**2*.02+((q[6])/8)**2*.02+((q[3]-S0[c]*.85)/2)**2*.01;return s+pr};
 e=er(q);
 for(let it=0;it<22;it++){sim(q,T,o);const r=Float64Array.from(o,(x,i)=>x-P[i]),J=[];for(let k=0;k<7;k++){const z=q.slice();z[k]+=dq[k];sim(z,T,o2);J.push(Float64Array.from(o2,(x,i)=>(x-o[i])/dq[k]))}
  const A=[],b=[];for(let i=0;i<7;i++){A.push([]);for(let j=0;j<7;j++){let s=0;for(let k=0;k<N;k++)s+=J[i][k]*J[j][k];A[i].push(s)}let s=0;for(let k=0;k<N;k++)s-=J[i][k]*r[k];b.push(s)}
  const pw=[0,0,0,.01/4,.02/625,.02/64,.02/64],pm=[0,0,0,S0[c]*.85,0,0,0];for(let i=0;i<7;i++){A[i][i]+=pw[i];b[i]-=pw[i]*(q[i]-pm[i])}
  let ok=0;for(let tr=0;tr<5;tr++){const A2=A.map((r,i)=>r.map((x,j)=>i===j?x*(1+lam)+1e-9:x)),d=solve(A2,b.slice()),z=q.map((x,i)=>x+d[i]);z[3]=Math.max(.3,Math.min(14,z[3]));z[4]=Math.max(-60,Math.min(60,z[4]));z[1]=Math.max(1,Math.min(65,z[1]));const e2=er(z);if(e2<e){ok=e-e2>1e-6*e;q=z;e=e2;lam*=.3;break}lam*=5}if(!ok)break}
 return{q,e:Math.sqrt(e/N),n:N/3,la:P[N-2],ld:[P[N-3],P[N-1]]}}
if(require.main===module){
 // comprobación con golpes del propio motor
 const G=require('./phys.js');for(const[c,sp,ti,wn]of[[0,3360,0,null],[4,7600,10,null],[0,2700,-8,[6,3]],[8,9600,5,null]]){const b=G.launch({v:V0[c],la:L0[c],dir:2,rpm:sp,tilt:ti},false);if(wn)b.wind=wn;const p=[0,0,0,0];let t=0;while(!b.bounces&&t<12){for(let k=0;k<7;k++)G.step(b,1/240);if(b.bounces)break;p.push(b.t*100,b.p[2]*100,b.p[0]*100,b.p[1]*100)}p.push(b.t*100+50,0,0,900);
  {const f=fit(c,p.map(Math.round));console.log(c,sp,ti,wn,f.q.map(x=>+x.toFixed(2)).join(' '),'err',f.e.toFixed(3))}}
 }
module.exports={fit,D,V0,L0,S0,set:s=>SG=s};
