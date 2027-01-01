"""155: nombres sin repetir (pedido por Álvaro el 1 de enero). Si está cogido, dice que lo está, propone dos libres y recuerda cómo entrar si eres tú. La regla está en el servidor (supabase/nombres_unicos.sql). Va después del 154"""
import sys
f=sys.argv[1];s=open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
R("x.gone=j&&j.code==='P0002';","x.gone=j&&j.code==='P0002';x.libre=j&&j.code==='P0001'&&j.hint?String(j.hint).split('|').slice(0,2):null;")
R("async function join(q){","""/* nombre cogido: e, el error · er, dónde se dice · inp, dónde se escribe · alta, si es una cuenta nueva */
const nomCog=(e,er,inp,alta)=>{if(!e.libre){er.textContent=e.message;return}er.innerHTML=`${LX('Ese nombre ya lo tiene otro jugador.','Another player already has that name.')}<span class="nlb">${e.libre.map(n=>`<button type="button" class="pill">${hx(n)}</button>`).join('')}</span>${alta?`<small>${LX('¿Eres tú? Entra con tu cuenta, aquí abajo.','Is it you? Use your account, below.')}</small>`:''}`;er.querySelectorAll('button').forEach(b=>b.onclick=v=>{v.stopPropagation();tock();inp.value=b.textContent;er.textContent=''})};
async function join(q){""")
R("return 1}catch(e){q.querySelector('.er').textContent=e.message;busy(0);return 0}}","return 1}catch(e){nomCog(e,q.querySelector('.er'),q.querySelector('#nmI'),1);busy(0);return 0}}")
R("save();q.textContent='Guardado'}catch(x){z.querySelector('.er').textContent=x.message}busy(0)}","save();q.textContent='Guardado'}catch(x){nomCog(x,z.querySelector('.er'),$('yoN'))}busy(0)}")
i=s.index('<style id="ui">');j=s.index('</style>',i)
s=s[:j]+".er .nlb{display:flex;gap:8px;margin:8px 0}.er .nlb .pill{flex:1;min-width:0;min-height:44px;padding:6px 8px;font-size:16px;color:var(--ink);background:#fffdf6;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.er small{display:block;font-size:14px;color:var(--ink);opacity:.85}\n"+s[j:]
open(f,'w',encoding='utf-8').write(s);print('ok 155',len(s))
