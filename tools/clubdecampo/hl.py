import numpy as np
# línea de juego de cada hoyo, de las barras blancas al centro del green (metros desde E0,N0)
HL={1:[(537,915),(705,1055),(912,1114)],2:[(888,1165),(780,1295),(700,1385),(618,1463)],3:[(614,1504),(698,1675)],4:[(672,1713),(585,1555),(440,1395),(365,1353)],
5:[(303,1334),(312,1500),(335,1705)],6:[(290,1703),(180,1545),(172,1470),(207,1339)],7:[(240,1308),(480,1300),(560,1280),(724,1187)],8:[(812,1183),(650,1095),(484,1073)],9:[(456,1143),(442,979)],
10:[(333,900),(180,735),(52,654)],11:[(112,635),(267,524)],12:[(320,521),(500,475),(719,443)],13:[(755,392),(850,607),(1008,724)],14:[(1036,705),(960,520),(940,400),(928,240)],
15:[(922,137),(750,232),(615,297)],16:[(705,330),(540,385),(350,455)],17:[(430,463),(280,494)],18:[(303,521),(325,690),(347,848)]}
HL={k:np.array(v,float) for k,v in HL.items()}
WHITE=[427,404,189,481,372,404,516,352,162,376,192,407,427,490,343,386,153,331]
L=lambda p:float(np.hypot(*np.diff(p,axis=0).T).sum())
def at(p,s):
    if s<=0:u=(p[1]-p[0])/np.hypot(*(p[1]-p[0]));return p[0]+u*s,u
    for i in range(len(p)-1):
        l=np.hypot(*(p[i+1]-p[i]));u=(p[i+1]-p[i])/l
        if s<=l or i==len(p)-2:return p[i]+u*s,u
        s-=l
def smooth(p,step=1.0,sig=14):
    # línea suavizada (para enderezar la foto): puntos cada metro y su dirección
    from scipy.ndimage import gaussian_filter1d as g
    n=int(L(p));q=np.array([at(p,s)[0] for s in np.arange(-60,n+61,step)]);r=np.c_[g(q[:,0],sig,mode='nearest'),g(q[:,1],sig,mode='nearest')];t=np.gradient(r,axis=0);t/=np.hypot(*t.T)[:,None];return r,t,np.arange(-60,n+61,step)
if __name__=='__main__':
    for n in HL:print(n,round(L(HL[n])),WHITE[n-1])
