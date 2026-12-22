# patch96: el vídeo de la repetición nunca se comparte como enlace blob (no sirve fuera del móvil que lo crea)
s=open('/home/claude/golf/v96.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:100])
    s=s.replace(a,b)
rep("""box(`<h2 class="big">${many?'Tu hoyo':'Tu repetición'}</h2><video class="rcv" src="${url}" playsinline loop controls></video><p class="rcs">Compártelo por WhatsApp, Instagram (reel, historia o mensaje), TikTok o correo.</p><div class="cta"><button class="pill cp">Guardar</button><button class="pill big go">Compartir</button></div><button class="lnk x">Cerrar</button>`,q=>{
   const v=q.querySelector('video');v.play().catch(()=>{v.muted=true;v.play().catch(()=>{})});
   q.querySelector('.cp').onclick=()=>{tock();dl()};
   q.querySelector('.go').onclick=""",
"""const APPW=/Instagram|FBAN|FBAV|FB_IAB|TikTok|musical_ly|BytedanceWebview|Line\\//.test(navigator.userAgent),LG=(a,b)=>cfg.lang==='es'?a:b;
  box(`<h2 class="big">${many?'Tu hoyo':'Tu repetición'}</h2><video class="rcv" src="${url}" playsinline loop controls controlslist="nodownload noremoteplayback" disablepictureinpicture disableremoteplayback></video>${APPW?`<p class="rcs">${LG('Desde el navegador de Instagram o TikTok no se puede guardar ni mandar el vídeo. Abre Golfinger en Chrome o Safari (menú ··· y «Abrir en el navegador») y créalo allí.','Inside the Instagram or TikTok browser the video can\\'t be saved or sent. Open Golfinger in Chrome or Safari (··· menu, «Open in browser») and make it there.')}</p><button class="lnk x">Cerrar</button>`:`<p class="rcs">Compártelo por WhatsApp, Instagram (reel, historia o mensaje), TikTok o correo.</p><div class="cta"><button class="pill cp">Guardar</button><button class="pill big go">Compartir</button></div><button class="lnk x">Cerrar</button>`}`,q=>{
   const v=q.querySelector('video');v.oncontextmenu=e=>e.preventDefault();v.play().catch(()=>{v.muted=true;v.play().catch(()=>{})});
   if(APPW){q.querySelector('.x').onclick=()=>{tock();unbox();setTimeout(()=>{try{URL.revokeObjectURL(url)}catch(e){}},400)};return}
   q.querySelector('.cp').onclick=()=>{tock();dl()};
   q.querySelector('.go').onclick=""")
rep("video.rcv{","video.rcv{-webkit-touch-callout:none;-webkit-user-select:none;user-select:none;")
open('/home/claude/golf/index.html','w').write(s)
