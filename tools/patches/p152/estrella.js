/* la estrella de Oriente: ocho puntas, con el rayo de abajo más largo, y la cola hacia arriba. La usan la portada (en enero) y el campo de los Reyes */
const estM=u=>new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:u,vertexShader:'varying vec2 u;uniform vec3 at;uniform float s;void main(){u=position.xy;vec4 c=modelViewMatrix*vec4(at,1.);c.xy+=position.xy*s;gl_Position=projectionMatrix*c;}',
 fragmentShader:`precision highp float;varying vec2 u;uniform float time,fg,no;
 float ra(vec2 p,float l,float w){p=abs(p);return 1.-smoothstep(0.,1.,p.x/max(w*pow(max(1.-p.y/l,0.),1.6),1e-4));}
 void main(){vec2 p=u-vec2(0.,.22);float r=length(p),t=.5+.5*sin(time*2.1),b=1.+.08*t;vec2 q=vec2(p.x+p.y,p.y-p.x)*.7071;
  /* ocho puntas: cuatro largas y cuatro cortas; la de abajo, la más larga */
  float la=p.y<0.?1.05:.50,e=max(max(ra(p,la*b,.085),ra(p.yx,.44*b,.075)),max(ra(q,.25*b,.06),ra(q.yx,.25*b,.06))*.95);e=max(e,1.-smoothstep(.085,.10,r));
  /* la cola, hacia arriba */vec2 d=normalize(vec2(-.80,.60)),n=vec2(-d.y,d.x);float a=dot(p,d),o=dot(p,n)+.16*a*a,w=.03+.17*a,c=step(0.,a)*(1.-smoothstep(w*.35,w,abs(o)))*(1.-smoothstep(.15,.95,a))*(.72+.28*sin(o*60.+a*5.-time*1.5));
  float h=exp(-r*5.2)*.75+exp(-r*16.)*.6;vec3 col=mix(vec3(1.,.80,.25),vec3(1.,.99,.90),smoothstep(.35,.95,e));
  float al=clamp(max(e,max(c*.62,h*(.75+.25*t))),0.,1.)*(1.-smoothstep(.86,1.,max(abs(u.x),abs(u.y))));col=mix(vec3(1.,.84,.38),col,smoothstep(.1,.5,e));gl_FragColor=vec4(col,al*fg);}`});
