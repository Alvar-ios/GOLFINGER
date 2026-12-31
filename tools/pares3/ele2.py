import json,urllib.request,urllib.parse,re
from geo import *
from pyproj import Transformer
def g(u,t=30):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'golfinger-map/1.0'}),timeout=t).read()
for h in ():
    k,fw,inv,L,a,w=marco(h);lo,la=map(float,inv(0,L*.6))
    try:
        r=json.loads(g('https://tnmaccess.nationalmap.gov/api/v1/products?'+urllib.parse.urlencode({'datasets':'Digital Elevation Model (DEM) 1 meter','bbox':f'{lo-.0005},{la-.0005},{lo+.0005},{la+.0005}','max':6})));print(h,k,[(x['title'][:70],x['downloadURL'].split('/')[-1],x['sizeInBytes']//2**20) for x in r['items']][:4])
    except Exception as e:print(h,k,'ERR',str(e)[:90])
T=Transformer.from_crs(4326,27700,always_xy=True)
def ref(E,N):
    l='ABCDEFGHJKLMNOPQRSTUVWXYZ';e,n=int(E//100000),int(N//100000);a=(19-n)-(19-n)%5+(e+10)//5;b=(19-n)*5%25+e%5;return l[a]+l[b]
B='https://srsp-open-data.s3.eu-west-2.amazonaws.com/'
def ls(p,d='/'):
    o=[];t=''
    while 1:
        x=g(B+'?list-type=2&prefix='+p+(f'&delimiter={d}' if d else '')+(t and '&continuation-token='+urllib.parse.quote(t))).decode();o+=re.findall(r'<Prefix>([^<]+)</Prefix>',x)[1:]+re.findall(r'<Key>([^<]+)</Key>',x);m=re.search(r'<NextContinuationToken>([^<]+)',x)
        if not m or len(o)>6000:return o
        t=m[1]
for h in ():
    k,fw,inv,L,a,w=marco(h);lo,la=map(float,inv(0,L*.6));E,N=T.transform(lo,la);q=ref(E,N);print(h,k,round(E),round(N),q,f'{q}{int(E%100000//10000)}{int(N%100000//10000)}')
for p in ():
    a=ls(f'lidar/{p}/');print(p,a[:6])
    for z in a:
        if 'dtm' in z:
            b=ls(z);print('  ',b[:4])
            for y in b[:2]:
                c=ls(y);print('     ',len(c),c[:3])
