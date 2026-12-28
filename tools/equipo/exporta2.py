
import json,base64,os;from playwright.sync_api import sync_playwright
V={'nail':'5789','p67':'5789','420':'5789','f69':'PS','pulgar':'PS','nokey':'PS','f410m':'3H','freezerm':'3H','gta6m':'3H','f410':' ','freezer':' ','gta6':' ','answer':' ','hormiga':' ','camaron':' '}
os.makedirs('bj',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('PE',e));g.goto('http://127.0.0.1:8765/equipo/ver.html');g.wait_for_function('window.listo',timeout=60000)
    for k,ns in V.items():
        for n in ns:
            d=g.evaluate('([k,n])=>exporta(k,n)',[k,n.strip() or None]);t=k+('_'+n if n!=' ' else '')
            for i,c in enumerate(d['cal']):open(f'bj/{t}_{i}.png','wb').write(base64.b64decode(c.pop('png').split(',')[1]));c['png']=f'bj/{t}_{i}.png'
            json.dump(d,open(f'bj/{t}.json','w'));print(t,len(d['cal']),flush=True)
    b.close()
