# patch97: enviar la repetición con un enlace (se sube a Supabase y dura 7 días)
s=open('/home/claude/golf/v97.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:100])
    s=s.replace(a,b)
# caja del vídeo: botón de enlace siempre; en el navegador de Instagram es la única opción
rep("""${APPW?`<p class="rcs">${LG('Desde el navegador de Instagram o TikTok no se puede guardar ni mandar el vídeo. Abre Golfinger en Chrome o Safari (menú ··· y «Abrir en el navegador») y créalo allí.','Inside the Instagram or TikTok browser the video can\\'t be saved or sent. Open Golfinger in Chrome or Safari (··· menu, «Open in browser») and make it there.')}</p><button class="lnk x">Cerrar</button>`:`<p class="rcs">Compártelo por WhatsApp, Instagram (reel, historia o mensaje), TikTok o correo.</p><div class="cta"><button class="pill cp">Guardar</button><button class="pill big go">Compartir</button></div><button class="lnk x">Cerrar</button>`}`,q=>{""",
"""${APPW?`<p class="rcs">${LG('Desde el navegador de Instagram o TikTok no se puede guardar el vídeo, pero sí mandarlo con un enlace que dura 7 días.','Inside the Instagram or TikTok browser the video can\\'t be saved, but you can send it with a link that lasts 7 days.')}</p><div class="cta"><button class="pill big ln">${LG('Crear enlace','Create link')}</button></div><div class="lnk2" hidden></div><button class="lnk x">Cerrar</button>`:`<p class="rcs">Compártelo por WhatsApp, Instagram (reel, historia o mensaje), TikTok o correo.</p><div class="cta"><button class="pill cp">Guardar</button><button class="pill big go">Compartir</button></div><button class="lnk ln">${LG('Mandar con un enlace (dura 7 días)','Send as a link (lasts 7 days)')}</button><div class="lnk2" hidden></div><button class="lnk x">Cerrar</button>`}`,q=>{
   const lnB=q.querySelector('.ln'),lnD=q.querySelector('.lnk2');let lnU=null;
   const lnShow=u=>{lnD.hidden=false;lnD.innerHTML=`<input readonly value="${u}"><button class="pill">${LG('Copiar','Copy')}</button><small>${LG('El vídeo se borra a los 7 días.','The video is deleted after 7 days.')}</small>`;const i=lnD.querySelector('input'),c=lnD.querySelector('button');i.onclick=()=>i.select();c.onclick=async()=>{tock();try{await navigator.clipboard.writeText(u);c.textContent=LG('¡Copiado!','Copied!')}catch(e){i.select();try{document.execCommand('copy');c.textContent=LG('¡Copiado!','Copied!')}catch(e2){}}}};
   const lnGo=async()=>{tock();if(lnU){try{await navigator.share({url:lnU,title:'Golfinger',text:txt})}catch(e){}return}lnB.disabled=true;const t0=lnB.textContent;lnB.textContent=LG('Subiendo el vídeo…','Uploading the video…');
    try{lnU=await clipUp(file);lnB.textContent=LG('Compartir el enlace','Share the link');lnB.disabled=false;lnShow(lnU);if(navigator.share){try{await navigator.share({url:lnU,title:'Golfinger',text:txt})}catch(e){}}}
    catch(e){lnB.disabled=false;lnB.textContent=t0;lnD.hidden=false;lnD.innerHTML=`<small>${LG('No se ha podido subir. Prueba otra vez con buena conexión.','Upload failed. Try again with a good connection.')}</small>`}};
   lnB.onclick=lnGo;""")
rep("q.querySelector('.go').onclick=async()=>{tock();if(navigator.canShare&&navigator.canShare({files:[file]})){try{await navigator.share({files:[file],title:'Golfinger',text:txt})}catch(e){if(e.name!=='AbortError')dl()}}else dl()};",
    "q.querySelector('.go').onclick=async()=>{tock();if(navigator.canShare&&navigator.canShare({files:[file]})){try{await navigator.share({files:[file],title:'Golfinger',text:txt})}catch(e){if(e.name!=='AbortError')lnGo()}}else lnGo()};")
rep("if(APPW){q.querySelector('.x').onclick=","if(APPW){lnB.className='pill big ln';q.querySelector('.x').onclick=")
# subida
rep("WEB='https://golfinger.vercel.app/';","""WEB='https://golfinger.vercel.app/';const SBU=API.split('/rest/')[0];
async function clipUp(file){const id=Date.now().toString(36)+Array.from(crypto.getRandomValues(new Uint8Array(10)),x=>(x%36).toString(36)).join('');
 const r=await fetch(SBU+'/storage/v1/object/golf-clips/c/'+id+'.mp4',{method:'POST',headers:{apikey:KEY,Authorization:'Bearer '+KEY,'Content-Type':'video/mp4','x-upsert':'false'},body:file});if(!r.ok)throw new Error('subida '+r.status);return WEB+'v/?c='+id}
""")
rep("video.rcv{","#bx .lnk2{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:center;margin:4px 0}#bx .lnk2 input{min-width:0;font:700 14px Nunito,sans-serif;border:3px solid var(--ink);border-radius:12px;padding:9px 10px;background:#fff;color:var(--ink)}#bx .lnk2 button{padding:8px 14px;font-size:16px}#bx .lnk2 small{grid-column:1/-1;font:700 13px Nunito,sans-serif;opacity:.75;text-align:center}video.rcv{")
open('/home/claude/golf/index.html','w').write(s)
