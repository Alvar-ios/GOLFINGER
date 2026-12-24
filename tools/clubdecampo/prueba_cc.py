# versión de prueba privada (artefacto): el juego con el campo nuevo abierto, sin conexión con la base de datos real
import re,os,shutil,subprocess
D='/home/claude/golf/prueba_cc';os.makedirs(D+'/campos',exist_ok=True);os.makedirs(D+'/musica',exist_ok=True)
s=open('/home/claude/golf/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
# nada de esta versión puede tocar la base de datos de la web
s=s.replace('https://ejneuibfdtawgaykxbko.supabase.co','https://sin-conexion.invalid');s=re.sub(r'sb_publishable_[A-Za-z0-9_\-]+','x',s);assert 'supabase.co\'' not in s.replace('\\.supabase\\.co','')
# cabecera
i=s.index('<title>');j=s.index('<link rel="icon"');k=s.index('>',s.index('rel="manifest"'))+1
s=s[:i]+'''<title>Golfinger, Club de Campo</title>
<meta name="claude:search" content="Versión de prueba de Golfinger, un juego de golf 3D de dibujos que se juega con un dedo. Trae un campo nuevo, el Recorrido Negro del Club de Campo Villa de Madrid, con sus 18 hoyos, encinas, pinos, un arroyo y el horizonte de Madrid. Se elige 18 hoyos, 9 o un hoyo suelto. No guarda resultados en las tablas.">
<meta name="theme-color" content="#8fd8f5">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<script>try{if(!localStorage.getItem('ccIni')){localStorage.setItem('ccIni','1');localStorage.setItem('golfNormal','1');localStorage.setItem('golfPru',JSON.stringify({cc:1}));const c=JSON.parse(localStorage.getItem('golpeo')||'{}');localStorage.setItem('golpeo',JSON.stringify(Object.assign({lang:'es',tu:1,shots:9,tee:'amarillas'},c,{campo:'k'})))}}catch(e){}</script>'''+s[k:]
# si el navegador no deja guardar, el campo sale igual y sin nieve
rep("PRU=(()=>{if(window.GAPP)return{};try{return JSON.parse(localStorage.getItem('golfPru'))||{}}catch(e){return{}}})()","PRU=(()=>{try{return JSON.parse(localStorage.getItem('golfPru'))||{cc:1}}catch(e){return{cc:1}}})()")
rep('const NAVIDAD_ACTIVA=true&&','const NAVIDAD_ACTIVA=(()=>{try{return !!localStorage.getItem("ccIni")}catch(e){return false}})()&&')
# lo que no hace falta para probar: Valderrama, la voz y los títulos de las canciones con nombres propios
s,n=re.subn(r'<script type="application/json" id="campoV[V-Z]">[\s\S]*?</script>\n?','',s);assert n==5,n
s,n=re.subn(r'(<script type="text/plain" id="bokD">)[\s\S]*?(</script>)',r'\1\2',s);assert n==1,n
rep("if(window.GAPP){const N={'Nokie Golf Song'","if(1){const N={'Nokie Golf Song'")
rep('musica/sunny-resort-groove.m4a','musica/sunny-resort-groove.mp3')
# guardar vídeos no va en esta versión: fuera esos botones
rep('</head>','<style>#eRw,#eRh,#rcB{display:none!important}</style></head>',s.count('</head>'))
# entra directamente en el campo nuevo
rep('</body>','<script>addEventListener("load",()=>setTimeout(()=>{try{const L=window.lab;if(L.cfg.campo==="k"&&document.body.classList.contains("menu")){L.page(3);(async()=>{for(const k of["KK","KL","KM","KN"])await L.loadTile(k).catch(()=>{})})()}}catch(e){}},1100))</script></body>')
open(D+'/index.html','w',encoding='utf-8').write(s);print('index',len(s.encode()))
for f in os.listdir('/home/claude/golf/campos'):
    if f.endswith('.jpg'):shutil.copy('/home/claude/golf/campos/'+f,D+'/campos/'+f)
shutil.copy('/home/claude/golfinger/icon.svg',D+'/icon.svg')
if not os.path.exists(D+'/musica/sunny-resort-groove.mp3'):subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/golfinger/musica/sunny-resort-groove.m4a','-b:a','128k',D+'/musica/sunny-resort-groove.mp3'],check=True)
for r,_,fs in os.walk(D):
    for f in fs:print(os.path.relpath(os.path.join(r,f),D),os.path.getsize(os.path.join(r,f)))
