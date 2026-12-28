// Evalúa una variante de palo (parámetros) para los cuatro tipos de jugador
const S=require('./sim.js'),{C,J,T,APs,WE}=S,{M,G,pega,viento}=C,fs=require('fs');
const hash=s=>{let h=0;for(const c of s)h=(h*31+c.charCodeAt(0))|0;return h>>>0};
const N0={carry:1,la:0,spin:1,sweet:0,miss:1,hi:1,work:1,bp:1,core:0,line:1,rw:1,rd:1,jit:0,sc:0,cap:9,mh:0,top:0,ex:0};
const TT=T.slice().sort((a,b)=>hash(a.h+'z'+a.st)-hash(b.h+'z'+b.st)).slice(0,26),AA=APs.slice(0,64);
let num=0;const pon=(kind,p)=>{const id='t'+(num++);G.GEAR[kind][id]={...N0,...p,id};G.equip(kind,id);return id};
const W2=WE.filter(s=>C.HY[s.h]&&Math.hypot(s.st[0]-s.pin[0],s.st[1]-s.pin[1])>14).sort((a,b)=>hash(a.p+a.r+a.h+a.i)-hash(b.p+b.r+b.h+b.i)).slice(0,70);
// golpe corto: el jugador elige la subida que deja la bola en el hoyo y falla en la subida y en el ritmo
const COR={arcade:{sb:.055,sl:.22,lr:0},normal:{sb:.040,sl:.18,lr:0},realM:{sb:.055,sl:.30,lr:0},realB:{sb:.038,sl:.22,lr:0},novato:{sb:.065,sl:.26,lr:0},experto:{sb:.030,sl:.13,lr:0},realE:{sb:.030,sl:.16,lr:0}};
const corto=(j,c,bs)=>{const g=M.gesto(J[j]),q=COR[j],lr=q.sl*M.ga(),o=G.short(c,Math.max(.03,bs*(1+q.sb*1.6*M.ga())),lr,g.path,g.strike,1,J[j].as);return o.whiff?o:G.high(o,c,M.high(J[j],1,lr,1))};
function wedge(j,NA=8,NB=30,TT_=W2){let sum=0,n=0,near=0,back=0;const m=J[j].as;TT_.forEach((t,i)=>{const D=Math.hypot(t.st[0]-t.pin[0],t.st[1]-t.pin[1]),a=Math.atan2(t.pin[0]-t.st[0],t.pin[1]-t.st[1]);let best=[9e9];
 for(const ci of[7,8]){const c=G.CLUBS[ci];const b0=Math.sqrt(D/(c.carry*.9144));if(b0>1.12||b0<.22)continue;for(const f of[.84,.90,.96,1.02,1.08]){const bs=Math.min(1,b0*f);M.seed(100+i);let s=0;for(let k=0;k<NA;k++){const w=viento();s+=pega(t.h,m,t.pin,t.st,t.k,a,corto(j,c,bs),w,c).e}if(s/NA<best[0])best=[s/NA,ci,bs]}}
 if(best[1]===undefined)return;const c=G.CLUBS[best[1]];M.seed(900+i);for(let k=0;k<NB;k++){const w=viento(),r=pega(t.h,m,t.pin,t.st,t.k,a,corto(j,c,best[2]),w,c);sum+=r.e;n++;near+=Math.min(30,r.d);if(r.b&&r.b.far)back+=Math.max(0,r.b.far-r.b.p[0])}});return{e:sum/n,near:near/n,back:back/n}}
module.exports={pon,TT,AA,W2,wedge,corto,COR,S,C,J,M,G,N0,
 ev:(kind,p,j)=>{pon(kind,p);return kind==='wood'?S.driver(j,14,60,TT):kind==='iron'?S.hierro(j,8,30,AA):wedge(j)}};
if(require.main===module){const[,,kind,js,file]=process.argv,V=JSON.parse(fs.readFileSync(file)),mul={wood:14,iron:9,wedge:8}[kind];for(const j of js.split(',')){let b0;for(const k in V){const t=Date.now(),r=module.exports.ev(kind,V[k],j);b0??=r.e;console.log([j,k,((r.e-b0)*mul).toFixed(2),r.dist?'dist '+r.dist.toFixed(0)+' calle '+(r.fw*100).toFixed(0)+' fuera '+(r.out*100).toFixed(1):(r.gr!=null?'green '+(r.gr*100).toFixed(0)+' ':'')+'hoyo '+r.near.toFixed(1)+' ret '+r.back.toFixed(2),((Date.now()-t)/1000).toFixed(0)+'s'].join(' | '))}}}
