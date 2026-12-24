# patch101: medidor y flechas con el estilo del juego (trazo redondo con contorno, bola y bandera en la barra)
s=open('/home/claude/golf/v101.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)

# ---------- 1. flechas del suelo: cápsulas redondas con contorno, como los iconos del HUD ----------
rep("""const FN=460,flow=new T.InstancedMesh((()=>{const s=new T.Shape();s.moveTo(-.5,-.32);s.lineTo(0,.34);s.lineTo(.5,-.32);s.lineTo(.5,-.02);s.lineTo(0,.64);s.lineTo(-.5,-.02);return new T.ShapeGeometry(s).rotateX(-Math.PI/2)})(),new T.MeshBasicMaterial({transparent:true,opacity:.92,depthWrite:false}),FN);flow.frustumCulled=false;flow.visible=false;world.add(flow);let flowA=[];""",
"""/* trazo redondo: cápsulas planas [ax,ay,bx,by] de medio grosor r; con otra igual más gorda por debajo sale el contorno */
const capsG=(L,r)=>{const p=[];for(const[ax,ay,bx,by]of L){const a=Math.atan2(by-ay,bx-ax),P=[];for(const[x,y,q]of[[ax,ay,1],[bx,by,-1]])for(let i=0;i<=8;i++){const t=a+q*Math.PI/2+Math.PI*i/8;P.push([x+Math.cos(t)*r,y+Math.sin(t)*r])}for(let i=1;i<P.length-1;i++)for(const q of[P[0],P[i],P[i+1]])p.push(q[0],q[1],0)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));return g};
const CHV=[[-.5,-.22,0,.28],[0,.28,.5,-.22]],FLE=[[0,1.05,0,.06],[-.46,.52,0,.06],[.46,.52,0,.06]],mBas=(c,o={})=>new T.MeshBasicMaterial({color:c,transparent:true,depthWrite:false,fog:false,...o}),chvG=r=>capsG(CHV,r).rotateX(-Math.PI/2);
const punG=r=>{const A=[0,.62],B=[.46,-.44],C=[0,-.2],D=[-.46,-.44],g=capsG([[...A,...B],[...B,...C],[...C,...D],[...D,...A]],r),p=[...g.attributes.position.array];for(const q of[A,D,C,A,C,B])p.push(q[0],q[1],0);g.setAttribute('position',new T.Float32BufferAttribute(p,3));return g.rotateX(-Math.PI/2)};
/* muchas copias con contorno: el contorno va de hijo y usa las mismas posiciones */
const copias=(g,go,n,o)=>{const m=new T.InstancedMesh(g,mBas('#ffffff'),n),k=new T.InstancedMesh(go,mBas(INK),n);k.instanceMatrix=m.instanceMatrix;m.frustumCulled=k.frustumCulled=false;m.renderOrder=o+.5;k.renderOrder=o;m.add(k);m.bo=k;return m};
const FN=300,flow=copias(punG(.07),punG(.185),FN,1);flow.visible=false;world.add(flow);let flowA=[];""")
rep("const e=ho?1.14:.86;for(let j=-17;j<=17;j++)for(let i=-17;i<=17;i++)","const e=ho?1.5:1.18;for(let j=-14;j<=14;j++)for(let i=-14;i<=14;i++)")
rep("flow.count=flowA.length}","flow.count=flow.bo.count=flowA.length}")
rep("const X=q.X+q.dx*(k-.5)*.62,F=q.F+q.df*(k-.5)*.62,z=Math.sin(k*Math.PI)*(.19+q.s*2.4);","const X=q.X+q.dx*(k-.5)*.7,F=q.F+q.df*(k-.5)*.7,z=Math.min(1,Math.sin(k*Math.PI)*1.5)*(.27+q.s*2.4)*clamp(Math.hypot(X-P.x+Math.sin(P.a)*-3.4,F-P.f+Math.cos(P.a)*3.4)/7.5,.62,1.75)*cer(X,F);")
# solo las de alrededor de la línea entre la bola y el hoyo: menos ruido y más grandes
rep("flow.visible=!!G&&S.ph==='aim'&&!S.pick&&sty!=='range'&&!S.map;if(flow.visible){","flow.visible=!!G&&S.ph==='aim'&&!S.pick&&sty!=='range'&&!S.map;if(flow.visible){const c_=P.c||[P.x,P.f],hx=c_[0]-P.x,hf=c_[1]-P.f,hl=hx*hx+hf*hf||1,cer=(X,F)=>{const k=clamp(((X-P.x)*hx+(F-P.f)*hf)/hl,0,1.12);return clamp((5.4-Math.hypot(X-P.x-hx*k,F-P.f-hf*k))/1.6)};")
rep("pO.scale.set(z,1,z*1.45);pO.updateMatrix();flow.setMatrixAt","pO.scale.set(z,1,z*1.2);pO.updateMatrix();flow.setMatrixAt")
rep("c.set(s<.018?'#ffffff':s<.031?'#ffc93c':'#ff5a3c')","c.set(s<.018?'#fffdf6':s<.031?'#ffc93c':'#ff5a3c')")
# guía del suelo (vista del golpe): tres flechas hacia el objetivo y puntos
rep("""for(let i=0;i<17;i++){const z=1.3-i*.17;if(Math.abs(z)<.12)continue;const m=flat(new T.PlaneGeometry(.016,.1),'#ffffff',.9);m.position.set(0,.028,z);guide.add(m)}
{const s=new T.Shape();s.moveTo(-.09,-.05);s.lineTo(0,.05);s.lineTo(.09,-.05);s.lineTo(.09,-.0);s.lineTo(0,.1);s.lineTo(-.09,-.0);for(let i=0;i<2;i++){const m=flat(new T.ShapeGeometry(s),'#ffffff',.95);m.position.set(.0,.03,-.42-i*.11);guide.add(m)}}""",
"""guide.chv=[];{const pon=(g,go,z,k)=>{const o=new T.Mesh(go,mBas(INK)),m=new T.Mesh(g,mBas('#fffdf6'));o.position.z=m.position.z=z;o.scale.setScalar(k);m.scale.setScalar(k);o.renderOrder=0;m.renderOrder=.5;m.fl=1;guide.add(o,m);return m},cg=new T.CircleGeometry(1,20).rotateX(-Math.PI/2),co=new T.CircleGeometry(1.62,20).rotateX(-Math.PI/2),g=chvG(.17),go=chvG(.29);
 for(let i=0;i<9;i++)pon(cg,co,.24+i*.15,.0175-i*.0006);for(let i=0;i<3;i++)guide.chv.push(pon(g,go,-.35-i*.115,.135));for(let i=0;i<7;i++)pon(cg,co,-.80-i*.15,.0175-i*.0006)}""")
rep("guide.children.forEach(m=>m.material.color.set(c))}","guide.children.forEach(m=>{if(m.fl)m.material.color.set(c)});guide.chv.forEach(m=>m.on=null)}")
rep("const c=sn?'#e8262b':'#ffffff';aimL.material.opacity=sn?1:.95;aimL.material.color.set(c)","const c=sn?'#ff5a3c':'#fffdf6';aimL.material.color.set(c)")
rep("guide.visible=!!cfg.guide&&!mn&&S.ph!=='aim'&&S.ph!=='rp';","guide.visible=!!cfg.guide&&!mn&&S.ph!=='aim'&&S.ph!=='rp';if(guide.visible){const q=S.ph==='addr'&&S.x<.03?Math.floor(clock*3)%7:-1;guide.chv.forEach((m,i)=>{const on=q===i;if(m.on!==on){m.on=on;m.material.color.set(on?'#ffc93c':inkS?'#ff5a3c':'#fffdf6')}})}")
# línea de puntería: bolas repartidas por igual en la pantalla, que corren despacio hacia el objetivo
rep("""const aimL=new T.InstancedMesh(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.95,depthWrite:false}),44);aimL.frustumCulled=false;aimL.renderOrder=2;scene.add(aimL);
const aimR=flat(new T.RingGeometry(.72,1,40),'#ffffff',.95);aimR.renderOrder=2;scene.add(aimR);
const aimC=flat(new T.RingGeometry(.55,1,32),'#ffc93c',1);aimC.renderOrder=3;scene.add(aimC);
const aimA=part(new T.ConeGeometry(1,2.2,14).rotateX(Math.PI),toon('#ff5a3c',{fog:false}),scene,.12);""",
"""const aimL=copias(new T.SphereGeometry(1,14,10),new T.SphereGeometry(1.5,14,10),44,2);scene.add(aimL);
const aro=(a,b,c,o)=>{const m=flat(new T.RingGeometry(a,b,44),c),k=new T.Mesh(new T.RingGeometry(a-.13,b+.13,44),mBas(INK));m.material.fog=false;m.renderOrder=o+.5;k.renderOrder=o;m.add(k);scene.add(m);return m};
const aimR=aro(.70,1,'#fffdf6',2),aimC=aro(.5,.95,'#ffc93c',3);aimR.gg=[[aimR.geometry,aimR.children[0].geometry],[new T.RingGeometry(.91,1,64),new T.RingGeometry(.86,1.05,64)]];
const tumba=(m,x,z)=>{const e=m.scale.x*.7+.05;m.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),new T.Vector3((gs(x-e,z)-gs(x+e,z))/(2*e),1,(gs(x,z-e)-gs(x,z+e))/(2*e)).normalize())};
const aimA=new T.Group();{const o=new T.Mesh(capsG(FLE,.31),mBas(INK,{depthTest:false})),m=new T.Mesh(capsG(FLE,.185),mBas('#ff5a3c',{depthTest:false}));o.renderOrder=6;m.renderOrder=6.5;aimA.add(o,m);scene.add(aimA)}""")
rep("const BKN=36,bkM=new T.InstancedMesh(flow.geometry,new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.95,depthWrite:false}),BKN);bkM.frustumCulled=false;bkM.visible=false;bkM.renderOrder=2;scene.add(bkM);","const BKN=36,bkM=copias(chvG(.17),chvG(.29),BKN,2);bkM.visible=false;scene.add(bkM);")
rep(",n=mp?22:Math.min(44,Math.max(8,Math.round(D/(sty==='putt'?.24:.6))));\n for(let i=0;i<44;i++){const f=.3+(i+.5)/n*(D-.3);pO.rotation.set(0,0,0);pO.position.set(0,i<n?gs(0,-f)+(mp?1.2:.03+f*.0006):0,-f);i<n?pO.scale.set(mp?(zone==='range'?D:pinD())*.004+.5:.018+f*.0032,1,(D-.3)/n*.5):pO.scale.setScalar(0);pO.updateMatrix();aimL.setMatrixAt(i,pO.matrix)}aimL.instanceMatrix.needsUpdate=true;",";aimL.D=D;aimL.mp=mp;")
rep("aimA.g=gs(0,-aimA.D);aimA.scale.setScalar(aimA.D*(S.cd?.011:.0125)+(S.cd?.05:0));aimCam();label()}","""{const q=aimR.gg[sty==='range'&&!mp?1:0];aimR.geometry=q[0];aimR.children[0].geometry=q[1];tumba(aimR,0,-D);if(aimC.on)tumba(aimC,0,-S.cd)}aimA.g=gs(0,-aimA.D);aimCam();aimDots();label()}
/* puntos hacia el objetivo: del mismo tamaño en pantalla y a la misma distancia unos de otros. La flecha marca dónde bota */
function aimDots(){const D=aimL.D,mp=aimL.mp;if(!D)return;const px=2*Math.tan(fovF/114.59)/H,z0=mP.z,d0=mp?.3:Math.min(.6,D*.2),A0=1/(z0+d0),B=1/(z0+D*.96),n=mp?Math.round(clamp(15*D/(D+26),3,13)):Math.round(clamp((A0-B)*Math.max(.6,mP.y)/px/27,4,16)),ph=clock*.5%1;
 for(let i=0;i<44;i++){if(i<n){const u=(i+ph)/n,e=clamp(Math.min(u,1-u)*n*1.3),f=mp?d0+u*(D-d0):1/lerp(A0,B,u)-z0,r=mp?(zone==='range'?D:pinD())*.0065+.35:(z0+f)*px*lerp(6.2,3.8,u);pO.rotation.set(0,0,0);pO.position.set(0,gs(0,-f)+(mp?1.2:r*.75),-f);pO.scale.setScalar(r*e)}else pO.scale.setScalar(0);pO.updateMatrix();aimL.setMatrixAt(i,pO.matrix)}
 aimL.instanceMatrix.needsUpdate=true;aimA.s=(z0+aimA.D)*px*17}""")
rep("if(aimA.visible)aimA.position.set(0,aimA.g+aimA.D*(.02+.004*Math.sin(clock*4))+(S.cd?.12:0),-aimA.D);","if(aimL.visible)aimDots();if(aimA.visible){const q=Math.abs(Math.sin(clock*3.2));aimA.scale.set(aimA.s*(1.06-.08*q),aimA.s*(.92+.1*q),aimA.s);aimA.position.set(0,aimA.g+aimA.s*(.34+.36*q),-aimA.D)}")
rep("aimA.g+aimA.D*(kMap>.5?.02:.052)+(S.cd?.2:0)","aimA.g+(kMap>.5?aimA.D*.02+(S.cd?.2:0):aimA.s*2.1)")

# ---------- 2. la barra: una calle segada, la bola que la recorre y la bandera donde está el hoyo ----------
FLAG='<svg width="36" height="56" viewBox="0 0 36 56"><ellipse cx="9" cy="48" rx="8" ry="4.200" fill="#16324a"/><path d="M9 48V6" stroke="#16324a" stroke-width="7.500" stroke-linecap="round"/><path d="M9 47V6" stroke="#fffdf6" stroke-width="2.600" stroke-linecap="round"/><path d="M11 5c7-3.500 11 3.500 21 .5-3.500 6-3.500 9 0 14-10 3-14-4-21-.5z" fill="#ff5a3c" stroke="#16324a" stroke-width="3" stroke-linejoin="round"/></svg>'
BOLA='<svg class="mbl" viewBox="0 0 32 32"><circle cx="16" cy="16" r="14" fill="#fff" stroke="#16324a" stroke-width="3.200"/><path d="M4 18c7 4 17 4 24 0" stroke="#ff5a3c" stroke-width="3" fill="none"/><g fill="#b9cbd8"><circle cx="11" cy="10" r="1.700"/><circle cx="17.500" cy="8.500" r="1.700"/><circle cx="22" cy="13" r="1.700"/><circle cx="15" cy="14" r="1.700"/><circle cx="12" cy="25" r="1.700"/><circle cx="19" cy="25.500" r="1.700"/></g></svg>'
rep('<div class="m" id="mB"><span>Subida</span><div class="bar"><u></u><s id="tick"></s></div><span>0 %</span></div>','<div class="m" id="mB"><span>Subida</span><div class="bar"><u></u><div class="mIn"><s id="tick">'+FLAG+'</s><div class="dts"></div>'+BOLA+'</div></div><span>0 %</span></div>')
rep("width:min(300px,74%);padding:0;border:0;background:none;box-shadow:none}body:not(.all) .m{display:block}body:not(.all) .bar{height:22px;border-radius:12px;box-shadow:0 3px 0 var(--ink)}","width:min(330px,82%);margin-top:34px;padding:0;border:0;background:none;box-shadow:none}body:not(.all) .m{display:block}")
rep(".bar u{position:absolute;inset:0;background:var(--sun);transform-origin:0 50%;transform:scaleX(0)}",""".bar{--k:0}.bar u{position:absolute;left:0;top:0;bottom:0;width:calc(var(--k)*100%);background:var(--sun)}
#mB .bar{height:28px;border-radius:15px;overflow:visible;box-shadow:0 4px 0 var(--ink);background:repeating-linear-gradient(90deg,#9be872 0 12.5%,#7fd455 0 25%)}
#mB .bar u{width:calc(14px + var(--k)*(100% - 28px));border-radius:11px;opacity:calc(var(--k)*60)}
#mB .mIn{position:absolute;inset:0 14px}
.mbl{position:absolute;top:50%;left:calc(var(--k)*100%);width:36px;height:36px;margin:-18px;transform:rotate(calc(var(--k)*620deg));z-index:2}""")
rep("#tick{position:absolute;top:0;bottom:0;width:5px;margin-left:-2px;background:var(--ink);display:none}body.mtr #tick{display:none!important}","#tick,.dts .flg{position:absolute;bottom:calc(50% - 8px);width:36px;height:56px;margin-left:-9px;display:none;transform-origin:9px 48px;z-index:1}body.mtr #tick{display:none!important}.dts .flg{display:block}#tick.ok,.dts .flg.ok{animation:flok .5s ease-in-out infinite alternate}@keyframes flok{0%{transform:rotate(-5deg) scale(1.08)}100%{transform:rotate(6deg) scale(1.12)}}")
rep("""body.mtr #mB .bar,body.nota #mB .bar{overflow:visible;height:34px!important;border-radius:13px!important}body.mtr #mB .bar u,body.nota #mB .bar u{border-radius:9px}
.dts{position:absolute;inset:0;pointer-events:none}.dts em{position:absolute;top:2px;width:0;display:flex;flex-direction:column;align-items:center;font-style:normal}
.dts i{width:9px;height:9px;border-radius:50%;background:#fff;border:2px solid var(--ink);box-sizing:content-box;transition:transform .08s}.dts em.on i{background:var(--hot);transform:scale(1.35)}
.dts em.mn{top:4px}.dts em.mn i{width:4px;height:4px}.dts b{font:900 11.5px/13px Nunito,sans-serif;color:var(--ink);margin-top:1px}
.dts .flg{position:absolute;top:-27px;width:3px;margin-left:-1.5px;height:30px;background:var(--ink);border-radius:2px}.dts .flg::after{content:"";position:absolute;left:3px;top:0;width:19px;height:14px;background:#e8262b;clip-path:polygon(0 0,100% 50%,0 100%)}
""","""/* carteles de distancia, como los del campo de prácticas */
.dts{position:absolute;inset:0;pointer-events:none}.dts em{position:absolute;left:0;top:50%;width:0;height:0;font-style:normal}
.dts i{position:absolute;left:-4.5px;top:-4.5px;width:9px;height:9px;border-radius:50%;background:#fffdf6;border:2.5px solid var(--ink);box-sizing:border-box}
.dts em:not(.mn)::before{content:"";position:absolute;left:-1.5px;bottom:3px;width:3px;height:22px;background:var(--ink)}
.dts b{position:absolute;bottom:21px;left:0;transform:translateX(-50%);padding:1px 6px 0;font:400 15px/18px 'Lilita One',Signos,Nunito,sans-serif;color:var(--ink);background:#fffdf6;border:2.5px solid var(--ink);border-radius:7px;transition:transform .1s}
.dts em.on b{background:var(--sun);transform:translateX(-50%) translateY(-2px) scale(1.12)}.dts em.on i{background:var(--hot)}
.dts em.mn b{display:none}.dts em.mn i{left:-3px;top:-3px;width:6px;height:6px;border-width:2px}body.mtr .dts b{font-size:13px;line-height:16px;padding:0 4px}
""")
# cifra que sigue al palo y cartel de la bandera: con su pico
rep("#tgS.ok{background:#8fe06a}","#tgS.ok{background:#8fe06a}#tgS::after,#tgP::after,#tgC::after{content:\"\";position:absolute;left:50%;bottom:-7.5px;width:12px;height:12px;margin-left:-6px;background:inherit;border:solid var(--ink);border-width:0 2.5px 2.5px 0;border-radius:0 0 4px 0;transform:rotate(45deg);box-sizing:border-box}#tgS::after{bottom:-9px;width:15px;height:15px;margin-left:-7.5px;border-width:0 3px 3px 0}.tag{overflow:visible!important}")
rep("meters(x,s,lr=null){const c=sh();dEls.forEach(e=>e.classList.toggle('on',x>=+e.dataset.k));for(const[m,v]of[[mB,x],[mS,s]]){const k=clamp(v);m.children[1].firstChild.style.transform=`scaleX(${k})`;","meters(x,s,lr=null){const c=sh();dEls.forEach(e=>e.classList.toggle('on',x>=+e.dataset.k));for(const[m,v]of[[mB,x],[mS,s]]){const k=clamp(v);m.children[1].style.setProperty('--k',k.toFixed(4));")
rep("`<em class=\"nt\" style=\"left:${x*100}%\">","`<em class=\"nt\" data-k=\"${x}\" style=\"left:${x*100}%\">")
rep("let last=-1;\n","let last=-1;const xf=P.c?tAt(t,pinD()+(putt()?.25:0),1,0)*mK():9;\n")
rep("const lb=x>.06&&Math.abs(d/step%2)<.01&&x-last>=.11;","const lb=x>.06&&Math.abs(d/step%2)<.01&&x-last>=.11&&Math.abs(x-xf-.02)>.07;")
rep("if(P.c){const d=pinD()+(putt()?.25:0);if(d<=t[t.length-1][1]*1.02&&d>t[0][1])h+=`<div class=\"flg\" style=\"left:${clamp(tAt(t,d,1,0)*mK(),.02,.98)*100}%\"></div>`}}","if(P.c){const d=pinD()+(putt()?.25:0);if(d<=t[t.length-1][1]*1.02&&d>t[0][1])h+=`<div class=\"flg\" style=\"left:${clamp(tAt(t,d,1,0)*mK(),.02,.98)*100}%\">${$('tick').innerHTML}</div>`}}")
rep("el.classList.toggle('ok',p>0&&Math.abs(m-p-(putt()?.25:0))<Math.max(putt()?.3:.7,p*.05));","const ok=p>0&&Math.abs(m-p-(putt()?.25:0))<Math.max(putt()?.3:.7,p*.05);el.classList.toggle('ok',ok);$('tick').classList.toggle('ok',ok);{const f=document.querySelector('.dts .flg');f&&f.classList.toggle('ok',ok)}")
rep("translate(-50%,-190%)`}","translate(-50%,-178%)`}else $('tick').classList.remove('ok')")

# el cartel del hoyo no se pisa con la flecha de dónde bota
rep("y=clamp((1-q.y)/2*H,H<520?92:104,H-(H<520?100:196));el.style.transform=","y0=(1-q.y)/2*H,ar=id==='tgP'&&aimA.visible?V(0,aimA.g+aimA.s*2.1,-aimA.D).project(cam):0,y=clamp(ar&&Math.abs((ar.x+1)/2*W-x)<46?Math.min(y0,Math.max(y0-70,(1-ar.y)/2*H)):y0,H<520?92:104,H-(H<520?100:196));el.style.transform=")

# ---------- 3. flechas del HUD: mismo trazo ----------
# la bola entre los pies, también bola
rep('<div id="poT"><i></i><i></i><i></i><i></i><i></i><b></b></div>','<div id="poT"><i></i><i></i><i></i><i></i><i></i><b>'+BOLA+'</b></div>')
rep("#poT b{position:absolute;top:50%;left:50%;width:24px;height:24px;margin:-12px;border-radius:50%;background:#fff;border:3px solid var(--ink);transition:left .12s}","#poT b{position:absolute;top:50%;left:50%;width:0;height:0;transition:left .12s}#poT .mbl{left:0;top:0;width:32px;height:32px;margin:-16px;transform:none}")
rep('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M15 2.500 25 14h-6v13h-8V14H5z" fill="#16324a" stroke="#16324a" stroke-width="2" stroke-linejoin="round"/></svg>','<svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="#16324a" stroke-width="5.600" stroke-linecap="round" stroke-linejoin="round"><path d="M16 26.500V6M7.500 14 16 5.500 24.500 14"/></svg>')
rep('<svg width="16" height="18" viewBox="0 0 18 20"><path d="M14 3 4 10l10 7z" fill="#16324a" stroke="#16324a" stroke-width="4" stroke-linejoin="round"/></svg></button><div><b id="cName"','<svg width="18" height="22" viewBox="0 0 18 22" fill="none" stroke="#16324a" stroke-width="5.200" stroke-linecap="round" stroke-linejoin="round"><path d="M12.500 4 5 11l7.500 7"/></svg></button><div><b id="cName"')
rep('<button id="next" aria-label="Palo siguiente"><svg width="16" height="18" viewBox="0 0 18 20"><path d="M4 3l10 7-10 7z" fill="#16324a" stroke="#16324a" stroke-width="4" stroke-linejoin="round"/></svg>','<button id="next" aria-label="Palo siguiente"><svg width="18" height="22" viewBox="0 0 18 22" fill="none" stroke="#16324a" stroke-width="5.200" stroke-linecap="round" stroke-linejoin="round"><path d="M5.500 4 13 11l-7.500 7"/></svg>')
# pista del primer día: los mismos puntos
rep("background:repeating-linear-gradient(90deg,#16324a 0 9px,#0000 9px 16px)}","background:radial-gradient(circle at 6px 50%,#16324a 2.6px,#0000 3px) 0 0/12px 100%}")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
