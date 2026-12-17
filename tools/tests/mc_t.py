from hl import *
import json,urllib.request,uuid
K='sb_publishable_HnIctPA8vUvZyukY4v1DJQ_omyFyVjr';U='https://ejneuibfdtawgaykxbko.supabase.co/rest/v1/rpc/golf_'
def api(f,b):
    r=urllib.request.Request(U+f,data=json.dumps(b).encode(),headers={'apikey':K,'Content-Type':'application/json'});t=urllib.request.urlopen(r).read();return json.loads(t) if t.strip() else None
C=[api('join',{'p_name':n,'p_world':False})['code'] for n in ('Zuno','Zdos','Ztres','Zcuatro')]
try:
    g=api('group_new',{'p_code':C[0],'p_name':'Zprueba'})['code'];[api('group_join',{'p_code':c,'p_group':g}) for c in C[1:]]
    m=api('match_new',{'p_code':C[0],'p_group':g,'p_hole':None,'p_tee':'blancas','p_course':'c','p_fmt':'ryder','p_pairs':True,'p_wind':2,'p_swing':'mid'})['code']
    R=[str(uuid.uuid4()) for _ in C]
    for c,r,s in zip(C,R,(1,1,2,2)):api('match_join',{'p_code':c,'p_match':m,'p_rid':r,'p_assist':'mid','p_side':s})
    for h in range(1,10):
        for c,r,n,k in ((C[0],R[0],4,9),(C[1],R[1],5,5),(C[2],R[2],4+(h%4==0),9)):
            if h<=k:api('hole',{'p_code':c,'p_rid':r,'p_hole':h,'p_n':n,'p_tee':'blancas','p_assist':'mid','p_match':m})
    m2=api('match_new',{'p_code':C[0],'p_group':g,'p_hole':None,'p_tee':'amarillas','p_course':'a','p_fmt':'match','p_pairs':False,'p_wind':2,'p_swing':'mid'})['code']
    for c,r,s in zip(C[:2],R[:2],(1,2)):api('match_join',{'p_code':c,'p_match':m2,'p_rid':str(uuid.uuid4()),'p_assist':'mid','p_side':s})
    with sync_playwright() as p:
        b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate
        q(f"lab.cfg.me={{code:'{C[0]}',name:'Zuno'}};document.body.classList.remove('new');lab.pause(0)");q(f"lab.CP.g='{g}';lab.cpOpen('g')");time.sleep(5)
        q("document.getElementById('cpB').scrollTop=document.querySelector('.mc').offsetTop-10");time.sleep(.5);pg.screenshot(path='shots/mc0.png');q("document.getElementById('cpB').scrollTop+=560");time.sleep(.4);pg.screenshot(path='shots/mc1.png')
        print(errs[:3]);sheet('MC',['mc0','mc1'],390,780,2);b.close()
finally:
    for c in C:api('forget',{'p_code':c})
