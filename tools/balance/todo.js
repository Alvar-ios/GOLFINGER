// todas las salidas y todos los golpes a green
const F=require('./fam.js'),fs=require('fs'),{S}=F,[,,js,out]=process.argv,V=JSON.parse(fs.readFileSync('final.json'));
for(const kind of['wood','iron'])for(const j of js.split(',')){let b0;for(const k in V[kind]){F.pon(kind,V[kind][k]);const r=kind==='wood'?S.driver(j,14,56,S.T):S.hierro(j,7,24,S.APs);b0??=r.e;fs.appendFileSync(out,[j,k,((r.e-b0)*(kind==='wood'?14:9)).toFixed(2),(r.dist?'dist '+r.dist.toFixed(0)+' calle '+(r.fw*100).toFixed(0):'green '+(r.gr*100).toFixed(0)+' hoyo '+r.near.toFixed(1))].join(' | ')+'\n')}}
