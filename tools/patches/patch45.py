s=open('v29.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b)
rep("window.NAVIDAD=(()=>{try{const q=new URLSearchParams(location.search).get('navidad');if(q!==null)return q!=='0'}catch(e){}return NAVIDAD_ACTIVA})();",
"window.NAVIDAD=(()=>{try{const q=new URLSearchParams(location.search).get('navidad');if(q!==null)return q!=='0';const l=localStorage.getItem('golfXmas');if(l!==null)return l==='1'}catch(e){}return NAVIDAD_ACTIVA})();")
rep('<div id="menu">','<div id="menu"><div id="devX" aria-hidden="true"></div>')
rep("#lgC{position:absolute;","#devX{position:absolute;left:0;top:0;width:96px;height:96px;z-index:6;-webkit-tap-highlight-color:transparent;touch-action:manipulation}\n#lgC{position:absolute;")
rep("function xmTick(){","""/* botón invisible para los desarrolladores: 3 toques seguidos en la esquina superior izquierda del menú encienden o apagan la Navidad en este móvil */
{let n=0,t=0;$('devX').addEventListener('pointerdown',e=>{e.preventDefault();const k=performance.now();n=k-t<900?n+1:1;t=k;if(n>=3){n=0;try{localStorage.setItem('golfXmas',window.NAVIDAD?'0':'1')}catch(_){}try{navigator.vibrate&&navigator.vibrate(60)}catch(_){}location.replace(location.pathname)}})}
function xmTick(){""")
open('index.html','w',encoding='utf-8').write(s);print('ok')
