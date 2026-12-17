import numpy as np,cv2
E0,N0=437179.0,4481571.5;u=np.array([.8005,.5994]);u/=np.linalg.norm(u);r=np.array([u[1],-u[0]])
X0,X1,F0,F1,S=-135,175,-85,445,4
def load():
    L=open('z.asc',errors='ignore').read().split('\n');i=[k for k,l in enumerate(L) if l.startswith('ncols')][0]
    h={l.split()[0]:float(l.split()[1]) for l in L[i:i+5]};n=int(h['ncols']);m=int(h['nrows']);v=[]
    for l in L[i+5:]:
        if l.startswith('--') : break
        try: v+=[float(q) for q in l.split()]
        except ValueError: continue
    return np.array(v[:n*m]).reshape(m,n),h
Z,HD=load()
def height(X,F,interp=cv2.INTER_CUBIC):
    E=E0+X*r[0]+F*u[0];N=N0+X*r[1]+F*u[1]
    c=(E-HD['xllcorner'])/5-.5;q=(HD['yllcorner']+HD['nrows']*5-N)/5-.5
    return cv2.remap(Z,c.astype('float32'),q.astype('float32'),interp)
