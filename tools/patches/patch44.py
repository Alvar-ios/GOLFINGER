s=open('v28.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b)
fn=r'''/* trineo de Papá Noel con renos, en lugar del globo (se ve de fondo) */
let SLG=null;const SLL=[];
function xmSleigh(){for(const c of balloon.children)c.visible=false;const g=new T.Group(),R='#d8343a',Au='#ffc93c',Br='#8b5a35',ol=.12;
 const P=(geo,c,x,y,z,sx=1,sy=1,sz=1,p=g)=>{const m=part(geo,c,p,ol);m.position.set(x,y,z);m.scale.set(sx,sy,sz);return m};
 const B=new T.BoxGeometry(1,1,1),S=new T.SphereGeometry(1,14,10),Cy=new T.CylinderGeometry(1,1,1,14);
 P(B,R,0,0,0,5,1.9,2.6);P(B,R,-2.3,1.3,0,1,2.4,2.6);const cu=P(Cy,R,2.5,.55,0,.95,2.6,.95);cu.rotation.x=Math.PI/2;P(B,Au,0,1,0,5.2,.28,2.75);
 for(const z of[-1.1,1.1]){P(B,Au,.2,-1.45,z,6.4,.25,.25);const k=P(new T.TorusGeometry(.6,.13,6,12,Math.PI),Au,3.4,-.85,z);k.rotation.z=-Math.PI/2;P(B,Au,-1.6,-1.05,z,.22,.8,.22);P(B,Au,1.6,-1.05,z,.22,.8,.22)}
 P(S,'#8a5a3c',-1.6,1.9,0,1.15,1.05,1.05);P(S,R,-.3,1.8,0,1.05,1.1,1);P(S,'#f3b98c',-.15,3.05,0,.55,.55,.55);P(S,'#fffdf6',.15,2.75,0,.45,.5,.5);
 const h=P(new T.ConeGeometry(.55,1.2,12),R,-.25,3.75,0);h.rotation.z=.35;P(S,'#fffdf6',-.5,4.35,0,.2,.2,.2);P(B,'#fffdf6',-.2,3.4,0,1.2,.22,1.2);
 for(let i=0;i<3;i++){const r=new T.Group();g.add(r);r.position.set(7+i*4.4,.9+i*.35,0);
  P(S,Br,0,0,0,1.5,.7,.62,r);P(S,Br,1.35,.85,0,.42,.42,.4,r);P(S,'#6b4026',1.75,.72,0,.26,.2,.2,r);P(B,Br,1.0,.45,0,.5,.8,.3,r);P(S,'#fffdf6',-1.45,.15,0,.22,.22,.22,r);
  for(const z of[-.18,.18]){const a=P(B,'#5a3a24',1.25,1.55,z,.1,.8,.1,r);a.rotation.z=-.4;const a2=P(B,'#5a3a24',1.45,1.75,z,.45,.08,.08,r);a2.rotation.z=.5}
  for(const[x,z]of[[.8,-.3],[.8,.3],[-.8,-.3],[-.8,.3]]){const L=new T.Group();L.position.set(x,-.35,z);r.add(L);P(B,Br,0,-.55,0,.18,1.1,.18,L);SLL.push([L,x>0?0:Math.PI,i])}}
 P(B,Au,7.6,1.35,0,12.5,.07,.07);
 g.scale.setScalar(1.35);g.position.y=-6;balloon.add(g);SLG=g}
'''
rep("function xmTick(){",fn+"function xmTick(){if(SLG){SLG.position.x=Math.sin(clock*.25)*7;SLG.rotation.z=Math.sin(clock*1.1)*.05;SLG.position.y=-6+Math.sin(clock*1.7)*.8;for(const[L,p,i]of SLL)L.rotation.z=Math.sin(clock*7+p+i*.9)*.6}")
rep("balloon.position.set(-62,58,-250)}","balloon.position.set(-62,58,-250)}if(XM)xmSleigh();")
open('index.html','w',encoding='utf-8').write(s);print('ok')
