s=open('v61.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# 1) el suelo del range se recorta de verdad en cada bandera (antes solo se pintaba un circulo oscuro)
a='if(distance(w,cp)<.075)discard;'
i=s.index(a);assert s.rfind('uniform vec4 tg[5]',0,i)>i-9000
s=s[:i]+a+'for(int i=0;i<5;i++)if(tg[i].x<9000.&&distance(w,tg[i].xy)<.075)discard;'+s[i+len(a):]
# 2) el hoyo tiene fondo y paredes como el de los greens, y su aro
rep("cup.add(a,r,f);cup.f=f;cup.p=p}","cup.add(a,r,f);cup.f=f;cup.p=p;cup.pit=[a,r]}\nsigns.forEach(sg=>{for(const o of cup.pit)sg.g.add(o.clone())});")
rep("p=part(new T.CylinderGeometry(.1,.1,7,6),'#fffdf6',g);","p=part(new T.CylinderGeometry(.1,.028,7,8),'#fffdf6',g);")
rep("window.lab={","window.lab={ren,scene,cam,signs,")
open('index.html','w',encoding='utf-8').write(s)
