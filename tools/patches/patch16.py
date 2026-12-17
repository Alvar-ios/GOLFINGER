import re
s=open('p15.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- palos: fuera las esferas y las cajas
a=s.index("const heads={};\n{let g=heads.wood=");b=s.index("const PIV=V(-.55,1.35,0)");s=s[:a]+s[b:]
r("let thMax=.5,bpos_=0",open('clubs2.js').read()+"buildClubs(setN=cfg.set||0);\nlet thMax=.5,bpos_=0")
r("const h=at(RAD,t);h.z+=REST;h.x+=lat;h.y=Math.max(.002,h.y)+gy(h.x*cfg.hand,h.z)+(c.tee&&Math.abs(t)<.25?.012:0);","const h=at(RAD,t),M=MOD[c.id];h.z+=REST;h.x+=lat;h.y=Math.max(.002,h.y)+gy(h.x*cfg.hand,h.z)+(c.tee&&onTee()?.026*clamp(1.6-Math.abs(t)*3):0);")
i=s.index("head.position.copy(h);head.rotation.set(-t*.8,0,0);");j=s.index("between(shaft,neck,ha);",i)
s=s[:i]+"""head.position.copy(h);
 /* cabeza y varilla son una pieza: la cabeza gira con la varilla y además se abre al subir y se cierra al pasar la bola */
 const neck=V(0,0,0),dir=ha.clone().sub(h).sub(M.neck).normalize();for(let i=0;i<3;i++){cQ.setFromUnitVectors(M.ax,dir).premultiply(cR.setFromAxisAngle(dir,-t*(c.kind==='putt'?.12:.55)));neck.copy(M.neck).applyQuaternion(cQ).add(h);dir.copy(ha).sub(neck).normalize()}
 head.quaternion.copy(cQ);const g0=ha.clone().addScaledVector(dir,-.16);
 """+s[j:]
r("function poseClub(x,lat,lag){","const cQ=new T.Quaternion(),cR=new T.Quaternion();\nfunction poseClub(x,lat,lag){")
r("for(const k in heads)heads[k].visible=k===(c.kind==='putt'?'putt':c.kind==='wood'?'wood':'iron');const s=c.id==='DR'?1:c.id==='3W'?.86:c.id==='HY'?.76:1;heads.wood.scale.setScalar(s);","if(setN!==cfg.set){setN=cfg.set;buildClubs(setN)}for(const k in MOD)MOD[k].g.visible=k===c.id;shaft.material=shaftT[MOD[c.id].sh];")
r("hBlob.scale.set(.075,.06,1);","{const k=club().kind;hBlob.scale.set(k==='wood'?MOD[club().id].W*1.02:.078,k==='wood'?MOD[club().id].B*.62:k==='putt'?.07:.036,1);hBlob.position.z+=(k==='wood'?MOD[club().id].B*.45:k==='putt'?.02:-.022)}")
open('p16.html','w').write(s)
