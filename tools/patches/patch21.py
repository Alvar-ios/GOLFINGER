s=open('p20.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("set:0,wind:1,cl:{","set:0,wind:1,eq:{wood:'std',iron:'cav',wedge:'chrome',putt:'mallet'},ch:{z:0,zc:'#fffdf6',p:0,pc:'#2c5a86',t:0,tc:'#3f8fe0',g:1,gc:'#fffdf6',s:'#f3b98c'},cl:{")
# ---------- materiales y formas por tipo
r("bronze:steelT('#d9b48a','#8d6646','#b48a62')}","bronze:steelT('#d9b48a','#8d6646','#b48a62'),mirror:steelT('#f3f8fb','#7f95a6','#e2ecf1'),rust:tex(128,128,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#d98a52');g.addColorStop(.5,'#a3542a');g.addColorStop(1,'#c4713d');x.fillStyle=g;x.fillRect(0,0,w,h);let q=5;const R=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<60;i++){x.fillStyle=['#7a3a1c66','#e09a5e55','#5c2a1466','#c0622f66'][i%4];x.beginPath();x.arc(R()*w,R()*h,3+R()*9,0,7);x.fill()}})}")
r("function wood(id,{W:w,back,h,loft,crown,face,ring,neck}){","function wood(id,{W:w,back,h,loft,crown,face,ring,neck,sq=.93,wt}){")
r("let x=w*Math.sign(sx)*Math.pow(Math.abs(sx),.93)*(1+.05*sz);","let x=w*Math.sign(sx)*Math.pow(Math.abs(sx),sq)*(1+.05*sz);")
r(" hosel(m,V(-w*.74,h*.70,zf(-w*.74,h*.6)+.026),neck,.0105,INK,ring);return m}"," if(wt){const q=part(new T.CylinderGeometry(w*.20,w*.22,.016,20),wt,g,.003);q.rotation.x=Math.PI/2-.25;q.position.set(0,h*.34,back-.004);const d=part(new T.CylinderGeometry(w*.10,w*.10,.018,16),INK,g);d.rotation.x=q.rotation.x;d.position.copy(q.position);d.position.z+=.002}\n hosel(m,V(-w*.74,h*.70,zf(-w*.74,h*.6)+.026),neck,.0105,INK,ring);return m}")
r("function iron(id,{loft,len,toe,heel,sole,mat,face,badge,ring,neck,round=0}){","function iron(id,{loft,len,toe,heel,sole,mat,face,badge,ring,neck,round=0,tl=.0078}){")
r("th=v=>lerp(sole,.0078,","th=v=>lerp(sole,tl,")
i=s.index("wood('DR',");j=s.index("wood('3W',",i);k=s.index("wood('HY',",j);e=s.index("const ironFace=",k);f=s.index("iron('5I',",e);z=s.index("for(const k in MOD){MOD[k].g.visible=false;head.add(MOD[k].g)}",f)
import re
def crown(t):
    q=t.index("crown:(x,w,h)=>{");return t[q+6:t.rindex("})")]+""
dr,w3,hy=s[i:j].strip(),s[j:k].strip(),s[k:e].strip()
ge=lambda t:t[t.index("crown:")+6:t.rstrip().rstrip(';').rindex("}})")+1]
new=f"""const E=cfg.eq,CR0={{DR:{ge(dr)},
'3W':{ge(w3)},
HY:{ge(hy)}}};
/* max: cabeza ancha, corona clara con anillo de color detrás · low: compacta, toda de carbono con una flecha fina */
const CRM=(x,w,h)=>{{x.fillStyle=K.a;x.fillRect(0,0,w,h);x.fillStyle=K.b;x.beginPath();x.ellipse(w/2,h*.62,w*.47,h*.545,0,0,7);x.fill();x.fillStyle=K.w;x.beginPath();x.ellipse(w/2,h*.64,w*.45,h*.515,0,0,7);x.fill();x.fillRect(0,h*.62,w,h);x.strokeStyle=K.wl;x.globalAlpha=.30;x.lineWidth=6;for(const q of [.36,.27,.18]){{x.beginPath();x.ellipse(w/2,h*.66,w*q,h*q*1.15,0,Math.PI,6.283);x.stroke()}}x.globalAlpha=1;x.fillStyle=K.a;for(const q of [-1,0,1]){{x.beginPath();x.arc(w*(.5+q*.075),h*.84,q?10:15,0,7);x.fill()}}x.fillStyle=K.a2;x.fillRect(0,h*.95,w,h*.05)}};
const CRL=(x,w,h)=>{{carbon(x,w,0,h,...K.ca);const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#00000066');g.addColorStop(.6,'#00000000');x.fillStyle=g;x.fillRect(0,0,w,h);x.strokeStyle=K.a;x.lineCap='round';x.lineWidth=12;for(const q of [-1,1]){{x.beginPath();x.moveTo(w*(.5+q*.035),h*.74);x.lineTo(w*(.5+q*.30),h*.40);x.stroke()}}x.lineWidth=6;x.strokeStyle=K.b;for(const q of [-1,1]){{x.beginPath();x.moveTo(w*(.5+q*.035),h*.64);x.lineTo(w*(.5+q*.21),h*.41);x.stroke()}}x.fillStyle=K.a;x.fillRect(w*.5-5,h*.80,10,h*.13);x.fillStyle=K.n;x.fillRect(0,h*.955,w,h*.05)}};
const WD={{max:[1.085,1.11,.96,1.5,.80],std:[1,1,1,0,.93],low:[.93,.885,1.045,-1,1.02]}}[E.wood]||[1,1,1,0,.93];
for(const[id,W_,b_,h_,l_,n_,dk]of[['DR',.099,.150,.098,10.5,.030,1],['3W',.084,.112,.070,15,.034,0],['HY',.076,.070,.060,19,.040,0]])wood(id,{{W:W_*WD[0],back:b_*WD[1],h:h_*WD[2],loft:l_+WD[3],sq:WD[4],neck:n_,ring:id==='3W'?K.a:K.b,wt:E.wood==='max'&&id!=='HY'?K.b:0,crown:E.wood==='max'?CRM:E.wood==='low'?CRL:CR0[id],face:(x,w,h)=>grooveF(x,w,h,dk||E.wood==='low'?K.ca[1]:'#c9d6de',dk||E.wood==='low'?K.a:K.n,id==='HY'?6:5)}});
"""
mid=s[e:f]
m1="const FC={steel:"
assert mid.count(m1)==1
mid=mid.replace(m1,"const FC={mirror:['#ffffff','#ccd7df','#6b8090'],rust:['#ffffff','#c9a58c','#57301c'],pd:['#ffffff','#5d6f7e','#dfe8ee'],steel:").replace("IR=fc(K.ir,{n:11,mark:K.a});","BL=E.iron==='blade',PD=E.iron==='pd',im=BL?'mirror':K.ir,IR=fc(BL?'mirror':PD?'pd':K.ir,{n:BL?12:10,mark:K.a}),WM=E.wedge==='rust'?'rust':'mirror';")
assert "WM=" in mid
ir="""for(const[id,l_,n_,t_,e_,s_,k_]of[['5I',24,.142,.082,.046,.028,.050],['7I',32,.139,.088,.047,.030,.052],['8I',36,.137,.091,.048,.031,.053],['9I',40,.135,.094,.048,.032,.054]])iron(id,{loft:l_,len:n_*(BL?.93:PD?1.06:1),toe:t_*(BL?.955:PD?1.02:1),heel:e_,sole:s_*(BL?.66:PD?1.38:1),tl:BL?.0048:PD?.0145:.0078,mat:im,face:ironFace(IR),badge:badge(K.n,K.a,id[0]),ring:BL?K.b:K.a,neck:k_});
iron('PW',{loft:45,len:.135,toe:.100,heel:.048,sole:.034,mat:WM,face:ironFace(fc(WM,{n:12,mark:K.b})),badge:badge(K.n,K.b,'P'),ring:K.b,neck:.056,round:.5});
iron('SW',{loft:55,len:.137,toe:.112,heel:.047,sole:.042,mat:WM,face:ironFace(fc(WM,{n:14,full:1})),badge:badge(K.n,K.b,'S'),ring:'#fffdf6',neck:.056,round:1});
(E.putt==='blade'?putterB:putter)('PT');
"""
s=s[:i]+new+mid+ir+s[z:]
r("/* ---- acabados ---- */","""/* putter de hoja: barra de acero con pesos en punta y talón, repisa baja detrás y una sola línea */
function putterB(id){const g=new T.Group(),m=MOD[id]={g,sh:'steel'},zf=-.0335,bx=(w,h,d,x,y,z,mt,ol)=>{const S=new T.Shape(),q=.006;S.moveTo(-w/2+q,-d/2);S.lineTo(w/2-q,-d/2);S.quadraticCurveTo(w/2,-d/2,w/2,-d/2+q);S.lineTo(w/2,d/2-q);S.quadraticCurveTo(w/2,d/2,w/2-q,d/2);S.lineTo(-w/2+q,d/2);S.quadraticCurveTo(-w/2,d/2,-w/2,d/2-q);S.lineTo(-w/2,-d/2+q);S.quadraticCurveTo(-w/2,-d/2,-w/2+q,-d/2);const E=new T.ExtrudeGeometry(S,{depth:h-.004,bevelEnabled:true,bevelThickness:.002,bevelSize:.0018,bevelSegments:3,curveSegments:8});E.rotateX(Math.PI/2);const a=part(E,mt,g,ol);a.position.set(x,y+h/2-.002,z);return a};
 bx(.172,.040,.017,0,.021,zf+.0115,steel('mirror'),.0036);bx(.172,.016,.046,0,.009,zf+.030,steel('mirror'),.0036);for(const k of [-1,1])bx(.040,.031,.028,k*.066,.0165,zf+.034,steel('mirror'),.003);
 bx(.088,.004,.026,0,.0185,zf+.036,K.pt==='#fffdf6'?K.a:K.pt,0);const l=part(new T.BoxGeometry(.0055,.0014,.028),'#fffdf6',g);l.position.set(0,.0212,zf+.036);const t=part(new T.BoxGeometry(.004,.0014,.014),K.a,g);t.position.set(0,.0420,zf+.0115);
 const F=part(new T.BoxGeometry(.112,.026,.002),toon('#b9c7d1'),g);F.position.set(0,.021,zf+.0008);
 hosel(m,V(-.058,.030,zf+.014),.040,.0095,steel('mirror'),K.b);return m}
/* ---- acabados ---- */""")
# ---------- el jugador
i=s.index("const hands=new T.Group();rig.add(hands);");j=s.index("const PIV=V(-.55,1.35,0)")
s=s[:i]+"""/* ---------- El jugador ----------
   Solo se modela lo que se ve al mirar la bola; el torso aparece en la pantalla de Equipo. cfg.ch guarda prendas y colores */
const hands=new T.Group(),arms=[-1,1].map(()=>new T.Group()),shoes=[-1,1].map(s=>{const g=new T.Group();g.position.set(-.66,0,s*.19);g.rotation.y=s*-.16;return g}),torso=new T.Group();rig.add(hands,...arms,...shoes,torso);torso.visible=false;
const shade=(c,k)=>{const q=new T.Color(c);return'#'+(k<1?q.lerp(new T.Color('#0f2436'),(1-k)*.9):q.lerp(new T.Color('#ffffff'),Math.min(.6,(k-1)*.55))).getHexString()},lum=c=>{const q=new T.Color(c);return q.r*.3+q.g*.6+q.b*.1};
const empty=g=>{for(const c of [...g.children]){c.traverse(o=>{if(o.geometry)o.geometry.dispose();if(o.material){if(o.material.map)o.material.map.dispose();o.material.dispose()}});g.remove(c)}};
/* zapato: horma deformada con el empeine pintado desde arriba. x hacia la puntera */
function shoe(g,k,c){const U=.152,wd=x=>.046+.017*Math.exp(-((x-.42)**2)/.20)-.004*Math.exp(-((x+.25)**2)/.03)-.012*Math.pow(clamp((x-.55)/.45),2),G_=new T.SphereGeometry(1,40,26),p=G_.attributes.position,uv=G_.attributes.uv;
 for(let i=0;i<p.count;i++){const sx=p.getX(i),sy=p.getY(i),sz=p.getZ(i),r_=Math.hypot(sy,sz)||1e-6,e=Math.pow(Math.max(0,1-Math.pow(Math.abs(sx),2.6)),.5),H_=(k?.090:.084)-.040*sl_(-.25,.85,sx),y=Math.max(0,sy/r_*Math.max(.0001,1))*e*H_*(r_>.001?1:0),z=sz/r_*e*wd(sx);p.setXYZ(i,sx*U,(k?.030:.018)+y,z);uv.setXY(i,(sx+1)/2,z/.15+.5)}
 G_.computeVertexNormals();const dk=lum(c)>.5,ac=k?(dk?K.a:'#fffdf6'):dk?shade(c,.66):shade(c,1.6),ln=dk?'#16324a':'#fffdf6';
 part(G_,paint(tex(256,128,(x,w,h)=>{x.fillStyle=c;x.fillRect(0,0,w,h);if(k){ /* deportiva: puntera y talón a contraste, malla y panel lateral ondulado */
   x.fillStyle=shade(c,dk?.93:1.25);for(let i=0;i<20;i++)for(let j=0;j<9;j++){x.beginPath();x.arc(w*.66+i*5,h*.2+j*9.6+(i%2)*4.8,1.5,0,7);x.fill()}x.fillStyle=ac;x.fillRect(0,0,w*.20,h);for(const q of [0,1]){x.beginPath();const Y=q?h:0,d=q?-1:1;x.moveTo(w*.30,Y);x.bezierCurveTo(w*.42,Y+d*h*.34,w*.52,Y+d*h*.05,w*.70,Y+d*h*.22);x.lineTo(w*.78,Y);x.fill()}}
  else{x.fillStyle=ac;x.beginPath();x.moveTo(w*.34,0);x.lineTo(w*.60,0);x.quadraticCurveTo(w*.54,h*.5,w*.60,h);x.lineTo(w*.34,h);x.quadraticCurveTo(w*.40,h*.5,w*.34,0);x.fill();x.strokeStyle=ln+'66';x.lineWidth=2.5;x.setLineDash([5,4]);x.beginPath();x.moveTo(w*.80,h*.16);x.quadraticCurveTo(w*.71,h*.5,w*.80,h*.84);x.stroke();x.setLineDash([])}
  x.fillStyle=shade(c,dk?.88:.75);x.beginPath();x.ellipse(w*.50,h*.5,w*.17,h*.13,0,0,7);x.fill();x.strokeStyle=k?ln:dk?'#fffdf6':ln;x.lineCap='round';for(let i=0;i<5;i++){const X=w*(.38+i*.062);for(const[lw,cl]of[[8,'#16324a55'],[5,k&&dk?'#16324a':'#fffdf6']]){x.lineWidth=lw;x.strokeStyle=cl;x.beginPath();x.moveTo(X,h*.37);x.lineTo(X+5,h*.63);x.stroke()}}}),{shininess:k?8:55,specular:k?'#111':'#555'}),g,.004);
 const S=new T.Shape(),N=44;for(let i=0;i<=N;i++){const a=i/N*6.283,sx=Math.cos(a),e=Math.pow(Math.max(0,1-Math.pow(Math.abs(sx),2.6)),.5)*Math.sign(Math.sin(a));S[i?'lineTo':'moveTo'](sx*(U+.004),e*(wd(sx)+.004))}const sole=(y,h,c_)=>{const E=new T.ExtrudeGeometry(S,{depth:h,bevelEnabled:true,bevelThickness:.003,bevelSize:.002,bevelSegments:2,curveSegments:4});E.rotateX(Math.PI/2);part(E,c_,g,.004).position.y=y+h};if(k){sole(.018,.016,'#fffdf6');sole(.004,.010,ac)}else sole(.004,.016,dk?shade(c,.62):'#23282e')}
const cyl=(a,b,h,c,g,y,ol)=>{const m=part(new T.CylinderGeometry(a,b,h,18),c,g,ol);m.position.y=y;return m};
function buildMan(){const M=cfg.ch,sk=M.s;[hands,...arms,...shoes,torso].forEach(empty);
 /* manos: palma y dedos alrededor de la empuñadura; el guante va en la de arriba */
 [[.012,-.030,-.012,M.g?M.gc:sk],[.028,-.104,.010,sk]].forEach(([x,y,z,c],i)=>{const q=part(new T.SphereGeometry(.047,16,14),c,hands,.0045);q.scale.set(1,1.02,1.08);q.position.set(x,y,z);for(let j=0;j<4;j++){const t=part(new T.TorusGeometry(.0405,.0125,8,20),j%2?c:shade(c,.95),hands,.003);t.rotation.x=Math.PI/2;t.position.set(x+.004,y+.031-j*.0215,z)}
  const th=part(new T.CapsuleGeometry(.0125,.040,4,10),c,hands,.003);th.position.set(x+.038,y+.012,z-.030);th.rotation.set(.5,0,.35);
  if(!i&&M.g){const b=part(new T.BoxGeometry(.030,.018,.034),lum(M.gc)>.5?K.a:'#fffdf6',hands,.002);b.position.set(x+.004,y+.050,z+.010)}});
 if(M.t){const q=part(new T.SphereGeometry(.037,12,10),sk,hands,.003);q.position.set(-.012,.004,-.004)}
 /* brazos: de hombro (-.5) a muñeca (+.5) */
 arms.forEach(g=>{if(M.t){cyl(.034,.047,.80,sk,g,.10,.0045);cyl(.066,.072,.46,M.tc,g,-.27,.005);cyl(.0675,.0675,.030,shade(M.tc,lum(M.tc)>.5?.82:1.35),g,-.045,.003)}
  else{cyl(.048,.064,1,M.tc,g,0,.005);cyl(.0515,.0525,.085,shade(M.tc,lum(M.tc)>.5?.86:1.3),g,.452,.0045);for(const[y,a]of[[.22,.0562],[-.02,.0602],[-.26,.0640]]){const t=part(new T.TorusGeometry(a-.0015,.0042,6,22),shade(M.tc,.86),g);t.rotation.set(Math.PI/2+.22,0,0);t.position.y=y;t.scale.z=.5}}});
 /* piernas: del zapato a la cadera */
 shoes.forEach((g,i)=>{shoe(g,M.z,M.zc);const s=i?1:-1,A=V(-.095,.085,0),Kn=V(-.030,.50,-s*.012),Hp=V(-.17,.93,-s*.070),L=(a,b,r0,r1,c,ol=.005)=>{const m=part(new T.CylinderGeometry(r1,r0,1,18),c,g,ol);between(m,a,b);return m},at=(a,b,t)=>a.clone().lerp(b,t);
  if(M.p){L(V(-.095,.055,0),at(A,Kn,.16),.044,.047,'#fffdf6');L(at(A,Kn,.14),Kn,.044,.054,sk);L(at(A,Kn,.90),at(Kn,Hp,.12),.094,.092,M.pc);L(at(A,Kn,.90),at(A,Kn,.95),.0965,.0965,shade(M.pc,lum(M.pc)>.5?.86:1.3),.003);L(at(Kn,Hp,.10),Hp,.091,.105,M.pc);const k=part(new T.SphereGeometry(.052,14,12),sk,g);k.position.copy(Kn)}
  else{L(V(-.095,.062,0),Kn,.074,.070,M.pc);L(V(-.095,.062,0),at(A,Kn,.05),.0765,.0765,shade(M.pc,lum(M.pc)>.5?.86:1.3),.004);const k=part(new T.SphereGeometry(.0705,16,12),M.pc,g,.005);k.position.copy(Kn);L(Kn,Hp,.070,.102,M.pc)}});
 /* torso, solo en Equipo */
 const b=(x,y,z,a,h,d,c,ro=0)=>{const m=part(new T.SphereGeometry(1,26,20),c,torso,0);m.scale.set(a,h,d);m.position.set(x,y,z);m.rotation.z=ro;const o=new T.Mesh(m.geometry,hull(.035));m.add(o);return m};b(-.83,.97,0,.145,.125,.200,M.pc);const bl_=part(new T.CylinderGeometry(.142,.146,.032,24),'#23282e',torso,.004);bl_.scale.z=1.36;bl_.position.set(-.815,1.055,0);bl_.rotation.z=-.22;b(-.775,1.235,0,.150,.215,.215,M.tc,-.28);b(-.655,1.335,-.19,.080,.078,.080,M.tc);b(-.655,1.335,.19,.080,.078,.080,M.tc);const ck=part(new T.TorusGeometry(.064,.018,8,22),shade(M.tc,lum(M.tc)>.5?.86:1.3),torso,.003);ck.position.set(-.700,1.435,0);ck.rotation.set(Math.PI/2,-.35,0);const nk=part(new T.CylinderGeometry(.050,.055,.16,16),sk,torso,.004);nk.position.set(-.672,1.49,0);nk.rotation.z=-.35}
"""+s[j:]
r("let setN=-1;\nbuildClubs(setN=cfg.set||0);","/* vuelve a montar palos y ropa cuando algo cambia */\nlet setN='';const look_=()=>JSON.stringify([cfg.set,cfg.eq,cfg.ch]);\nfunction refit(){const k=look_();if(k===setN)return;setN=k;for(const q in cfg.eq)Golf.equip(q,cfg.eq[q]);tbKey_=1;buildClubs(cfg.set||0);buildMan()}\nlet tbKey_=0;refit();")
r("if(setN!==cfg.set){setN=cfg.set;buildClubs(setN)}","refit();if(tbKey_){tbKey_=0;tbKey=''}")
r("between(m,V(-.62,1.3,(i?.2:-.2)+zo)","between(m,V(-.62,1.3,(i?.2:-.2)+zo)")
# huella: el centro bueno se ve del tamaño que tiene
r('<circle cx="${X}" cy="${Y}" r="9"','<circle cx="${X}" cy="${Y}" r="${c.g.sweet>.15?14:c.g.miss>1.4?6.5:9.5}"')
r("bg=c.kind==='putt'?'#dde6ec':dark?M.ca[1]:c.kind==='wedge'?FCOL[c.id==='SW'?M.sw:M.pw]:FCOL[M.ir]","bg=c.kind==='putt'?'#dde6ec':dark?M.ca[1]:c.kind==='wedge'?cfg.eq.wedge==='rust'?'#c4713d':'#dbe6ec':cfg.eq.iron==='blade'?'#e2ecf1':FCOL[M.ir]")
r("fill=\"${q<.36?'#8fe06a':q<.72?'#ffc93c':'#ff5a3c'}\"","fill=\"${q<.36+c.g.sweet*.9-(c.g.miss>1.4?.08:0)?'#8fe06a':q<.72+c.g.sweet*.7?'#ffc93c':'#ff5a3c'}\"")
# pura y avisos, según lo que perdona la cara
r("&&q<.28&&Math.abs(res.high||0)<.45","&&q<.28+c.g.sweet*.8-(c.g.miss>1.4?.05:0)&&Math.abs(res.high||0)<.45")
s=s.replace("q>.62","q>.62+c.g.sweet*.7")
# variación propia del mallet
r("res.club=cfg.club;res.sc=sc;","if(c.g.jit&&!res.whiff)res.v*=1+c.g.jit*(Math.random()+Math.random()+Math.random()-1.5)*(cfg.assist==='easy'?.7:1.3);res.club=cfg.club;res.sc=sc;")
r("""  <div><span>Palos</span><div class="seg" data-k="set"><button type="button" value="0">Coral</button><button type="button" value="1">Negro y oro</button><button type="button" value="2">Cobre</button></div></div>\n""","")
open('p21.html','w').write(s)
