const F=require('./fam.js'),{M,G}=F.C,{J,C}=F,fs=require('fs');
const c=G.CLUBS[9],NS={novato:[.16,.30],arcade:[.15,.28],normal:[.10,.20],experto:[.08,.15],realM:[.15,.24],realB:[.10,.17],realE:[.08,.13]};
const SA={novato:2.9,arcade:2.6,normal:1.6,experto:1.1,realM:2.7,realB:1.6,realE:1.2};
const DS=[[1.2,.22],[2,.17],[3.2,.17],[5,.17],[8,.15],[13,.12]];
const gnd=(f,r)=>({h:0,hf:0,hr:0,k:'green'});
const tiro=(j,D,bs)=>{const g=M.gesto(J[j]),q=NS[j],lr=q[1]*M.ga(),o=G.short(c,Math.max(.02,bs*(1+q[0]*M.ga())),lr,g.path,g.strike,1,J[j].as);if(o.whiff)return D;G.high(o,c,Math.max(-1,Math.min(1,.3*(M.rnd()+M.rnd()+M.rnd()-1.5)/1.5)));o.dir+=SA[j]*M.ga();if(c.g.jit)o.v*=1+c.g.jit*M.ga();const b=G.launch(o,true);b.gnd=gnd;b.cup=[D,0];G.run(b);return b.mode==='hole'?-1:Math.hypot(b.p[0]-D,b.p[2])};
function pt(j,NA=200,NB=2500){let e=0;const mk=[];for(const[D,w]of DS){let best=[9e9];const v0=(()=>{let lo=.02,hi=1.2;for(let i=0;i<18;i++){const m=(lo+hi)/2,o=G.short(c,m,0,0,0,1,'mid'),b=G.launch(o,true);b.gnd=gnd;b.cup=[D,9];G.run(b);b.p[0]<D?lo=m:hi=m}return lo})();
 for(const f of[1.0,1.04,1.08,1.13]){M.seed(5);let s=0;for(let i=0;i<NA;i++){const d=tiro(j,D,v0*f);s+=d<0?1:1+C.ex(J[j].as,'green',d)}if(s<best[0])best=[s,f]}
 M.seed(77);let s=0,m=0;for(let i=0;i<NB;i++){const d=tiro(j,D,v0*best[1]);s+=d<0?1:1+C.ex(J[j].as,'green',d);m+=d<0}e+=w*s/NB;mk.push(Math.round(m/NB*100))}return{e,mk}}
const V=JSON.parse(process.argv[2]);for(const j of process.argv[3].split(',')){let b0;for(const k in V){F.pon('putt',V[k]);const r=pt(j);b0??=r.e;console.log([j,k,((r.e-b0)*18*1.8).toFixed(2),'mete '+r.mk.join('/')].join(' | '))}}
