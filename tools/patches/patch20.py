s=open('v11.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- tipos de palo
r("/* Velocidad máxima de bola de cada palo: se resuelve para que el golpe perfecto vuele su carry. */","""/* ---------- Tipos de palo ----------
   carry, spin: multiplican lo del palo normal; la: grados de salida de más o de menos
   sweet: centro de la cara donde fallar no cuesta nada; miss: cuánto castiga salirse de ahí; hi: cuánto nota pegarle arriba o abajo
   work: cuánto curva; bp: cuánto cambia con la bola adelantada o atrasada; core: pegada al centro, sale el doble de recta
   line, rw, rd, jit (putter): error de línea, castigo del ritmo, margen del ritmo y variación propia de la fuerza */
const N0={carry:1,la:0,spin:1,sweet:0,miss:1,hi:1,work:1,bp:1,core:0,line:1,rw:1,rd:1,jit:0},GEAR={
 wood:{max:{carry:.965,la:1.9,spin:1.16,sweet:.24,miss:.45,hi:.5,work:.85},std:{},low:{carry:1.03,la:-1.5,spin:.80,miss:1.7,hi:1.35}},
 iron:{pd:{carry:1.05,la:1.7,spin:.84,sweet:.22,miss:.5,hi:.55,work:.85,bp:.8},cav:{},blade:{carry:.985,la:-1.3,spin:1.13,miss:1.6,hi:1.3,work:1.45,bp:1.5,core:1}},
 wedge:{rust:{carry:.94,spin:1.22},chrome:{}},
 putt:{blade:{line:1.3,miss:.5,rw:.55,rd:1.5},mallet:{line:.55,sweet:.12,miss:1.25,rw:1.4,rd:.85,jit:.016}}};
for(const k in GEAR)for(const n in GEAR[k])GEAR[k][n]={...N0,...GEAR[k][n],id:n};
const DEF={wood:'std',iron:'cav',wedge:'chrome',putt:'mallet'};for(const c of CLUBS){c.b={carry:c.carry,la:c.la,spin:c.spin};c.g=GEAR[c.kind][DEF[c.kind]];c.vm={}}
function equip(kind,n){const g=GEAR[kind][n]||GEAR[kind][DEF[kind]];for(const c of CLUBS){if(c.kind!==kind)continue;c.g=g;c.carry=c.b.carry*g.carry;c.la=c.b.la+g.la;c.spin=c.b.spin*g.spin;if(kind!=='putt')c.vmax=c.vm[g.id]??=solveV(c)}for(const k in PC)delete PC[k]}
const solveV=c=>{let lo=10,hi=95;for(let i=0;i<26;i++){const m=(lo+hi)/2,t=run(newBall(m,c.la,0,c.spin,0));t.carry<c.carry*YD?lo=m:hi=m}return(lo+hi)/2};
/* Velocidad máxima de bola de cada palo: se resuelve para que el golpe perfecto vuele su carry. */""")
r(" c.vmax=(lo+hi)/2;"," c.vmax=c.vm[c.g.id]=(lo+hi)/2;")
r(" const q=Math.min(1.6,strike*strike),s=Math.min(1,sp);"," const g=c.g,es=Math.sign(strike)*Math.max(0,Math.abs(strike)-g.sweet),q=Math.min(1.6,es*es),s=Math.min(1,sp); /* es: lo que se nota del fallo con este palo */")
r(" const o={bs,sp,path,strike,power:"," const o={bs,sp,path,strike,es,power:")
r("o.v=c.vmax*o.power*(1-.12*Math.min(1,q));o.dir=(path*.35+strike*.5)*hand;","o.v=c.vmax*o.power*(1-.12*g.miss*Math.min(1,q));o.dir=(path*.35+es*.5)*g.line*hand;")
r("if(c.kind!=='wood'&&strike<-1.05)","if(c.kind!=='wood'&&strike<-1.05-g.sweet*.5)")
r("const face=path*.3+strike*1.2,f2p=face-path;","const face=path*.3+es*1.2,f2p=face-path;")
r("(1-(c.kind==='wood'?.17:.21)*Math.min(1.2,q));\n","(1-(c.kind==='wood'?.17:.21)*g.miss*Math.min(1.2,q));\n")
r("o.dir=(face*.85+path*.15)*hand;","o.dir=(face*.85+path*.15)*hand*(g.core&&Math.abs(strike)<.28?.5:1);")
r("(1+(strike<0?.18:-.1)*Math.min(1,q));\n let t=Math.atan(f2p/c.sl)/D2R*1.05;if(c.kind==='wood')t-=strike*7;","(1+(strike<0?.18:-.1)*Math.min(1,q));\n const sl=c.sl/g.work;let t=Math.atan(f2p/sl)/D2R*1.05;if(c.kind==='wood')t-=es*7;")
r("Math.atan(f2p/c.sl)/D2R*1.05));o.curve=cv;","Math.atan(f2p/sl)/D2R*1.05));o.curve=cv;")
r("x=Math.sign(lr)*Math.max(0,Math.abs(lr)-t.dead),o=shot(","u=c.g,x=Math.sign(lr)*Math.max(0,Math.abs(lr)-t.dead*u.rd)*u.rw,o=shot(")
r("if(c.kind==='putt'){o.v*=1-.04*h*h;return o}const k=c.kind==='wood'?.24:c.kind==='iron'?.19:.16;","const g=c.g;if(c.kind==='putt'){o.v*=1-.04*g.miss*h*h;return o}const k=(c.kind==='wood'?.24:c.kind==='iron'?.19:.16)*g.hi;")
r("o.la*=1+(c.kind==='wood'?.13:.06)*h;o.v*=1-.05*h*h;return o};","o.la*=1+(c.kind==='wood'?.13:.06)*g.hi*h;o.v*=1-.05*g.miss*h*h;return o};")
r("const a=Math.abs(p);o.la*=p>0?1+.32*a:1-.34*a;","const a=Math.abs(p)*c.g.bp;o.la*=p>0?1+.32*a:1-.34*a;")
r("return{RC,CD,","return{GEAR,DEF,equip,RC,CD,")
open('p20.html','w').write(s)
