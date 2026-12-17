s=open('v27.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b)
# villancicos: en Navidad sustituyen a la banda sonora; se descargan solo entonces
rep("let mG=null,mN=0,mS_=null,mEnd=0,mBusy=0,mLv=-1;",
"""if(window.NAVIDAD)SONG.splice(0,SONG.length,{u:'navidad/villancico0.m4a',t:'Jingle Balls',s:0,e:99,L:20},{u:'navidad/villancico1.m4a',t:'We Wish You a Merry Birdie',s:0,e:99,L:20},{u:'navidad/villancico2.m4a',t:'Deck the Greens',s:0,e:99,L:20});
let mG=null,mN=0,mS_=null,mEnd=0,mBusy=0,mLv=-1;""")
rep("if(!q.b){const t=atob($(q.id).textContent),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);q.b=await new Promise((y,n)=>AC.decodeAudioData(u.buffer,y,n));",
"if(!q.b){let ab;if(q.u)ab=await(await fetch(q.u)).arrayBuffer();else{const t=atob($(q.id).textContent),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);ab=u.buffer}q.b=await new Promise((y,n)=>AC.decodeAudioData(ab,y,n));")
# mucha nieve en el fondo de la home
rep("const gU={xm:{value:window.NAVIDAD?1:0},","const gU={xm:{value:window.NAVIDAD?1:0},hs:{value:0},")
rep("uniform vec2 cp;uniform float xm;","uniform vec2 cp;uniform float xm,hs;")
a="c=mix(c,haze,smoothstep(120.,620.,d)*.92);"
assert s.count(a)==1
rep(a,"if(xm>.5&&hs>0.){float dr=n(w*.05)*.6+n(w*.21)*.3+n(w*1.1)*.1;vec3 S2=mix(vec3(.97,.98,1.),vec3(.80,.86,.95),smoothstep(.35,.8,dr))*(1.-.035*st(w.y,18.));c=mix(c,S2,hs*(1.-.55*smoothstep(.70,.80,n(w*.33)*.7+n(w*1.6)*.3)));}\n  "+a)
rep("function xmTick(){","function xmTick(){gU.hs.value=lerp(gU.hs.value,document.body.classList.contains('menu')?1:0,.08);")
open('index.html','w',encoding='utf-8').write(s);print('ok',len(s))
s=open('index.html',encoding='utf-8').read()
rep("dry:{value:0},sn:{value:0},","dry:{value:0},sn:{value:0},hs:gU.hs,")
rep("uniform float time,len,dry,sn;","uniform float time,len,dry,sn,hs;")
rep("c=mix(c,vec3(.93,.96,1.)*(.88+.12*hue),sn);","c=mix(c,vec3(.93,.96,1.)*(.88+.12*hue),max(sn,hs));")
open('index.html','w',encoding='utf-8').write(s);print('ok2')
