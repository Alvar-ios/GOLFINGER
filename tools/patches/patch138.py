"""138: putts de los vídeos. golfinger.vercel.app/putt abre el juego con la bola donde la dejó un jugador y se intenta las veces que se quiera.
No cuenta para tablas, hándicap ni estadísticas. No cambia nada de lo que ya había.
Uso: python3 tools/patches/patch138.py index.html"""
import sys,os
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p138',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R("/* en el panel de pruebas se puede elegir cualquiera de los siete */",P('putt.js')+"/* en el panel de pruebas se puede elegir cualquiera de los siete */")
R("if(was.mode==='hole'){RD.in=1;sendLive(1);after(1,endHole);return}","if(was.mode==='hole'){RD.in=1;sendLive(1);after(1,endHole);return}if(RND.ev&&RND.ev.pt){ptOtra();return}")
R("function evFin(last,e){if(!last)return;","function evFin(last,e){if(RND.ev.pt){ptFin(e);return}if(!last)return;")
R("const again=()=>{if(RND.ev){","const again=()=>{if(RND.ev&&RND.ev.pt){ptHoyo();return}if(RND.ev){")
R("body.remove('lockI','ev');restore();save()}","body.remove('lockI','ev','pt');restore();save()}")
R("$('eRt').onclick=$('tjR').onclick=()=>{tock();challenge()}","$('eRt').onclick=$('tjR').onclick=()=>{tock();if(RND.ev&&RND.ev.pt){ptReta();return}challenge()}")
R("async function openLink(){const q=new URLSearchParams(location.search);","async function openLink(){const q=new URLSearchParams(location.search);if(q.has('putt')){const n=+q.get('putt')||1;try{history.replaceState(null,'',location.pathname)}catch(e){}setTimeout(()=>ptGo(n),0);return}")
R("</style><!-- valderrama-2 -->","body.pt #end #eR,body.pt #end #eL,body.pt #end #eRw{display:none!important}\n</style><!-- valderrama-2 -->")
R("if(q.has('h'))return'enlace de hoyo';","if(q.has('h'))return'enlace de hoyo';if(q.has('putt'))return'enlace del putt';")
open(f,'w',encoding='utf-8').write(s);print('ok 138',len(s))
