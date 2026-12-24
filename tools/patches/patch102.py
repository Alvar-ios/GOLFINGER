# patch102: lupa del green. Un botón en la vista de apuntar lleva la cámara encima del green: caídas, bandera y dónde bota la bola; arrastrando se mueve
s=open('/home/claude/golf/v102.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)
# botón
rep('<button id="movB" class="pill ic"','<button id="grB" class="pill ic" aria-label="Ver el green de cerca"><svg width="28" height="28" viewBox="0 0 26 26" fill="none" stroke="#16324a" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8.600"/><path d="M17.500 17.500 23.500 23.500"/><path d="M8.800 15.500V6l6 2.400-6 2.400" fill="#ff5a3c" stroke-width="2.200"/></svg></button>\n    <button id="movB" class="pill ic"')
rep("body.map #mapB,body.pick #movB{background:var(--sun)}","body.map #mapB,body.pick #movB,body.gv #grB{background:var(--sun)}#grB{display:none}body.aim:not([data-z=range]):not(.pick) #grB{display:grid}")
# estado y cálculo
rep("$('mapB').onclick=()=>{audio();const on=!(S.ph==='aim'&&S.map);S.map=on?1:0;","$('grB').onclick=()=>{audio();if(S.ph!=='aim'||!P.c)return;tock();S.map=0;S.mT=null;body.remove('map');S.gv=S.gv?0:1;body.toggle('gv',!!S.gv);if(S.gv)gvBox();pose();toAim()};\n$('mapB').onclick=()=>{audio();S.gv=0;body.remove('gv');const on=!(S.ph==='aim'&&S.map);S.map=on?1:0;")
rep("function toAddr(){S.map=0;","function toAddr(){S.gv=0;body.remove('gv');S.map=0;")
rep("S.map=0;kMap=0;body.remove('map','intro','end');","S.gv=0;kGv=0;S.map=0;kMap=0;body.remove('gv','map','intro','end');")
rep("const show2=()=>{","""/* lupa del green: caja del green mirado desde la bola, para encuadrarlo entero */
let kGv=0;const LUP={c:[0,0],w:9,l:9,mpp:.08,h:40};
function gvBox(){const dx=P.c[0]-P.x,df=P.c[1]-P.f,d=Math.hypot(dx,df)||1,ux=dx/d,uf=df/d;let a0=1e9,a1=-1e9,b0=1e9,b1=-1e9;for(const q of[...flowA,{X:P.c[0],F:P.c[1]}]){const a=q.X*ux+q.F*uf,b=q.X*uf-q.F*ux;a0=Math.min(a0,a);a1=Math.max(a1,a);b0=Math.min(b0,b);b1=Math.max(b1,b)}
 const A=(a0+a1)/2,B=(b0+b1)/2;LUP.c=[A*ux+B*uf,A*uf-B*ux];LUP.w=Math.max(6,(b1-b0)/2+2.6);LUP.l=Math.max(6,(a1-a0)/2+2.6)}
/* dónde bota un golpe perfecto con este palo: con la cuesta de verdad en Fácil y Normal; en Real, el dato del palo en llano, como siempre */
const botaEn=()=>putt()?0:sh()?S.cd:cfg.assist==='real'||!FB?reach():FB[FB.length-1][2];
const show2=()=>{""")
rep("aimA.D=S.cd||D;","if(S.gv){const L=botaEn();aimC.on=L>.5;S.gl=L;if(L>.5){aimC.position.set(0,gs(0,-L)+.06,-L);aimC.scale.setScalar(.95)}}aimA.D=S.gv&&S.gl>.5?S.gl:S.cd||D;")
rep("if(aimC.on)tumba(aimC,0,-S.cd)}","if(aimC.on)tumba(aimC,0,aimC.position.z)}")
# en la vista de apuntar, el aro y la flecha también donde bota de verdad (con la cuesta), salvo en Real
rep("?carAt(Math.min(1,bsAt(pinD()))):reach();aimL.D=D;","?carAt(Math.min(1,bsAt(pinD()))):zone==='hole'&&isFull()?botaEn():reach();aimL.D=D;")
# visibilidad y tamaños
rep("flow.visible=!!G&&S.ph==='aim'&&!S.pick&&sty!=='range'&&!S.map;","flow.visible=!!G&&S.ph==='aim'&&!S.pick&&(sty!=='range'||S.gv&&kGv>.4)&&!S.map;")
rep("aimL.visible=aimR.visible=S.ph==='aim'&&!S.pick;","aimL.visible=S.ph==='aim'&&!S.pick;aimR.visible=aimL.visible&&!S.gv;")
rep("aimA.visible=S.ph==='aim'&&(ST()==='range'||S.cd>0)&&kMap<.1;","aimA.visible=S.ph==='aim'&&(S.gv?S.gl>.5:ST()==='range'||S.cd>0)&&kMap<.1;aimA.quaternion.copy(cam.quaternion);")
rep("function aimDots(){const D=aimL.D,mp=aimL.mp;if(!D)return;","function aimDots(){const D=aimL.D,mp=aimL.mp;if(!D)return;if(kGv>.5){gvDots();return}")
rep("/* puntos hacia el objetivo:","""function gvDots(){const L=S.gl>.5?S.gl:pinD(),n=9,ph=clock*.5%1,W=2*LUP.l+10,r0=LUP.mpp*4.4;for(let i=0;i<44;i++){const u=(i+ph)/n,f=L-1.4-(1-u)*W;if(i<n&&f>.4){pO.rotation.set(0,0,0);pO.position.set(0,gs(0,-f)+r0*.8,-f);pO.scale.setScalar(r0*clamp(Math.min(u,1-u)*n*1.3))}else pO.scale.setScalar(0);pO.updateMatrix();aimL.setMatrixAt(i,pO.matrix)}aimL.instanceMatrix.needsUpdate=true;aimA.s=LUP.mpp*17}
/* puntos hacia el objetivo:""")
rep("return clamp((5.4-Math.hypot(X-P.x-hx*k,F-P.f-hf*k))/1.6)};","return clamp((5.4-Math.hypot(X-P.x-hx*k,F-P.f-hf*k))/1.6)},gz=kGv>.4;")
rep("*clamp(Math.hypot(X-P.x+Math.sin(P.a)*-3.4,F-P.f+Math.cos(P.a)*3.4)/7.5,.62,1.75)*cer(X,F);","*(gz?0:clamp(Math.hypot(X-P.x+Math.sin(P.a)*-3.4,F-P.f+Math.cos(P.a)*3.4)/7.5,.62,1.75)*cer(X,F))+(gz&&q.g?Math.min(1,Math.sin(k*Math.PI)*1.5)*LUP.mpp*clamp(8.5+q.s*150,9,15):0);")
rep("flowA.push({X,F,s,","flowA.push({X,F,s,g:j%2===0&&(i+(j/2&1))%2===0,")
rep("const X=q.X+q.dx*(k-.5)*.7,F=q.F+q.df*(k-.5)*.7,","const vv=gz?1.5:.7,X=q.X+q.dx*(k-.5)*vv,F=q.F+q.df*(k-.5)*vv,")
rep("k=kMap>.4?pinD()*.035+4:","k=kMap>.4?pinD()*.035+4:kGv>.4?LUP.mpp*36:")
rep("const m=S.map&&S.ph==='aim'?1:0;kMap+=","kGv+=clamp((S.gv&&S.ph==='aim'?1:0)-kGv,-dt/.45,dt/.55);const m=S.map&&S.ph==='aim'?1:0;kMap+=")
rep("else if(S.ph==='fly'){kPk=0;","else if(S.ph==='fly'){kPk=0;kGv=0;")
# cámara: detrás y encima del green, mirando en la dirección del golpe
rep(" if(kPk>0&&I){ /* chip:",""" if(kGv>0&&I){const e=ease(kGv),dr=V(cupL.x,0,cupL.z).normalize(),t=Math.tan(cam.fov/114.59),tl=1.12,sn=Math.sin(tl),cs=Math.cos(tl),pt=W<H,h=Math.max(LUP.w/(t*cam.aspect*(pt?.92:.62)),LUP.l*sn/(t*(pt?.60:.66)),14),c=V(LUP.c[0],0,-LUP.c[1]).applyMatrix4(world.matrix);
  c.y=cupL.y;LUP.mpp=2*h*t/H;LUP.h=h;c.addScaledVector(dr,-(pt?.055:.02)*2*h*t/sn);const p=V(c.x-dr.x*h*cs,c.y+h*sn,c.z-dr.z*h*cs);M4.lookAt(p,c,up);fQ.setFromRotationMatrix(M4);cam.position.lerp(p,e);cam.quaternion.slerp(fQ,e)}
 if(kPk>0&&I){ /* chip:""")
# arrastrar: el aro sigue al dedo
rep("else S.dd=(S.dd||0)+(e.clientX-S.lx)*SENS[ST()]}","else S.dd=(S.dd||0)+(e.clientX-S.lx)*(S.gv?LUP.mpp/Math.max(4,S.gl>.5?S.gl:pinD()):SENS[ST()])}")
# texto de arriba: cuánto se queda corta o se pasa
rep("$('info').textContent=zone==='range'?'':","$('info').textContent=S.gv&&am&&S.gl>.5?gvTxt():zone==='range'?'':")
rep("function label(){","const gvTxt=()=>{const e=D(S.gl*Math.cos(Math.atan2(cupL.x,-cupL.z)))-D(d2()),n=Math.abs(e),t=num(n,n<10&&sh()?1:0)+' '+U(),es=cfg.lang==='es';return n<(sh()?.5:1)?es?'Bota a la altura del hoyo':'Lands pin high':e<0?(es?'Bota '+t+' antes del hoyo':'Lands '+t+' short'):es?'Bota '+t+' después del hoyo':'Lands '+t+' long'},d2=()=>Math.hypot(cupL.x,cupL.z);\nfunction label(){")
rep("S.map?'Toca o arrastra en el mapa para elegir a dónde va la bola':","S.map?'Toca o arrastra en el mapa para elegir a dónde va la bola':S.gv?'Arrastra para mover la línea. Las flechas marcan la caída':")
rep("):y0,H<520?92:104,H-","):y0,H<520?64:104,H-")
# manual
rep("['Swing Real','La barra lleva tu chuleta:","['Lupa','Al apuntar, el botón de la bandera te enseña el green desde arriba: sus caídas y dónde bota la bola, sin contar el viento. Arrastra para moverla y cambia de palo ahí mismo.'],['Swing Real','La barra lleva tu chuleta:")
def en(d):
    global s
    import json
    k=s.index('var D={');cab=s[k:s.index('};',k)];n={a:b for a,b in d.items() if json.dumps(a,ensure_ascii=False)+': ' not in cab}
    s=s[:k]+'var D={'+''.join(json.dumps(a,ensure_ascii=False)+': '+json.dumps(b,ensure_ascii=False)+', ' for a,b in n.items())+s[k+len('var D={'):]
en({"Arrastra para mover la línea. Las flechas marcan la caída":"Drag to move the line. The arrows show the slope","Ver el green de cerca":"Zoom in on the green","Lupa":"Green view","Al apuntar, el botón de la bandera te enseña el green desde arriba: sus caídas y dónde bota la bola, sin contar el viento. Arrastra para moverla y cambia de palo ahí mismo.":"While aiming, the flag button shows you the green from above: its slopes and where the ball lands, not counting the wind. Drag to move it, and change clubs right there."})
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
