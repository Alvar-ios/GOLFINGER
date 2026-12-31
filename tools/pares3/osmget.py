import sys,urllib.request,time,os,xml.etree.ElementTree as ET
B={'sco':(-111.9205,33.6355,-111.9060,33.6445),'por':(-6.640,55.196,-6.605,55.212),'tur':(-4.855,55.316,-4.830,55.330),'ban':(-115.565,51.160,-115.520,51.180),'lah':(-9.358,52.930,-9.336,52.948),'riv':(-118.510,34.040,-118.493,34.0515),'tro':(-4.665,55.518,-4.630,55.536),'yal':(-73.000,41.310,-72.975,41.330),'pin':(-74.985,39.775,-74.955,39.800),'sta':(-2.833,56.343,-2.800,56.362),'aug':(-82.0310,33.4930,-82.0145,33.5090),'cda':(-116.775,47.640,-116.735,47.665),'nbe':(-2.765,56.050,-2.720,56.065),'cyp':(-121.985,36.572,-121.955,36.590),'saw':(-81.4030,30.1880,-81.3855,30.2035),'leg':(28.32,-24.28,28.42,-24.17)}
os.makedirs('osm',exist_ok=True)
for k in (sys.argv[1:] or B):
    f=f'osm/{k}.xml'
    if not os.path.exists(f):
        u='https://api.openstreetmap.org/api/0.6/map?bbox='+','.join(map(str,B[k]))
        try:d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'golfinger-map/1.0'}),timeout=90).read()
        except Exception as e:print(k,'ERR',getattr(e,'read',lambda:b'')()[:120] or e);continue
        open(f,'wb').write(d);time.sleep(1)
    r=ET.parse(f).getroot();c={}
    H=[]
    for w in r.iter('way'):
        t={a.get('k'):a.get('v') for a in w.iter('tag')}
        if t.get('golf'):c[t['golf']]=c.get(t['golf'],0)+1
        if t.get('golf')=='hole':H.append((t.get('ref'),t.get('par'),(t.get('name') or '')[:22]))
    print(k,os.path.getsize(f)//1024,'KB',c,'\n   par3:',[h for h in H if h[1]=='3'],'' if any(h[1] for h in H) else H[:20])
