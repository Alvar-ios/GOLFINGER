s=open('v61.html',encoding='utf-8').read()
a="signG.add(g);signs.push({g,c,tx,f,t})});"
assert s.count(a)==1
b="{const hm=(G_,c_,y_)=>{const m=new T.Mesh(G_,new T.MeshBasicMaterial({color:c_,side:T.DoubleSide}));m.rotation.x=-Math.PI/2;m.position.y=y_;return m};g.add(hm(new T.CircleGeometry(.0755,30),'#0b0907',.02),hm(new T.RingGeometry(.075,.092,30),'#fffdf6',.024))}"+a
s=s.replace(a,b)
open('index.html','w',encoding='utf-8').write(s)
