s=open('p9.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("if(b.land)b.far=Math.max(b.far??-1e9,b.p[0]);","if(b.land&&b.p[0]>(b.far??-1e9)){b.far=b.p[0];b.farP=[b.p[0],b.p[2]]} /* punto más lejano: desde ahí se mide lo que retrocede */")
# zona de campo: los greens de los objetivos se comportan como green y el tee como tee
r("if(G){b.gnd=Golf.terrain(G,P.x,P.f,P.a);b.cup=","if(!G){const c=Math.cos(P.a),q=Math.sin(P.a);b.gnd=(f,e)=>{const X=e*c+f*q,F=f*c-e*q;return{h:0,hf:0,hr:0,k:gU.tg.value.some(t=>Math.hypot(X-t.x,F-t.y)<t.z)?'green':'fairway'}}}\n if(G){b.gnd=Golf.terrain(G,P.x,P.f,P.a);b.cup=")
r(" if(lieOn()&&!res.whiff)lieFx(res,c);"," if(!res.whiff){if(lieOn())lieFx(res,c);else if(zone==='range')Golf.contact(res,c,c.tee?'tee':'fairway',.3,cfg.hand)}")
# mensajes
r("const q=runOut(),n=b.land.spin,k=b.land.k;return k==='sand'||k==='water'?'':q<-.5?` El backspin la trae ${far(-q)} atrás.`:","const q=runOut(),n=b.land.spin,k=b.land.k,h=drawn();return k==='sand'||k==='water'?'':h>.5?` Muerde y el backspin la trae ${far(h)} atrás.`:")
r("const spinSays=()=>","const drawn=()=>b&&b.land&&!b.poled&&b.land.spin>5000&&b.far!=null?b.far-b.p[0]:0;\nconst spinSays=()=>")
r(" if(zone==='range'||res.told)return;"," if(res.told)return;if(zone==='range'){res.told=1;if(!res.keep)res.msg+=spinSays();return}")
# dibujo: flechas en el suelo desde donde muerde hasta la bola
r("/* ---------- Bola ---------- */\nconst BR=","""/* marca del backspin: flechas en el suelo desde donde muerde hasta donde vuelve */
const BKN=36,bkM=new T.InstancedMesh(flow.geometry,new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.95,depthWrite:false}),BKN);bkM.frustumCulled=false;bkM.visible=false;bkM.renderOrder=2;scene.add(bkM);

/* ---------- Bola ---------- */
const BR=""")
r("acc-=1/240;Golf.step(b,1/240);events()}}","""acc-=1/240;Golf.step(b,1/240);events()}
  if(b.land&&!putt()){const h=drawn();if(!b.bk&&h>.45&&b.v[0]<-.1){b.bk=1;word('¡Backspin!');tone(420,960,.24,.08,'triangle');puff('bandpass',3100,.28,.10,1.6)}
   if(cfg.juice&&b.mode==='roll'&&b.slip>2.2&&clock-(b.sk||0)>.06){b.sk=clock;burst(V(b.p[2],b.p[1]+.03,-b.p[0]),2,['#7fce55','#c9f09a','#4ea23c'],1.3,1.1,.028,V(0,0,-1))}}}
 bkM.visible=!!(b&&b.bk&&!I);if(bkM.visible){const[a0,a2]=b.farP,d0=b.p[0]-a0,d2=b.p[2]-a2,L=Math.hypot(d0,d2),z=Math.max(.16,cam.position.distanceTo(ball.position)*.034),n=Math.min(BKN,Math.floor(L/(z*1.25))),an=Math.atan2(-d2,d0);
  for(let i=0;i<BKN;i++){const k=(i+.5)/Math.max(n,1),x=a2+d2*k,y=-(a0+d0*k);pO.rotation.set(0,an,0);pO.position.set(x,i<n?gs(x,y)+.035:0,y);pO.scale.setScalar(i<n?z*(.55+.45*k):0);pO.updateMatrix();bkM.setMatrixAt(i,pO.matrix)}bkM.instanceMatrix.needsUpdate=true}""")
r("spinN.rotation.x+=Math.min(38,air?b.w*.12:sp/.05)*gt*(air||b.slip>.5?-1:1)","const sl=air||b.slip>.5;spinN.rotation.x+=Math.min(38,sl?b.w*.12:sp/.05)*gt*(sl&&b.v[0]>=0?-1:1)")
r("Math.min(ch?(dn?4.2:6):dn?9:15,1.4+f*.5)","Math.min(ch?(dn?4.2:6):dn?b.land&&(b.land.k==='green'||b.land.k==='fringe')?6.2:9:15,1.4+f*.5)")
r("if(b&&!I&&!Golf.over(b)){if(!pts.length","if(b&&!I&&!Golf.over(b)&&!b.bk){if(!pts.length")
r("const q=I?pts:pts.concat([ball.position.clone()])","const q=I||b.bk?pts:pts.concat([ball.position.clone()])")
r('#word.go{animation:pop','@media(min-height:521px){body[data-z=hole] #word{top:min(39%,330px)}}\n#word.go{animation:pop')
r(' cfg.club=c;pose();\n',' cfg.club=c;pose();if(c===8&&max<8&&TB&&bsAt(D)>1){cfg.club=c=7;pose()} /* con lo que retrocede, el sand se quedaría corto */\n')
open('index.html','w').write(s);print(len(s))
