from hl import *
import json,urllib.request,uuid,random
K='sb_publishable_HnIctPA8vUvZyukY4v1DJQ_omyFyVjr';U='https://ejneuibfdtawgaykxbko.supabase.co/rest/v1/rpc/golf_'
def api(f,b):
    r=urllib.request.Request(U+f,data=json.dumps(b).encode(),headers={'apikey':K,'Content-Type':'application/json'});t=urllib.request.urlopen(r).read();return json.loads(t) if t.strip() else None
C=api('join',{'p_name':'PruebaHcp','p_world':False})['code']
random.seed(5);PAR=[5,4,3,4,5,4,4,4,3,5,4,4,4,3,4,5,3,4]
try:
    for k in range(6):
        rid=str(uuid.uuid4());hs=range(1,19) if k!=3 else range(1,10)
        for h in hs:api('hole',{'p_code':C,'p_rid':rid,'p_hole':h,'p_n':max(1,PAR[h-1]+random.choice([-1,0,0,1,1,2,4])),'p_tee':'amarillas','p_assist':'mid','p_match':None})
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=mk(b,390,780,True);q=g.evaluate;q(f"lab.cfg.me={{code:'{C}',name:'x'}};document.body.classList.remove('new');lab.pause(0)");q("lab.cpOpen('y')");time.sleep(5);g.screenshot(path='shots/h0.png')
        g.click('[data-hcp]');time.sleep(1);g.screenshot(path='shots/h1.png')
        print(errs[:4]);sheet('HC',['h0','h1'],390,780,2);b.close()
finally:api('forget',{'p_code':C})
