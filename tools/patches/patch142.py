"""142: HUD nuevo, SIN PUBLICAR (interruptor «hu» del modo pruebas). Una sola versión, la de pocos datos, y después de cada golpe dice si la has abierto o cerrado y cuánto te ha costado.
Código en p142/hud.js y p142/hud.css. No cambia físicas ni distancias. Uso: python3 tools/patches/patch142.py index.html"""
import sys,os
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p142',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ---------- interruptor
R("p3:0},PRU=(()=>","p3:0,hu:0},PRU=(()=>")
R("const PRUL=[","const PRUL=[['hu','HUD nuevo','Una sola versión, con pocos datos: en rojo lo que falta al hoyo, en el palo lo que vuela, y después de cada golpe, si la has abierto o cerrado.'],")
R("function pruPon(){","function pruPon(){huVe();")
R("/* aviso corto al parar la bola; con «Todos» sale la ficha de siempre */\n",P('hud.js')+"/* aviso corto al parar la bola; con «Todos» sale la ficha de siempre */\n")
R("/* ---------- HUD ---------- */\n","/* ---------- HUD ---------- */\n/* HU: el HUD nuevo. TD: «Todos los datos», que solo queda mientras el nuevo esté en pruebas */\nconst HU=()=>pru('hu'),TD=()=>!!+cfg.hud&&!HU();\n")
# ---------- donde antes se miraba «Todos los datos»
R("if(res.word&&(cfg.hud||!/^","if(res.word&&(TD()||!/^")
R("res.plug=b.plug;if(cfg.hud&&k==='green'","res.plug=b.plug;if(TD()&&k==='green'")
R("const show2=()=>{if(!cfg.hud)return;","const show2=()=>{if(!TD())return;")
R("function show(){if(!cfg.hud){","function show(){if(!TD()){")
R("sl=Math.abs(u)<3?'':u>0?' ↗':' ↘',all=cfg.hud;$('cName').textContent=club().name;","sl=Math.abs(u)<3?'':u>0?' ↗':' ↘',all=TD();$('cName').textContent=club().name;if(HU()){huInfo();return}")
R("document.body.classList.toggle('all',!!+cfg.hud);","document.body.classList.toggle('all',TD());")
# ---------- lo que falta al hoyo, siempre en rojo junto a la bandera; también en el putt
R("if(S.ph==='aim'&&!S.pick&&P.c&&zone!=='putt'&&sty!=='putt'){","if(S.ph==='aim'&&!S.pick&&P.c&&(HU()||zone!=='putt'&&sty!=='putt')){")
R("if((cfg.hud&&sty==='range'||cfg.mtr&&S.cd>0)&&","if((TD()&&sty==='range'||cfg.mtr&&S.cd>0&&!putt())&&")
R("if(kMap>.9||(kMap===0&&!cfg.hud))tg('tgP',V(cupL.x,cupL.y+(kMap>.5?6:cup.p.scale.y*1.95),cupL.z),num(D(pinD()))","if(kMap>.9||(kMap===0&&!TD()))tg('tgP',V(cupL.x,cupL.y+(kMap>.5?6:cup.p.scale.y*1.95),cupL.z),HU()?alHoyo():num(D(pinD()))")
R("if(q.z>1||Math.abs(q.x)>1.05||Math.abs(q.y)>1)return;","const sd=HU()&&id==='tgP'&&kMap===0&&kGv===0&&q.z<1&&Math.abs(q.x)>.98&&q.y>-1?q.x:0;if(!sd&&(q.z>1||Math.abs(q.x)>1.05||(HU()&&id==='tgP'?q.y<-1:Math.abs(q.y)>1)))return;el.classList.toggle('sd',!!sd);if(sd)t=sd>0?t+' ›':'‹ '+t;")
R("el.textContent=t;const x=clamp((q.x+1)/2*W,44,W-44)","el.textContent=t;const mx=HU()?Math.max(44,el.offsetWidth/2+((1-q.y)/2*H<256?64:8)):44,x=clamp((q.x+1)/2*W,mx,W-mx)")
# ---------- en vuelo
R("&&!res.shown){if(cfg.hud){$('card')","&&!res.shown){if(TD()){$('card')")
R("if(t!==bigT)$('fD').textContent=bigT=t}}","if(t!==bigT)$('fD').textContent=bigT=t;if(HU())huVuela()}}")
R(" $('fV').textContent=num(res.v*MPH,putt()?1:0);"," if(HU())huVe();$('fV').textContent=num(res.v*MPH,putt()?1:0);")
# el viento no mueve los putts: ahí no sale
R("body.toggle('wi',v>0);if(!v)return;","body.toggle('wi',v>0&&!(HU()&&putt()));if(!v)return;")
# ---------- cómo ha salido el swing y por qué
R("if(c.g.jit&&!res.whiff)res.v*=1+c.g.jit*","if(c.g.jit&&!res.whiff)res.v*=res.jt=1+c.g.jit*")
R("||'Centro';$('imp').classList.add('on')}","||'Centro';if(HU())huSw();$('imp').classList.add('on')}")
R("res.club=cfg.club;res.sc=sc;","res.club=cfg.club;res.sc=sc;res.kg=KG;")
R("const L=res.left,h=drawn(),why=res.keep?res.msg.split('. ')[0].replace(/\\.$/,''):'',bk=h>1?","const L=res.left,h=drawn(),hu=HU(),why=hu?putt()?'':huPor():res.keep?res.msg.split('. ')[0].replace(/\\.$/,''):'',bk=hu?'':h>1?")
R("a '+far(L),putt()?'':why||bk||windTxt());","a '+far(L),putt()?hu?huPutt():'':why||bk||windTxt());")
R("else toast('A '+far(L),zone==='putt'?res.msg.","else toast('A '+far(L),zone==='putt'?hu?huPutt():res.msg.")
# 99,6 cm es un metro, no «100 cm»
R("m<1&&cfg.unit==='m'?Math.round(m*100)+' cm'","m<.995&&cfg.unit==='m'?Math.round(m*100)+' cm'")
# ---------- manual
R("['Hook, slice','Lo mismo, pero pasado de rosca: más de 8 grados.']])","['Hook, slice','Lo mismo, pero pasado de rosca: más de 8 grados.'],...(pru('hu')?[[LX('Abierta, cerrada','Open, closed'),LX('Después de cada golpe, la ficha de abajo te dice si la has abierto (fade, slice) o cerrado (draw, hook) y cuánto.','After each shot, the card at the bottom tells you whether you left it open (fade, slice) or closed (draw, hook), and by how much.')]]:[])])")
# ---------- estilos
R("/* fin de hoyo */\n#end>.pill{",P('hud.css')+"/* fin de hoyo */\n#end>.pill{")
open(f,'w',encoding='utf-8').write(s);print('ok 142')
