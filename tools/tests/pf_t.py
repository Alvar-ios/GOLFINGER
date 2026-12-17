from hl import *
import json,urllib.request,uuid,random
K='sb_publishable_HnIctPA8vUvZyukY4v1DJQ_omyFyVjr';U='https://ejneuibfdtawgaykxbko.supabase.co/rest/v1/rpc/golf_'
def api(f,b):
    r=urllib.request.Request(U+f,data=json.dumps(b).encode(),headers={'apikey':K,'Content-Type':'application/json'});t=urllib.request.urlopen(r).read();return json.loads(t) if t.strip() else None
A=api('join',{'p_name':'PruebaAna','p_world':False})['code'];B=api('join',{'p_name':'PruebaBea','p_world':False})['code']
random.seed(3);PAR=[5,4,3,4,5,4,4,4,3,5,4,4,4,3,4,5,3,4]
try:
    for k in range(4):
        rid=str(uuid.uuid4())
        for h in range(1,19):
            n=max(1,PAR[h-1]+random.choice([-1,0,0,0,1,1,2]));api('hole',{'p_code':A,'p_rid':rid,'p_hole':h,'p_n':n,'p_tee':'amarillas','p_assist':'mid','p_match':None})
            api('hstat',{'p_code':A,'p_rid':rid,'p_hole':h,'p_putts':random.choice([1,2,2,2,3]),'p_gir':random.choice([0,1,1]),'p_drive':random.randint(180,260) if PAR[h-1]>3 else 0,'p_chip':0,'p_chipd':0,'p_plong':random.randint(1,14),'p_fw':random.choice([0,1,1]) if PAR[h-1]>3 else None})
    rid=str(uuid.uuid4())
    for h in range(101,110):api('hole',{'p_code':A,'p_rid':rid,'p_hole':h,'p_n':4,'p_tee':'blancas','p_assist':'mid','p_match':None})
    tagA=api('profile',{'p_code':A})['tag'];print('tagA',tagA)
    try:api('profile',{'p_code':B,'p_tag':tagA});print('ERROR: visible sin ser amigos')
    except Exception as e:print('oculto sin ser amigos: ok')
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);n=[]
        for code,tab,nm in ((A,'y','pa'),(B,'f','pb')):
            g=mk(b,390,780,True);q=g.evaluate;q(f"lab.cfg.me={{code:'{code}',name:'x'}};document.body.classList.remove('new');lab.pause(0)");q(f"lab.cpOpen('{tab}')");time.sleep(5)
            if code==B:
                g.fill('#frC',tagA.lower());g.click('[data-fadd]');time.sleep(3);g.click('#bx .go') if g.query_selector('#bx.on .go') else None;time.sleep(2);g.screenshot(path=f'shots/{nm}0.png');n.append(nm+'0')
                g.click('[data-pf]');time.sleep(4)
            g.screenshot(path=f'shots/{nm}1.png');n.append(nm+'1')
            for i,y in enumerate((700,1400)):q(f"document.getElementById('cpB').scrollTop={y}");time.sleep(.4);g.screenshot(path=f'shots/{nm}{i+2}.png');n.append(f'{nm}{i+2}')
        print(errs[:4]);sheet('PF',n,390,780,len(n));b.close()
finally:
    for c in (A,B):api('forget',{'p_code':c})
