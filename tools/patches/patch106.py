# patch106: las flechas del suelo, algo más pequeñas; al subir el palo se quedan tenues y en cuanto sale la bola desaparecen
s=open('/home/claude/golf/v106.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)
# la misma receta (relleno y contorno sin solaparse) para cualquier forma
rep("const puntaG=(()=>{const P=[[0,.68],[-.37,-.42],[0,-.2],[.37,-.42]],n=4,fuera=","const forma=(P,r0,w0)=>{const n=P.length,fuera=")
rep("const o=red(fuera(.09),.17,new T.Shape());o.holes.push(red(P,.1,new T.Path()));return[new T.ShapeGeometry(red(P,.1,new T.Shape()),4),new T.ShapeGeometry(o,4)].map(g=>g.rotateX(-Math.PI/2))})();","const o=red(fuera(w0),r0+w0*.8,new T.Shape());o.holes.push(red(P,r0,new T.Path()));return[new T.ShapeGeometry(red(P,r0,new T.Shape()),5),new T.ShapeGeometry(o,5)].map(g=>g.rotateX(-Math.PI/2))},puntaG=forma([[0,.68],[-.37,-.42],[0,-.2],[.37,-.42]],.1,.09),galonG=forma([[0,.52],[-.66,-.14],[-.46,-.36],[0,.10],[.46,-.36],[.66,-.14]],.13,.12);")
rep("co=new T.CircleGeometry(1.62,20).rotateX(-Math.PI/2),g=chvG(.17),go=chvG(.29);","co=new T.RingGeometry(.97,1.6,20).rotateX(-Math.PI/2),[g,go]=galonG;")
rep("guide.chv.push(pon(g,go,-.35-i*.115,.135))","guide.chv.push(pon(g,go,-.35-i*.105,.112))")
rep("pon(cg,co,-.80-i*.15,.0175-i*.0006)","pon(cg,co,-.76-i*.15,.0160-i*.0006)");rep("pon(cg,co,.24+i*.15,.0175-i*.0006)","pon(cg,co,.24+i*.15,.0160-i*.0006)")
rep("guide.visible=!!cfg.guide&&!mn&&S.ph!=='aim'&&S.ph!=='rp';if(guide.visible){","guide.visible=!!cfg.guide&&!mn&&S.ph!=='aim'&&S.ph!=='rp'&&!(S.ph==='fly'&&kCam>.04);if(guide.visible){const op=S.ph==='addr'&&S.x<.05?1:.4;guide.op=lerp(guide.op??1,op,.16);if(Math.abs(guide.op-guide.o_)>.004||guide.o_===undefined){guide.o_=guide.op;guide.children.forEach(m=>m.material.opacity=guide.op*(m.fl?1:.92))}")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
