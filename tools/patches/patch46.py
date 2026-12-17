s=open('v30.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b)
# prácticas: bastante más nieve en el campo (los greens y el tee siguen limpios)
rep("c=mix(c,SN,xm*.9*smoothstep(.6,.7,n(w*.07)*.6+n(w*.3)*.4));","c=mix(c,SN,xm*.95*(1.-smoothstep(.6,.7,n(w*.06)*.6+n(w*.27)*.4)));")
# campos: semirough con más trozos de nieve y calles con algo de nieve suelta
rep("SR=mix(SR,SN,xm*smoothstep(.56,.66,n(w*.32)*.6+g2*.4));","SR=mix(SR,SN,xm*smoothstep(.46,.58,n(w*.32)*.6+g2*.4));")
rep("c=mix(c,fw,in_(a.x,0.)*mix(.55,1.,q));","c=mix(c,fw,in_(a.x,0.)*mix(.55,1.,q));c=mix(c,mix(c,SN,.14),xm*in_(a.x,0.));c=mix(c,SN,xm*in_(a.x,0.)*.85*smoothstep(.54,.64,n(w*.09)*.6+n(w*.45)*.4));")
# música: si los villancicos no se pueden cargar, suena la banda sonora normal en vez de nada
rep("if(window.NAVIDAD)SONG.splice(","const SONG0=SONG.slice();if(window.NAVIDAD)SONG.splice(")
rep("mS_={s:c,g,end:n+q.L,pl:pl||1}}catch(e){}finally{mBusy=0}}","mS_={s:c,g,end:n+q.L,pl:pl||1}}catch(e){if(SONG[mN]&&SONG[mN].u){console.warn('villancico',e);SONG.splice(0,SONG.length,...SONG0);mN=0;setTimeout(()=>music(1),50)}}finally{mBusy=0}}")
open('index.html','w',encoding='utf-8').write(s);print('ok')
