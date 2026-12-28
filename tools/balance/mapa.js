const fs=require('fs'),G=require('./phys.js'),S=JSON.parse(fs.readFileSync('sh.json')),H={};const gr={1:['A','B','C','D','E'],2:['P','Q','R'],3:['KN','KM','KK','KL']},T={};
for(const l of Object.values(gr))for(const k of l)T[k]=G.course(JSON.parse(fs.readFileSync(`tl/${k}.json`)),new Uint8Array(fs.readFileSync(`tl/${k}.bin`)));
const by={};for(const s of S)if(!s.x)(by[s.h]??=[]).push(s);
for(const h in by){const g=h<100?1:h<200?2:3;let b=[0];for(const k of gr[g]){const l=by[h].slice(0,120);let n=0;for(const s of l){try{if(T[k].surf(s.st[0],s.st[1])===s.k)n++;if(T[k].surf(s.pin[0],s.pin[1])==='green')n++}catch(e){}}n/=2*l.length;if(n>b[0])b=[n,k]}H[h]=[b[1],0,+b[0].toFixed(2)]}
fs.writeFileSync('hoyos.json',JSON.stringify(H));console.log(Object.entries(H).map(([a,b])=>a+b[0]+b[2]).join(' '))
