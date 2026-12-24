# patch105: flechas de la caída más pequeñas y translúcidas: aparecen, resbalan y se van
s=open('/home/claude/golf/v105.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)
i=s.index("const punG=r=>{");j=s.index("\n",i)
s=s[:i]+"""/* punta de flecha de la caída: relleno y contorno sin solaparse, para que se puedan transparentar */
const puntaG=(()=>{const P=[[0,.68],[-.37,-.42],[0,-.2],[.37,-.42]],n=4,fuera=w=>P.map((b,i)=>{const a=P[(i+n-1)%n],c=P[(i+1)%n],N=(p,q)=>{const x=q[0]-p[0],y=q[1]-p[1],l=Math.hypot(x,y);return[y/l,-x/l]},u=N(a,b),v=N(b,c),k=w/(1+u[0]*v[0]+u[1]*v[1]);return[b[0]+(u[0]+v[0])*k,b[1]+(u[1]+v[1])*k]}),
  red=(Q,r,S)=>{Q.forEach((b,i)=>{const a=Q[(i+n-1)%n],c=Q[(i+1)%n],la=Math.hypot(a[0]-b[0],a[1]-b[1]),lc=Math.hypot(c[0]-b[0],c[1]-b[1]),x=b[0]+(a[0]-b[0])/la*r,y=b[1]+(a[1]-b[1])/la*r;i?S.lineTo(x,y):S.moveTo(x,y);S.quadraticCurveTo(b[0],b[1],b[0]+(c[0]-b[0])/lc*r,b[1]+(c[1]-b[1])/lc*r)});S.closePath();return S};
 const o=red(fuera(.09),.17,new T.Shape());o.holes.push(red(P,.1,new T.Path()));return[new T.ShapeGeometry(red(P,.1,new T.Shape()),4),new T.ShapeGeometry(o,4)].map(g=>g.rotateX(-Math.PI/2))})();
const caeM=(c,o)=>new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{c:{value:new T.Color(c||'#fff')},o:{value:o}},vertexShader:`attribute float al;varying float a;varying vec3 q;uniform vec3 c;void main(){a=al;q=${c?'c':'instanceColor'};gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,fragmentShader:'uniform float o;varying float a;varying vec3 q;void main(){gl_FragColor=vec4(q,a*o);}'});"""+s[j:]
rep("flow=copias(punG(.07),punG(.185),FN,1);flow.visible=false;","flow=copias(puntaG[0],puntaG[1],FN,1),flowA_=new T.InstancedBufferAttribute(new Float32Array(FN),1);flow.material=caeM('',.86);flow.bo.material=caeM(INK,.5);for(const q of puntaG)q.setAttribute('al',flowA_);flow.visible=false;")
rep("z=Math.min(1,Math.sin(k*Math.PI)*1.5)*(.27+q.s*2.4)*(gz?0:clamp(Math.hypot(X-P.x+Math.sin(P.a)*-3.4,F-P.f+Math.cos(P.a)*3.4)/7.5,.62,1.75)*cer(X,F))+(gz&&q.g?Math.min(1,Math.sin(k*Math.PI)*1.5)*LUP.mpp*clamp(8.5+q.s*150,9,15):0);",
"z=gz?q.g?LUP.mpp*clamp(8+q.s*100,8,12.5):0:(.2+q.s*1.7)*clamp(Math.hypot(X-P.x+Math.sin(P.a)*-3.4,F-P.f+Math.cos(P.a)*3.4)/7.5,.7,1.6);flowA_.array[i]=Math.pow(Math.sin(k*Math.PI),.6)*(gz?1:cer(X,F));")
rep("flow.instanceMatrix.needsUpdate=true}","flow.instanceMatrix.needsUpdate=flowA_.needsUpdate=true}")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
