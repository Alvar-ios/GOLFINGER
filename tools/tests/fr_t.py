from hl import *
import json,urllib.request
K='sb_publishable_HnIctPA8vUvZyukY4v1DJQ_omyFyVjr';U='https://ejneuibfdtawgaykxbko.supabase.co/rest/v1/rpc/golf_'
def api(f,b):
    r=urllib.request.Request(U+f,data=json.dumps(b).encode(),headers={'apikey':K,'Content-Type':'application/json'});t=urllib.request.urlopen(r).read();return json.loads(t) if t.strip() else None
CA=api('join',{'p_name':'PruebaAna','p_world':False})['code'];CB=api('join',{'p_name':'PruebaBea','p_world':False})['code'];CC=api('join',{'p_name':'PruebaCar','p_world':False})['code']
def page(b,code,url='index.html',w=390,h=780):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True);c.add_init_script(f"localStorage.setItem('golpeo',JSON.stringify({{me:{{code:'{code}',name:'x'}},shots:9}}))")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append('PE '+str(e)));pg.route('**/fonts.g*/**',lambda r:r.abort());pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto('http://127.0.0.1:8765/'+url);pg.wait_for_function('window.lab',timeout=60000);time.sleep(3);return pg
try:
    tagA=api('friends',{'p_code':CA})['tag']
    with sync_playwright() as p:
        b=p.chromium.launch(args=A);n=[]
        a=page(b,CA);a.screenshot(path='shots/f0.png');n.append('f0')
        a.click('#meB');time.sleep(3);a.click('#cpT [data-tab=f]');time.sleep(3);a.click('[data-ftag]');time.sleep(1);a.screenshot(path='shots/f1.png');n.append('f1');print('enlace',a.evaluate("document.querySelector('#bxI').innerText").replace('\n',' | ')[:300])
        bb=page(b,CB,'index.html?f='+tagA);bb.screenshot(path='shots/f2.png');n.append('f2');bb.click('#bx .go');time.sleep(4);bb.screenshot(path='shots/f3.png');n.append('f3')
        cc=page(b,CC,'index.html?f='+tagA);cc.click('#bx .lt');time.sleep(2);cc.click('#meB');time.sleep(2);cc.click('#cpT [data-tab=f]');time.sleep(3);cc.screenshot(path='shots/f4.png');n.append('f4')
        cc.click('[data-fok]');time.sleep(3);cc.screenshot(path='shots/f5.png');n.append('f5')
        print('A amigos',[f['name'] for f in api('friends',{'p_code':CA})['friends']],'C solicitudes',api('friends',{'p_code':CC})['requests'])
        l=page(b,CA,w=844,h=390);l.screenshot(path='shots/f6.png')
        print(errs[:4]);sheet('FR',n,390,780,len(n));b.close()
finally:
    for c in (CA,CB,CC):api('forget',{'p_code':c})
