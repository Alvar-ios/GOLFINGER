s=open('v21.html',encoding='utf-8').read()
a="const API='https://ejneuibfdtawgaykxbko.supabase.co/rest/v1/rpc/golf_',KEY='sb_publishable_HnIctPA8vUvZyukY4v1DJQ_omyFyVjr',WEB='https://golfinger.vercel.app/';"
assert s.count(a)==1
b="""/* Para desarrollar con tu propia base de datos: abre http://localhost:PUERTO/?db=https://TU-PROYECTO.supabase.co,TU_CLAVE_PUBLICABLE (se recuerda; ?db=off la quita).
   Solo funciona en localhost: en la web pública un enlace nunca puede cambiar la base de datos. */
const DBO=(()=>{if(!['localhost','127.0.0.1'].includes(location.hostname))return null;try{const q=new URLSearchParams(location.search).get('db');if(q==='off')localStorage.removeItem('golfDb');else if(q)localStorage.setItem('golfDb',q);const[u,k]=(localStorage.getItem('golfDb')||'').split(',');return /^https:\\/\\/[a-z0-9]+\\.supabase\\.co$/.test(u)&&k?[u,k]:null}catch(e){return null}})();
const API=(DBO?DBO[0]:'https://ejneuibfdtawgaykxbko.supabase.co')+'/rest/v1/rpc/golf_',KEY=DBO?DBO[1]:'sb_publishable_HnIctPA8vUvZyukY4v1DJQ_omyFyVjr',WEB='https://golfinger.vercel.app/';"""
s=s.replace(a,b)
open('index.html','w',encoding='utf-8').write(s);print('ok')
