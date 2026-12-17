# v1.5 (parte 1): hoyos 1 a 9, 18 hoyos seguidos
import json,re
s=open('v14.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
H=json.load(open('hoyos19.json'))
i=s.index('<script type="application/json" id="campoA">');s=s[:i]+''.join(f'<script type="application/json" id="campo{t}">'+open(f'campo{t}.json').read()+'</script>\n' for t in 'DE')+s[i:]
q=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
r("const HOLES={\n","const HOLES={\n"+''.join(f" {n}:"+q(h)+",\n" for n,h in H.items()))
# ---------- terreno: D (1 y 4 a 9) y E (2 y 3)
r("const eB=!!d.semi,eC=d.id==='C',","const eB=!!d.semi,eC=d.id==='C',eD=d.id==='D'||d.id==='E',")
r("ex:{value:eC?-60:90}","ex:{value:eD?2000:eC?-60:90}")
r("c:eC?[78,-84]:eB?[8,240]:[0,385]","c:eD?HOLES[d.id==='D'?1:2].gc:eC?[78,-84]:eB?[8,240]:[0,385]")
# malla de D y E: fina solo en el green y los búnkeres del hoyo que se juega; se rehace al cambiar de hoyo, tapada por la cortina
a=s.index(" const xs=ax(d.x0,");b=s.index("f.mesh={xs,fs,p,nx};const land=new T.Mesh(q,")
old=s[a:b]
s=s[:a]+""" const at=(X,F)=>{const x=clamp(X,d.x0,d.x0+d.w),y=clamp(F,d.f0,d.f0+d.h),k=clamp(Math.hypot(X-x,F-y)/190);return lerp(f.H(x,y),eB?d.hz-3:1.5,ease(k))};
 const weave=(zx,zf)=>{const xs=ax(d.x0,d.x0+d.w,zx),fs=ax(d.f0,d.f0+d.h,zf),nx=xs.length,p=[],sl=[],ix=[];
 fs.forEach((F,j)=>xs.forEach((X,i)=>{p.push(X,at(X,F),-F);const q=f.grad(clamp(X,d.x0+2,d.x0+d.w-2),clamp(F,d.f0+2,d.f0+d.h-2));sl.push(q[0],q[1]);if(i<nx-1&&j<fs.length-1){const a=j*nx+i,b=a+nx;ix.push(a,a+1,b,a+1,b+1,b)}}));
 const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(p,3));q.setAttribute('slope',new T.Float32BufferAttribute(sl,2));q.setIndex(new T.Uint32BufferAttribute(ix,1));f.mesh={xs,fs,p,nx};return q};
 const zones=n=>{const h=HOLES[n],zx=[],zf=[],add=(x,y,q)=>{zx.push([x-q,x+q]);zf.push([y-q,y+q])};add(...h.gc,25);if(h.par>3)for(const c of h.CL)for(let X=-26;X<=26;X+=2)for(let F=-10;F<10;F+=2)if(f.sd('bunker',c[0]+X,c[1]+F)>1)add(c[0]+X,c[1]+F,5);return[zx,zf]};let woven=eD?(d.id==='D'?1:2):0;
 const q=weave(...(eD?zones(woven):[eC?[[-36,6],[62,110],[184,258]]:eB?[[-131,-74],[-14,45],[62,94],[128,207]]:[[-78,55],[79,97]],eC?[[-100,6],[74,158],[243,289]]:eB?[[-194,-138],[0,54],[196,262]]:[[105,142],[203,228],[350,424]]]));
 const land=new T.Mesh(q,"""+s[b+len("f.mesh={xs,fs,p,nx};const land=new T.Mesh(q,"):]
assert "[[-36,6],[62,110],[184,258]]" in old and "[[105,142],[203,228],[350,424]]" in old
r(" g.set=n=>{f.h16="," g.set=n=>{if(eD&&woven!==n){woven=n;land.geometry.dispose();land.geometry=weave(...zones(n))}f.h16=")
# árboles de alrededor, setos de ciprés, casas y torres al fondo
r("if(eB&&!eC)for(let i=0;i<110;i++){","""if(eD){const far=(X,F)=>X<d.x0||X>d.x0+d.w||F<d.f0||F>d.f0+d.h;for(let i=0,n=0;n<(d.id==='D'?330:190)&&i<9000;i++){const X=d.x0-110+rnd()*(d.w+220),F=d.f0-110+rnd()*(d.h+220);if(!far(X,F)&&(f.sd('inb',X,F)>-11||f.sd('path',X,F)>-3))continue;tr.push([X,F,.6+rnd()*.75]);n++}}
 if(eB&&!eC&&!eD)for(let i=0;i<110;i++){""")
r(" if(eB){const w=[[-22,296]"," if(eB){const w=eD?[]:[[-22,296]")
r("i<3000;i++){const F=58+rnd()*146,X=-63+rnd()*26;","i<(eD?0:3000);i++){const F=58+rnd()*146,X=-63+rnd()*26;")
r("  hut(-47,-60,5,5,2.5,.5,'#8aa3b5');hut(75,","""  if(d.id==='D'){hut(-160,-33,5,5,2.5,.6,'#8a5a3c');hut(-177,-61,7,5,3,0,'#c96f4a','#f4efe2')}else if(d.id==='E')hut(6,133,4,4,2.4,.3,'#c96f4a','#f4efe2');
  if(d.id==='E'){const g=new T.ConeGeometry(1,1,7),n=30,m=new T.InstancedMesh(g,toon('#3f7a44'),n);for(let i=0;i<n;i++){const k=i/(n-1),X=lerp(-46,-21,k)+(1-k)*k*-18,F=lerp(-113,-44,k),y=f.H(X,F);O.rotation.set(0,i,0);O.scale.set(.8,4.4+rnd()*1.2,.8);O.position.set(X,y+2.2,-F);O.updateMatrix();m.setMatrixAt(i,O.matrix)}m.frustumCulled=false;root.add(m)}
  if(!eD)hut(-47,-60,5,5,2.5,.5,'#8aa3b5');if(!eD)hut(75,""")
r("tuft.length<5200&&i<60000;i++){const X=eC?","tuft.length<(eD?7600:5200)&&i<(eD?110000:60000);i++){const X=eD?d.x0+rnd()*d.w:eC?")
r("F=eC?-122+rnd()*450:","F=eD?d.f0+rnd()*d.h:eC?-122+rnd()*450:")
r("f.sd('green',X,F)>-5)continue;","f.sd('green',X,F)>-5||eD&&(f.sd('in16',X,F)>-1||f.sd('in16',X,F)<-11.5))continue;")
r(" if(eC)house(526,191,",""" if(eD){const L=d.id==='D'?[[-8,-308,60,30,9,-.72,'#f3e3c3','#c96f4a'],[38,-268,24,18,7,-.72,'#f4efe2','#c96f4a'],[76,-155,8,20,4,-.3,'#f4efe2','#3fa79a'],[272,62,30,17,9,.62,'#f4efe2','#8aa3b5'],[253,22,30,17,9,.62,'#f3e3c3','#8aa3b5'],[228,-8,30,17,9,.62,'#f4efe2','#8aa3b5'],[203,-38,30,17,9,.62,'#f3e3c3','#8aa3b5'],[160,-58,44,14,9,0,'#f4efe2','#8aa3b5'],[312,-30,60,20,18,1.1,'#e9dcc8','#b5795a'],[300,-95,60,20,18,1.1,'#f4efe2','#b5795a']]:[[62,-12,40,16,15,.75,'#f4efe2','#8aa3b5'],[98,22,40,16,15,.75,'#f3e3c3','#8aa3b5'],[142,44,40,16,15,.62,'#f4efe2','#8aa3b5'],[190,62,34,14,9,.4,'#e9dcc8','#b5795a'],[30,-62,44,18,18,.95,'#e9dcc8','#b5795a'],[86,-70,60,20,20,.95,'#f4efe2','#b5795a']];for(const h of L)house(...h);
  /* rascacielos de Madrid en el horizonte, al este */
  for(const[a,w,h,c]of [[0,34,235,'#b9d7e6'],[58,30,250,'#c6dfea'],[112,36,240,'#aecfe1'],[168,32,232,'#bfdbe8']]){const o=new T.Mesh(new T.BoxGeometry(w,h,w),new T.MeshBasicMaterial({color:c,fog:false}));o.position.set(d.x0+d.w+760,h/2-60,-(d.f0+d.h*.25)+a*1.1);root.add(o)}}else if(eC)house(526,191,""")
# fondo: colinas, nubes y globo según el bloque
r("const tB=ho&&HO.tile!=='A',tC=ho&&HO.tile==='C';","const tB=ho&&HO.tile!=='A',tC=ho&&HO.tile==='C',tD=ho&&HO.tile==='D',tE=ho&&HO.tile==='E';")
r("tB?-390:-560:0);hills2.position.set(tB?0:-60,tB?16:4,tB?190:40);","tD?-440:tE?-260:tB?-390:-560:0);hills2.position.set(tB?0:-60,tB?16:4,tD?255:tE?110:tB?190:40);")
r("hills3.position.x=tC?60:-20;hills4.position.x=tC?330:90;","hills3.position.x=tD?-50:tE?20:tC?60:-20;hills4.position.x=tD?150:tE?40:tC?330:90;hills4.position.y=tD||tE?2:14;")
r("balloon.position.z=tB?-470:-250;","balloon.position.z=tD?-520:tB?-470:-250;")
r("for(const k of ['C','B','A'])","for(const k of ['D','E','C','B','A'])")
# ---------- vueltas: 1-9, 10-18 y 18
r("const HL=[10,11,12,13,14,15,16,17,18],PAR=HL.reduce((a,h)=>a+HOLES[h].par,0);","""const HL=[...Array(18)].map((_,i)=>i+1),CO={a:{hs:HL.slice(0,9),k:'rA',n:'Hoyos 1 a 9',l:'los primeros nueve'},b:{hs:HL.slice(9),k:'r9',n:'Hoyos 10 a 18',l:'los segundos nueve'},c:{hs:HL,k:'rC',n:'18 hoyos',l:'los 18 hoyos'}},parC=c=>CO[c].hs.reduce((a,h)=>a+HOLES[h].par,0);""")
r("const RND={all:0,sc:[],st:[]};","const RND={all:0,c:'b',sc:[],st:[]},RH=()=>CO[RND.c].hs,lastH=()=>RND.all&&HN===RH()[RH().length-1];")
r("const last=RND.all&&HN===18,fin=","const last=lastH(),fin=")
r("RND.sc[HL.indexOf(HN)]=n;RND.st[HL.indexOf(HN)]=holeStats();","const rh=RH(),ix=rh.indexOf(HN);RND.sc[ix]=n;RND.st[ix]=holeStats();")
r("q=RND.sc.reduce((a,b,i)=>a+b-HOLES[HL[i]].par,0);\n  $('eR').innerHTML=HL.map((h,i)=>`<div${h===HN?' class=\"now\"':''}><small>${h}</small><b class=\"big\">${RND.sc[i]||'·'}</b></div>`)","q=RND.sc.reduce((a,b,i)=>a+b-HOLES[rh[i]].par,0);\n  $('eR').innerHTML=(HN<10?CO.a:CO.b).hs.map(h=>`<div${h===HN?' class=\"now\"':''}><small>${h}</small><b class=\"big\">${RND.sc[rh.indexOf(h)]||'·'}</b></div>`)")
r("const rk='r9'+cfg.tee,","const rk=CO[RND.c].k+cfg.tee,")
r("cfg.last={sc:[...RND.sc],","cfg.last={c:RND.c,sc:[...RND.sc],")
r("RND.sc.length===HL.length)openCard(0)","RND.sc.length===RH().length)openCard(0)")
r("const again=()=>{if(MT&&(!RND.all||HN===18)){","const again=()=>{if(MT&&(!RND.all||lastH())){")
r("if(HN<18)go(HN+1);else{RND.sc=[];RND.st=[];go(HL[0])}};","if(!lastH())go(HN+1);else{RND.sc=[];RND.st=[];go(RH()[0])}};")
r("const b=cfg['r9'+(cfg.tee||'amarillas')];$('h3').textContent=`Par ${PAR}`+(b?'. Tu mejor vuelta: '+b:', con tarjeta')};","for(const c of 'abc'){const b=cfg[CO[c].k+(cfg.tee||'amarillas')];$('v'+c).textContent=b?'Mejor: '+b:'Par '+parC(c)}const q=cfg.half==='b'?'b':'a';$('hs').dataset.v=q;document.querySelectorAll('#hv button').forEach(e=>e.setAttribute('aria-pressed',e.value===q))};")
r("RND.all=h==='all'?1:0;RND.sc=[];RND.st=[];go(RND.all?HL[0]:+h,$('h3'))});","RND.all=CO[h]?1:0;if(RND.all)RND.c=h;RND.sc=[];RND.st=[];go(RND.all?RH()[0]:+h,$(RND.all?'v'+h:'h'+h))});document.querySelectorAll('#hv button').forEach(q=>q.onclick=()=>{tock();cfg.half=q.value;save();bests()});")
a=s.index('<button class="pill one" data-h="all" id="bAll">');b=s.index('<div id="b3">')
btn=lambda h:f'<button class="pill" data-h="{h}"><b class="big">{h}</b><small id="h{h}"></small></button>'
s=s[:a]+'<div id="vs">'+''.join(f'<button class="pill" data-h="{c}"><b class="big">{n}</b><small id="v{c}"></small></button>' for c,n in (('a','1 a 9'),('b','10 a 18'),('c','Los 18')))+'</div>\n    <div class="seg" id="hv" aria-label="Elegir un hoyo suelto"><button type="button" value="a">Un hoyo del 1 al 9</button><button type="button" value="b">Del 10 al 18</button></div>\n    <div id="hs">'+''.join(btn(h) for h in range(1,19))+'</div>\n    '+s[b:]
r("#bAll{background:var(--hot);color:#fff}.nav #bAll b{font-size:30px}","#vs{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.nav #vs button{display:grid;justify-items:center;align-content:center;gap:2px;text-align:center;background:var(--hot);color:#fff;min-height:74px;padding:6px 4px}.nav #vs b{font-size:clamp(21px,6.2vw,26px)}#hv{box-shadow:0 4px 0 var(--ink)}.nav #hv button{display:block;min-height:40px;padding:0 4px;text-align:center;transform:none;box-shadow:none;font-size:14px}#hs[data-v=a]>:nth-child(n+10),#hs[data-v=b]>:nth-child(-n+9){display:none!important}")
r("min-height:clamp(64px,11.5vh,92px);padding:4px}.nav #hs b{font-size:38px;line-height:1}","min-height:clamp(54px,9.6vh,84px);padding:4px}.nav #hs b{font-size:34px;line-height:1}")
r("#m3 .one{min-height:56px}#m3 #bAll b{font-size:24px}}",".nav #vs button{min-height:54px}.nav #vs b{font-size:21px}.nav #hv button{min-height:34px}.nav #hs button{min-height:46px}.nav #hs b{font-size:23px}}")
s=s.replace("Hoyos 10 a 18 del Centro Nacional</small>","Los 18 hoyos del Centro Nacional</small>").replace("Se juegan los hoyos 10 a 18 del Centro Nacional de Golf de Madrid, sueltos o seguidos con tarjeta","Se juegan los 18 hoyos del Centro Nacional de Golf de Madrid, sueltos o seguidos con tarjeta")
# ---------- tarjeta: 18 hoyos en dos filas
r("par=R.sc.map((_,i)=>HOLES[HL[i]].par)","rh=CO[R.c||'b'].hs,two=rh.length>9,par=R.sc.map((_,i)=>HOLES[rh[i]].par)")
r("pillT('Segundos nueve del Centro Nacional, desde '+R.tee,226,ink,pap);","pillT({a:'Primeros nueve',b:'Segundos nueve',c:'Los 18 hoyos'}[R.c||'b']+' del Centro Nacional, desde '+R.tee,226,ink,pap);")
r("const say=df<=-5?","const u=two?2:1,say=df<=-5*u?");r(":df<=4?'Vuelta muy digna':df<=9?",":df<=4*u?'Vuelta muy digna':df<=9*u?")
r("F(400);x.save();x.translate(0,14);txt(String(tot),KW/2,676,ink,48);x.restore();txt(String(tot),KW/2,662,pap,42);","const bx=tot>99?300:400,by=tot>99?628:662;F(bx);x.save();x.translate(0,14);txt(String(tot),KW/2,by+14,ink,48);x.restore();txt(String(tot),KW/2,by,pap,42);")
r("{const X=806,Y=474,n=18;","{const X=tot>99?850:806,Y=474,n=18;")
r("x.fillStyle=ink;x.fillRect(X0,Y0,W0,68);x.restore();","x.fillStyle=ink;if(two){x.fillRect(X0,Y0,W0,44);x.fillRect(X0,Y0+131,W0,42)}else x.fillRect(X0,Y0,W0,68);x.restore();")
r("R.sc.forEach((v,i)=>{const X=X0+cw*(i+.5),k=v-par[i];F(42);txt(String(HL[i]),X,Y0+50,pap,0);x.font='800 27px Nunito,sans-serif';txt('Par '+par[i],X,Y0+104,'#5d7587',0);const Y=Y0+184,q=43;","R.sc.forEach((v,i)=>{const X=X0+cw*(i%9+.5),k=v-par[i],ro=two&&i>8?131:0;F(two?32:42);txt(String(rh[i]),X,Y0+(two?34+ro:50),pap,0);if(!two){x.font='800 27px Nunito,sans-serif';txt('Par '+par[i],X,Y0+104,'#5d7587',0)}const Y=two?Y0+87+ro:Y0+184,q=two?36:43;")
r("F(60);txt(String(v),X,Y+21,ink,0)});","F(two?50:60);txt(String(v),X,Y+(two?18:21),ink,0)});")
r("a+HOLES[HL[i]].par,0);return[t,d]}","a+HOLES[CO[R.c||'b'].hs[i]].par,0);return[t,d]}")
r("en los segundos nueve del Centro Nacional, en Golfinger. ¿Me ganas?`","en ${CO[R.c||'b'].l} del Centro Nacional, en Golfinger. ¿Me ganas?`")
s=s.replace('href="#"','href="#"')
P27=s
if __name__=='__main__':open('index.html','w').write(s);print(len(s))
