// Modelo de jugador: ruido del dedo -> path y strike, ajustado a lo que hacen los jugadores de verdad
const G=require('./phys.js'),fs=require('fs');
const ASSIST={mid:{path:.5,dead:2.5,tol:.4},real:{path:.9,dead:.5,tol:.22}};
let sd=1;const rnd=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296},ga=()=>{let u=0;while(!u)u=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*rnd())};
const seed=s=>{sd=s>>>0;for(let i=0;i<5;i++)rnd()};
const cl=(x,a,b)=>Math.max(a,Math.min(b,x));
// J: {as, my, sy, mr, sr, ms, ss, tl}  y: desvío del dedo; r: ángulo en bruto; s: velocidad; tl: colas
const gesto=(J)=>{const A=ASSIST[J.as],k=rnd()<.12?J.tl:1,y=J.my+J.sy*ga()*k,raw=J.mr+J.sr*ga()*k+y*J.co,path=cl(Math.sign(raw)*Math.max(0,Math.abs(raw)-A.dead)*A.path,-16,16);return{path,strike:-y/A.tol,sp:J.ms+J.ss*ga()}};
const high=(J,sp,lr,sc)=>{const g=(rnd()+rnd()+rnd()-1.5)/1.5,k=J.as==='real'?1.4:1;return cl(g*.42*k-(sc?cl(lr,-.6,.6)*.7:cl(sp-1,-.35,.5)*1.1),-1,1)};
const golpe=(J,c,bs=1)=>{const g=gesto(J),o=G.shot(c,bs,Math.max(.2,g.sp),g.path,g.strike,1);if(o.whiff)return o;return G.high(o,c,high(J,g.sp))};
module.exports={G,J:null,ASSIST,rnd,ga,seed,cl,gesto,high,golpe};
if(require.main===module){
 const O=JSON.parse(fs.readFileSync('disp.json')),pq=(a,q)=>{a.sort((x,y)=>x-y);return q.map(p=>a[Math.min(a.length-1,Math.floor(p/100*a.length))])},res={};
 const sim=(J,fam,v,n=700)=>{G.equip(fam==='dr'?'wood':'iron',v);const cs=fam==='dr'?[0]:[3,4,5,6],T=[],V=[];seed(7);for(let i=0;i<n;i++){const c=G.CLUBS[cs[i%cs.length]],o=golpe(J,c);if(o.whiff||o.shank){T.push(0);V.push(.5);continue}T.push(o.tilt);V.push(o.v/c.vmax)}return{t:pq(T,[5,10,25,50,75,90,95]),v:pq(V,[5,10,25,50,75,90])}};
 const err=(J,g)=>{let e=0;for(const[f,v,w]of[['dr','std',1],['ir','cav',.6]]){const o=O[g+'_'+f+'_'+v];if(!o)continue;const s=sim(J,f,v);o.tilt.forEach((x,i)=>e+=w*((x-s.t[i])/4)**2*(i==0||i==6?.5:1));o.v.forEach((x,i)=>e+=w*((x-s.v[i])/.02)**2*(i==0?.5:1))}return e};
 for(const g of['midA','midB','realA','realB']){const as=g.slice(0,-1);let b=[1e9];for(let t=0;t<2600;t++){let J;if(t<900||b[0]>1e8)J={as,my:(Math.random()-.5)*.12,sy:.02+.22*Math.random(),mr:(Math.random()-.5)*8,sr:.5+9*Math.random(),ms:.95+.35*Math.random(),ss:.01+.15*Math.random(),tl:1+2*Math.random(),co:(Math.random()-.5)*30};else{J={...b[1]};for(const k of Object.keys(J))if(k!=='as'&&Math.random()<.5)J[k]*=1+.25*(Math.random()-.5);if(Math.random()<.3)J.my+=.01*(Math.random()-.5),J.mr+=.6*(Math.random()-.5),J.co+=3*(Math.random()-.5)}const e=err(J,g);if(e<b[0])b=[e,J]}
  res[g]=b[1];console.log(g,b[0].toFixed(1),Object.entries(b[1]).map(([k,v])=>k+':'+(+v).toFixed(3)).join(' '));for(const[f,v]of[['dr','std'],['dr','low'],['dr','max'],['ir','cav'],['ir','pd']]){const o=O[g+'_'+f+'_'+v];if(!o)continue;const s=sim(b[1],f,v,2000);console.log('  ',f,v,'real',o.tilt.join(' '),'|',o.v.join(' '));console.log('        modelo',s.t.map(x=>x.toFixed(1)).join(' '),'|',s.v.map(x=>x.toFixed(3)).join(' '))}}
 fs.writeFileSync('jug.json',JSON.stringify(res))}
