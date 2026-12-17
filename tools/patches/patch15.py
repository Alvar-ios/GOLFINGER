s=open('v091.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- viento: la bola vuela respecto al aire, y el aire se mueve más deprisa cuanto más arriba
r("""function acc(v,w,ax){
 const s=""","""function acc(v0,w,ax,wd,y){
 let v=v0;if(wd){const k=Math.min(1.25,Math.pow(Math.max(.6,y+1)/10,.16));v=[v0[0]-wd[0]*k,v0[1],v0[2]-wd[1]*k]}
 const s=""")
r("const a=acc(b.v,b.w,b.ax),m=b.v.map((x,i)=>x+a[i]*h/2),a2=acc(m,b.w,b.ax);","const a=acc(b.v,b.w,b.ax,b.wind,b.p[1]),m=b.v.map((x,i)=>x+a[i]*h/2),a2=acc(m,b.w,b.ax,b.wind,b.p[1]);")
# ---------- spin según la curva: la cara abierta respecto al recorrido (fade, slice) añade loft y spin; cerrada (draw, hook), los quita
r(" o.tilt=Math.max(-42,Math.min(42,t))*hand;return o}"," o.tilt=Math.max(-42,Math.min(42,t))*hand;\n /* curve: + fade o slice, - draw o hook. Crece con la curva y con la fuerza del golpe, y se frena para no exagerar */\n const cv=Math.max(-42,Math.min(42,Math.atan(f2p/c.sl)/D2R*1.05));o.curve=cv;const k=Math.tanh(cv/22)*(.45+.55*Math.min(1,o.power));o.rpm*=1+.17*k;o.la*=1+.05*k;return o}")
r("/* Bola entre los pies. p:","""/* Altura del impacto en la cara. h: -1 abajo, 0 en el centro, +1 arriba.
   Abajo, la cara roza más la bola: sale más baja y con más spin. Arriba, con menos spin y algo más alta. Lejos del centro se pierde velocidad. */
const high=(o,c,h)=>{if(o.whiff||o.shank)return o;o.high=h;if(c.kind==='putt'){o.v*=1-.04*h*h;return o}const k=c.kind==='wood'?.24:c.kind==='iron'?.19:.16;
 if(!o.thin)o.rpm*=1-k*h;o.la*=1+(c.kind==='wood'?.13:.06)*h;o.v*=1-.05*h*h;return o};
/* Viento. base {v,d}: km/h y rumbo hacia el que sopla (grados desde el norte). Una vuelta tiene un viento dominante y cada golpe lo mueve un poco */
const WMAX=38,gauss=()=>{let u=0;for(let i=0;i<6;i++)u+=Math.random();return(u-3)/.7071};
const windNew=()=>{const v=Math.min(32,Math.max(3,15*Math.sqrt(-Math.log(1-Math.random()*.985)))),q=Math.random(),d=q<.45?50+gauss()*22:q<.70?225+gauss()*22:Math.random()*360; /* en Madrid manda el suroeste; después, el nordeste */
 return{v,d:(d+360)%360,dv:0,dd:0}};
const windShot=w=>{w.dd=Math.max(-24,Math.min(24,w.dd*.7+gauss()*6.5));w.dv=Math.max(-.24,Math.min(.24,w.dv*.65+gauss()*.075));return{v:Math.max(1,Math.min(WMAX,w.v*(1+w.dv))),d:(w.d+w.dd+360)%360}};
/* Bola entre los pies. p:""")
r("return{place,posCarry,","return{high,windNew,windShot,WMAX,place,posCarry,")
open('p15.html','w').write(s)
