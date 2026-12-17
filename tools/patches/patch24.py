s=open('p23.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
r(',set:0,wind:1',',wind:1')
r(' <div id="eqV"></div>\n','')
r('<div class="dots" id="eqC" role="group" aria-label="Color de los palos"></div>','<small id="eqC"></small>')
cut('#eqV{position','#eqG{display','')
r("#eqF #eqY{height:48px;","#eqF small{font-size:14px;line-height:1.25;flex:1}#eqF #eqY{height:48px;")
r("#eqW[hidden],#eqK[hidden],#eqV[hidden]{display:none}","#eqW[hidden],#eqK[hidden]{display:none}")
r("overflow:auto}#eqV{right:min(414px,52%)}}","overflow:auto}}")
for a,b in [("wood:{n:'Maderas',i:[0,1,2],","wood:{n:'Maderas',i:0,w:'driver',t:'Driver, madera 3 e híbrido.',"),("iron:{n:'Hierros',i:[3,4,5,6],","iron:{n:'Hierros',i:4,w:'hierro 7',t:'Hierros 5, 7, 8 y 9.',"),("wedge:{n:'Wedges',i:[7,8],","wedge:{n:'Wedges',i:8,w:'sand',t:'Pitching y sand.',"),("putt:{n:'Putter',i:[9],","putt:{n:'Putter',i:9,w:'putter',t:'',")]: r(a,b)
r("rust:['Rusty','La cara sin cromar agarra más: más spin y unos metros menos.']","rust:['Rusty','La cara sin cromar agarra algo más: un poco más de spin y unos metros menos.']")
r("COLS=['Coral','Negro y oro','Cobre'],","")
r("$('eqV').hidden=w||EQ[GE].i.length<2;","")
cut("$('eqV').innerHTML=e.i.map","if(GE==='putt')","")
r("[num(D(f[0]))+' '+U(),'Vuelo']","[num(D(f[0]))+' '+U(),'Vuelo '+e.w]") if 0 else None
cut("$('eqC').innerHTML=COLS.map","}\n eqLay()}","$('eqC').innerHTML=GE==='putt'?'':e.t+'<br>Datos del '+e.w+'.'")
cut("function eqLay(){","function eqShow(","""function eqLay(){const q=$('eqP').getBoundingClientRect(),land=q.left>W*.35,fw=(land?q.left:W)/H,fh=(land?H-30:q.top-66)/H;geA=Math.min(fw,fh)*.536;geD=land?2.7:1.36/(Math.max(160,q.top-8)/H)/.849;geK=land?[(W-q.left)/2,0]:[0,(H-q.top)/2-(GE==='ropa'?18:26)]}
""")
r("geK=0,geD=3.35;","geK=0,geD=3.35,geA=.2,geN=0;")
r("if(g!=='ropa'){geI=i??(EQ[g].i.includes(geI)?geI:EQ[g].i[0]);cfg.club=geI}","if(g!=='ropa'){geI=EQ[g].i;cfg.club=geI}geN=0;")
r("[hands,grip,...arms,...shoes].forEach(o=>o.visible=w);eqUI()}","[hands,grip,...arms,...shoes].forEach(o=>o.visible=w);stage.visible=!w;eqUI()}")
r("function eqClose(){GE=0;","function eqClose(){GE=0;stage.visible=false;")
r("else if(d.i){tock();eqShow(GE,+d.i)}","");r("else if(d.c){cfg.set=+d.c;tone(520,780,.07,.14,'triangle');eqShow(GE,geI);save()}","")
# vitrina: la cabeza flota delante de un disco y va enseñando sus lados
cut(" else{const a=.35+Math.sin(clock*.45)*1.15"," const k=now?1:"," else{eqStage(p,l)}\n")
r("cam.fov=w?pt?46:34:30;","cam.fov=w?pt?46:34:30;if(!w){cam.position.copy(p);cam.lookAt(l);geC.copy(p);geL.copy(l)}")
r("function eqOpen(){","""const stage=new T.Group();scene.add(stage);stage.visible=false;{const a=new T.Mesh(new T.CircleGeometry(1.045,64),new T.MeshBasicMaterial({color:INK,fog:false})),b=new T.Mesh(new T.CircleGeometry(1,64),new T.MeshBasicMaterial({color:'#fdf1d0',fog:false})),c=new T.Mesh(new T.CircleGeometry(.80,64),new T.MeshBasicMaterial({color:'#fffaf0',fog:false}));b.position.z=.002;c.position.z=.004;stage.add(a,b,c)}
/* lados que se enseñan: [desde dónde se mira, qué queda arriba], en ejes de la cabeza (x punta, y arriba, -z cara) */
const VW={wood:[[[.04,1,.10],[1,0,0]],[[.30,-1,.42],[1,0,.1]],[[.72,.50,.62],[0,1,0]],[[.30,.34,-1],[0,1,0]]],wedge:[[[-.08,-.66,1],[.20,-1,0]],[[.02,1,.04],[1,0,0]],[[1,.10,.30],[0,1,0]],[[.22,.50,-1],[0,1,0]]],iron:[[[-.08,-.34,1],[.18,-1,0]],[[.02,1,.04],[1,0,0]],[[1,.10,.30],[0,1,0]],[[.22,.42,-1],[0,1,0]]],putt:[[[.42,.62,1],[0,1,0]],[[0,1,.03],[1,0,0]],[[.34,.30,-1],[0,1,0]]]},sQ=([v,u])=>{const z=V(...v).normalize(),x=V(...u).cross(z).normalize(),y=z.clone().cross(x);return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z)).invert()};
function eqStage(p,l){const c=club(),M=MOD[c.id],kd=c.kind,L=VW[kd],t=(clock-geT)/2.9+geN,i=Math.floor(t),f=ease(clamp((t-i-.70)/.30)),q=sQ(L[i%L.length]).slerp(sQ(L[(i+1)%L.length]),f);q.premultiply(cR.setFromAxisAngle(V(0,1,0),Math.sin(clock*.9)*.16)).premultiply(cR.setFromAxisAngle(V(1,0,0),Math.sin(clock*.7+1)*.08));
 const C=V(0,1.5,0),o=kd==='wood'?V(-.012,M.H*.45,M.B*.42):kd==='putt'?V(-.006,.026,.018):V(-.008,.046,-.030),D=(kd==='wood'?.318:kd==='putt'?.300:.232)/geA;head.quaternion.copy(q);head.position.copy(C).sub(o.applyQuaternion(q));const n=M.neck.clone().applyQuaternion(q).add(head.position);between(shaft,n,n.clone().addScaledVector(M.ax.clone().applyQuaternion(q),1.1));
 const h=.06;p.set(0,C.y+h,D);l.copy(C);stage.position.set(0,C.y-h*.45,-.42);stage.scale.setScalar(geA*(D+.42)*.455);stage.lookAt(p)}
function eqOpen(){""")
r("m=MOD[id]={g,sh:'graph',W:w,B:back}","m=MOD[id]={g,sh:'graph',W:w,B:back,H:h}")
r("$('eqp').onclick=e=>{","cv.addEventListener('pointerdown',()=>{if(GE&&GE!=='ropa'){geN=Math.floor((clock-geT)/2.9+geN)+.72-(clock-geT)/2.9;if(geN<0)geN+=12}});\n$('eqp').onclick=e=>{")
open('p24.html','w').write(s)
