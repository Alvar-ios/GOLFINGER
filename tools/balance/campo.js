const fs=require('fs'),M=require('./modelo.js'),{G}=M,HY=JSON.parse(fs.readFileSync('hoyos.json')),E=JSON.parse(fs.readFileSync('E.json')),TL={};
const tile=k=>TL[k]??=(()=>{const d=JSON.parse(fs.readFileSync(`tl/${k}.json`));return{f:G.course(d,new Uint8Array(fs.readFileSync(`tl/${k}.bin`)))}})();
const KN=[.5,1,1.5,2.5,4,6,9,13,18,30,45,65,90,120,150,190,240,310,420,560].map(Math.log),L={green:'g',fringe:'f',fairway:'f',tee:'t',semi:'s',rough:'r',sand:'b',ice:'f',path:'f',stone:'r'};
const ex=(m,k,d)=>{const w=E[m+(L[k]||'f')]||E[m+'f'],x=Math.log(Math.max(d,.4));let i=1;while(i<KN.length-1&&x>KN[i])i++;const t=Math.max(0,Math.min(1,(x-KN[i-1])/(KN[i]-KN[i-1])));return w[i-1]*(1-t)+w[i]*t};
const viento=()=>{const v=Math.min(30,15*Math.sqrt(-Math.log(1-M.rnd()*.985)))/3.6,a=M.rnd()*6.283;return[v*Math.cos(a),v*Math.sin(a)]};
// un golpe desde (x,f) con rumbo a; devuelve golpes esperados después
function pega(hn,m,pin,st,k,a,o,w,c){const g=tile(HY[hn][0]);if(HY[hn][0]==='A')g.f.h16=hn===16?1:0;if(o.whiff)return{e:1+ex(m,k,Math.hypot(st[0]-pin[0],st[1]-pin[1])),d:0};
 const h=G.hash(st[0],st[1]),nest=k==='rough'?.04+.9*h:k==='sand'?.04+.3*h:.3;G.contact(o,c,k,nest,1);
 const b=G.launch(o,false);b.gnd=G.terrain(g,st[0],st[1],a);const q=b.gnd(0,0);o.la;const dx=pin[0]-st[0],df=pin[1]-st[1],ca=Math.cos(a),sa=Math.sin(a);b.cup=[dx*sa+df*ca,dx*ca-df*sa];b.pole=1;if(w)b.wind=w;let n=0;while(!G.over(b)&&n++<9000)G.step(b,b.mode==='air'&&!b.bounces&&b.p[1]>3?1/90:1/240);
 if(b.mode==='hole')return{e:0,d:0,k:'in'};const X=st[0]+b.p[2]*ca+b.p[0]*sa,F=st[1]-b.p[2]*sa+b.p[0]*ca;let kk=g.f.surf(X,F),D=Math.hypot(X-pin[0],F-pin[1]);
 if(g.f.out(X,F))return{e:1+ex(m,k,Math.hypot(dx,df)),d:D,k:'ob',b};
 if(kk==='water'||b.mode==='water'){const p=b.dry||[0,0],x=st[0]+p[1]*ca+p[0]*sa,f=st[1]-p[1]*sa+p[0]*ca;return{e:1+ex(m,'rough',Math.hypot(x-pin[0],f-pin[1])),d:D,k:'water',b}}
 return{e:ex(m,kk,D),d:D,k:kk,b}}
module.exports={M,G,ex,pega,viento,tile,HY};
