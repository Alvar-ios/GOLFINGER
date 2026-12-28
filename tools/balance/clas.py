import json,numpy as np,collections
S=json.load(open('sh.json'));L0=[13.2,12.6,13.6,14.8,18.2,20.8,23.8,27.5,35];S0=[2.8,3.8,4.8,6,7.6,8.5,9.2,9.7,9.6];V0=[63.3,58.1,53.3,49.6,46.0,43.5,40.5,36.4,25.4]
R=collections.defaultdict(lambda:collections.defaultdict(list))
for s in S:
    if 'f' not in s:continue
    k=(s['p'],s['r'])
    if s['c']==0 and s['k']=='tee':R[k]['dr'].append((s['f'][0],s['f'][1]))
    if 3<=s['c']<=6 and s['k'] in('tee','fairway','semi'):
        g=1.12 if s['k']=='tee' else .8 if s['k']=='semi' else 1;R[k]['ir'].append((s['f'][1]-L0[s['c']]-(.6 if s['k']=='semi' else 0),s['f'][3]/g/S0[s['c']],s['f'][0]/V0[s['c']]/(.97 if s['k']=='semi' else 1)))
    if s['c'] in(7,8) and s['k']=='fairway':
        p=s['f'][0]/V0[s['c']]
        if p>.45:R[k]['we'].append(s['f'][3]/(S0[s['c']]*min(1.05,p)**.72))
eq={}
W=[];I=[]
for k,v in R.items():
    e={}
    if len(v['dr'])>=3:
        q=np.percentile([a for a,_ in v['dr']],80);l=np.median([b for _,b in v['dr']]);e['dr']='low' if q>64.4 else 'max' if q<60.7 and l>13 else 'std'
    if len(v['ir'])>=4:m=np.median(np.array(v['ir']),0);I.append(m);e['_ir']=m.tolist()
    if len(v['we'])>=5:W.append(np.median(v['we']));e['_we']=float(W[-1])
    eq[k]=e
if __name__=='__main__':
    I=np.array(I);print(len(I));h,x=np.histogram(I[:,0]-6*(I[:,1]-.95),40,(-5,6));print([(round(float(a),1),int(b)) for a,b in zip(x,h)])
    h,x=np.histogram(I[:,1],30,(.6,1.4));print([(round(float(a),2),int(b)) for a,b in zip(x,h)])
    h,x=np.histogram(I[:,0],30,(-4,5));print([(round(float(a),1),int(b)) for a,b in zip(x,h)])
    h,x=np.histogram(W,30,(.6,1.4));print('wedge',[(round(float(a),2),int(b)) for a,b in zip(x,h)])
