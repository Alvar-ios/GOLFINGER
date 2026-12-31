# hoyos: marco local en metros, con la salida en (0,0) y el green en +F
import math,json,numpy as np,xml.etree.ElementTree as ET,functools
HO={1:('sco','16',None),2:('por','16','Calamity'),3:('tur','9','Alisa 9'),4:('ban','4/18',None),5:('lah','5','Old 5'),6:('riv','6',None),8:('tro','8','Gravel'),9:('yal','9','Biarritz'),10:('pin','10',None),11:('sta','11','High (In)'),12:('aug','12','Golden'),13:('aug','16','Redbud'),14:('cda','14',None),15:('nbe','15',None),16:('cyp','16',None),17:('saw','17','Stadium 17')}
@functools.lru_cache(None)
def osm(k):
    r=ET.parse(f'osm/{k}.xml').getroot();N={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in r.iter('node')};W={};F=[]
    for w in r.iter('way'):
        W[w.get('id')]=[N[a.get('ref')] for a in w.iter('nd') if a.get('ref') in N]
        t={a.get('k'):a.get('v') for a in w.iter('tag')}
        if t:F.append((t,[W[w.get('id')]],[]))
    for n in r.iter('node'):
        t={a.get('k'):a.get('v') for a in n.iter('tag')}
        if t:F.append((t,[[N[n.get('id')]]],[]))
    for q in r.iter('relation'):
        t={a.get('k'):a.get('v') for a in q.iter('tag')}
        if t.get('type')!='multipolygon':continue
        def rings(role):
            L=[W[m.get('ref')][:] for m in q.iter('member') if m.get('type')=='way' and m.get('role')==role and m.get('ref') in W and W[m.get('ref')]];o=[]
            while L:
                c=L.pop()
                ch=1
                while ch and c[0]!=c[-1]:
                    ch=0
                    for i,l in enumerate(L):
                        if l[0]==c[-1]:c+=l[1:]
                        elif l[-1]==c[-1]:c+=l[::-1][1:]
                        elif l[-1]==c[0]:c=l[:-1]+c
                        elif l[0]==c[0]:c=l[::-1][:-1]+c
                        else:continue
                        L.pop(i);ch=1;break
                o.append(c)
            return o
        F.append((t,rings('outer'),rings('inner')))
    return F
def marco(h):
    k,ref,nm=HO[h];w=[q for q in osm(k) if q[0].get('golf')=='hole' and q[0].get('ref')==ref and (nm is None or nm in (q[0].get('name') or '')) and q[0].get('par')=='3']
    if len(w)>1:print('!! varios',h,len(w))
    p=w[0][1][0][::-1] if h==2 else w[0][1][0];la=p[0][1];kx,ky=111320*math.cos(math.radians(la)),110950+560*(1-math.cos(math.radians(2*la)))
    e,n=(p[-1][0]-p[0][0])*kx,(p[-1][1]-p[0][1])*ky;a=math.atan2(e,n);c,s=math.cos(a),math.sin(a);lo0,la0=p[0]
    fw=lambda q:np.array([((x-lo0)*kx*c-(y-la0)*ky*s,(x-lo0)*kx*s+(y-la0)*ky*c) for x,y in q])
    inv=lambda X,F:(lo0+(X*c+F*s)/kx,la0+(-X*s+F*c)/ky)
    return k,fw,inv,math.hypot(e,n),math.degrees(a)%360,w[0]
if __name__=='__main__':
    import cv2
    T=[]
    for h in HO:
        k,fw,inv,L,a,w=marco(h);S=2.4;WW,HH=560,820;im=np.full((HH,WW,3),(150,190,150),'uint8');P=lambda q:np.round(np.c_[(q[:,0]+116)*S,HH-(q[:,1]+60)*S]).astype('int32')
        COL=[('natural','water',(220,160,60)),('natural','coastline',(255,0,0)),('waterway',None,(220,160,60)),('natural','wood',(60,110,50)),('landuse','forest',(60,110,50)),('natural','scrub',(70,150,110)),('natural','sand',(150,210,235)),('natural','beach',(150,220,245)),('golf','rough',(110,170,110)),('golf','fairway',(90,210,110)),('golf','water_hazard',(230,150,40)),('golf','lateral_water_hazard',(230,150,40)),('golf','bunker',(190,235,250)),('golf','tee',(140,240,170)),('golf','green',(120,255,150)),('building',None,(90,90,200)),('golf','cartpath',(200,200,200)),('highway',None,(190,190,190))]
        n={}
        for a_,b_,co in COL:
            for t,o,i in osm(k):
                if a_ in t and (b_ is None or t[a_]==b_):
                    for r in o:
                        if len(r)<2:continue
                        q=fw(r)
                        if q[:,0].max()<-116 or q[:,0].min()>116 or q[:,1].max()<-60 or q[:,1].min()>280:continue
                        n[t[a_] if a_=='golf' else a_+':'+t[a_]]=n.get(t[a_] if a_=='golf' else a_+':'+t[a_],0)+1
                        if r[0]==r[-1] and a_ not in('highway','waterway'):cv2.fillPoly(im,[P(q)],co)
                        else:cv2.polylines(im,[P(q)],False,co,3)
        cv2.polylines(im,[P(fw(w[1][0]))],False,(0,0,255),2);cv2.putText(im,f'{h} {k} {L:.0f}m {a:.0f}g',(8,30),0,.8,(0,0,0),2);T.append(cv2.resize(im,(392,574),interpolation=cv2.INTER_AREA));print(h,k,round(L),round(a),n)
    cv2.imwrite('osm1.jpg',np.vstack([np.hstack(T[:8]),np.hstack(T[8:]+[np.zeros_like(T[0])]*(16-len(T)))]))
