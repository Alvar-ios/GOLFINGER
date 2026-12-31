# hoyos 501-518: salidas, vuelo de presentación, textos e índices
import json,numpy as np,re
from cfg import C
HCP={1:13,2:3,3:5,4:9,5:11,6:7,7:17,8:15,9:6,10:10,11:8,12:4,13:12,14:16,15:2+0,16:1,17:14,18:18}
out={};en={}
f2=lambda v:round(float(v),1)
for h in range(1,19):
    if h==7:
        m=json.load(open('/home/claude/golfinger/tools/patches/p139/hoyosM.json'))['407'];e=dict(m);e.update(hcp=HCP[7],nom='Pebble Beach 7',sub='El cortito sobre el mar',txt='El más corto y el más famoso: cuesta abajo, a un green rodeado de arena y olas.',en='The shortest and the most famous: downhill to a green ringed by sand and surf.');out[507]=e;continue
    M=json.load(open(f'out/meta{h}.json'));q=np.load(f'out/q{h}.npz');H=q['h'];x0,f0=int(q['x0']),int(q['f0']);alt=lambda x,f:float(H[int(np.clip(f-f0,0,H.shape[0]-1)),int(np.clip(x-x0,0,H.shape[1]-1))])
    J=json.load(open(f'out/W{h:02d}.json'));gc=np.array(M['gc']);T=[np.array(t) for t in M['tees']];b=T[3];u=(gc-b)/np.hypot(*(gc-b));n=np.array([u[1],-u[0]]);L=np.hypot(*(gc-b))
    # vuelo: de detrás de la salida hasta pasado el green, por encima de lo que haya
    pt=[(b-u*19,9.5),(b+u*24,9.5),(b+u*L*.5,14),(gc-u*24,8.5),(gc+u*20+n*7,7.5)]
    if h==18:
        def ab(p,z):return (p,z-alt(*p))
        pt=[(np.array([-3.,-40.]),7.5),(np.array([-2.,0.]),11),ab(b+u*60,330),ab(b+u*150,190),ab(b+u*250,78),(gc-u*42,16),(gc+u*32+n*9,12)]
    elif h==1:pt=[(b-u*9,5.5),(b+u*24,8),(b+u*L*.5,12),(gc-u*24,8.5),(gc+u*15+n*5,8)]
    elif h==5:pt[2]=(b+u*L*.5,17);pt[3]=(gc-u*20,13);pt[4]=(gc+u*9+n*5,8.5)
    elif h==12:pt=[(b-u*19,9.5),(np.array([-14.,34.]),9),(np.array([-41.,70.]),6.5),(np.array([-24.,112.]),9),(np.array([14.,158.]),8)]
    elif h in(4,9):pt[0]=(b-u*14,8.5)
    e=dict(tile=f'W{h:02d}',par=3,hcp=HCP[h],nom=C[h]['n'][0],sub=C[h]['n'][1],txt=C[h]['t'][0],en=C[h]['t'][1],card=M['card'],tees=[[f2(t[0]),f2(t[1])] for t in T],gc=[f2(gc[0]),f2(gc[1])],T=16 if h==18 else 9,CL=[[f2(gc[0]),f2(gc[1])]],fly=[[f2(p[0]),f2(p[1]),f2(z)] for p,z in pt]);out[500+h]=e
assert sorted(HCP.values())==list(range(1,19)),sorted(HCP.values())
json.dump(out,open('/home/claude/golfinger/tools/patches/p140/hoyosW.json','w'),ensure_ascii=False,separators=(',',':'));print(sum(sum(e['card'][i] for e in out.values()) for i in[3]),[e['card'][3] for e in out.values()])
