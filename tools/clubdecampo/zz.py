import numpy as np
def loadz(f='z.asc'):
    L=open(f,errors='ignore').read().split('\n');i=[q for q,l in enumerate(L) if l.startswith('ncols')][0];h={l.split()[0]:float(l.split()[1]) for l in L[i:i+5]};n=int(h['ncols']);m=int(h['nrows']);v=[]
    for l in L[i+5:]:
        if l.startswith('--'):break
        try:v+=[float(q) for q in l.split()]
        except ValueError:continue
    return np.array(v[:n*m]).reshape(m,n),h
