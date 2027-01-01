# «Los 3 Reyes Golfos»: versión propia e instrumental de Shchedryk (M. Leontovych, 1916, dominio público). Todo sintetizado, sin grabaciones de nadie
import numpy as np,subprocess
SR=44100;BPM=176;Q=60/BPM;BAR=3*Q;NB=76;N=int((NB*BAR+4)*SR);rng=np.random.RandomState(3)
L=np.zeros(N);R=np.zeros(N);RV=np.zeros(N)
NT=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def hz(s):
    k=NT[s[0]]+(1 if '#' in s else -1 if 'b' in s else 0);return 440*2**((k+12*(int(s[-1])+1)-69)/12)
T=lambda d:np.arange(int(d*SR))/SR
def put(x,t,g=1,pan=0,rv=.25):
    i=int(t*SR);x=x[:max(0,N-i)]*g;L[i:i+len(x)]+=x*np.cos((pan+1)*np.pi/4);R[i:i+len(x)]+=x*np.sin((pan+1)*np.pi/4);RV[i:i+len(x)]+=x*rv
def camp(f,d=1.6):  # campana / celesta
    t=T(d);return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*7)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*3.2)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*7)+.18*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14))*np.minimum(1,t*900)
def pizz(f,d=.5):   # cuerda pulsada
    n=int(SR/f);b=rng.uniform(-1,1,n);b=np.convolve(b,np.ones(5)/5,'same');o=np.zeros(int(d*SR));
    for i in range(0,len(o),n):
        m=min(n,len(o)-i);o[i:i+m]=b[:m];b=.5*(b+np.roll(b,1))*.992
    return o*np.exp(-T(len(o)/SR)[:len(o)]*3)
def cuer(f,d,br=9,at=.07):  # cuerdas: sierras suaves y desafinadas
    t=T(d+.25);x=0
    for dt in(-.006,-.002,.003,.007):
        fv=f*(1+dt)*(1+.003*np.sin(2*np.pi*5.1*t+dt*900));ph=2*np.pi*np.cumsum(fv)/SR;x=x+sum(np.sin(k*ph)/k*np.exp(-k/br) for k in range(1,18) if k*f<9000)
    return x/4*np.minimum(1,t/at)*np.minimum(1,np.maximum(0,(d+.25-t)/.25))
def metal(f,d):     # trompas/trompetas
    t=T(d+.12);e=np.minimum(1,t/.035)*np.minimum(1,np.maximum(0,(d+.12-t)/.12));br=3+5*e;ph=2*np.pi*f*t+.02*np.sin(2*np.pi*5.5*t);return sum(np.sin(k*ph)/k**.9*np.exp(-k/br) for k in range(1,14) if k*f<9000)*e
def rui(d,a,b):
    n=int(d*SR);X=np.fft.rfft(rng.randn(n));f=np.fft.rfftfreq(n,1/SR);X[(f<a)|(f>b)]=0;x=np.fft.irfft(X,n);return x/np.abs(x).max()
def casc():t=T(.14);return sum(np.sin(2*np.pi*f*t) for f in(5230,6110,7420,8310))/4*np.exp(-t*32)+.3*rui(.14,6000,12000)*np.exp(-t*40)
def timb(f=73,d=1.1):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+.5*np.exp(-t*35)))/SR)*np.exp(-t*4.2)+.25*rui(d,80,600)*np.exp(-t*25)
def darb(k):        # darbuka: dum, tek, ka
    if k=='d':t=T(.3);return np.sin(2*np.pi*np.cumsum(95+70*np.exp(-t*40))/SR)*np.exp(-t*13)
    t=T(.1);return (rui(.1,1800,7000)*.8+np.sin(2*np.pi*(1150 if k=='t' else 850)*t)*.5)*np.exp(-t*(45 if k=='t' else 60))
def palo():         # golpe de driver
    t=T(.12);return rui(.12,1500,9000)*np.exp(-t*70)+.9*np.sin(2*np.pi*2350*t)*np.exp(-t*38)
def plato(d=2.6):t=T(d);return rui(d,3000,15000)*np.exp(-t*1.9)*np.minimum(1,t*400)
B=lambda b,q=0:b*BAR+q*Q
# ---- motivo de cuatro notas: negra, dos corcheas, negra
M=[('Bb',0),('A',1),('Bb',1.5),('G',2)];M2=[('D',0),('C',1),('D',1.5),('Bb',2)]
def mot(b,o,f,g,alto=0,pan=0,rv=.3):
    for n,q in(M2 if alto else M):put(f(hz(n+str(o+(1 if alto and n in'DC' else 0)))),B(b,q),g*(1.12 if q==0 else 1),pan,rv)
BA=['G','F','Eb','D'];AC=dict(G=['G','Bb','D'],F=['F','A','C'],Eb=['Eb','G','Bb'],D=['D','F#','A'])
def bajo(b,g=.5,o=2):n=BA[b%4];put(pizz(hz(n+str(o)),.8),B(b),g,-.15,.2);put(pizz(hz(n+str(o+1)),.4),B(b,2),g*.5,-.15,.2)
def acor(b,g=.12,o=3,oc=0):
    n=BA[b%4]
    for i,k in enumerate(AC[n]):put(cuer(hz(k+str(o+(1 if NT[k[0]]<NT[n[0]] else 0)+oc)),BAR),B(b),g,(-.5,0,.5)[i],.45)
def rit(b,g=1,lleno=1):
    for q,k in((0,'d'),(1,'t'),(1.5,'k'),(2,'d' if b%2 else 't'),(2.5,'k')) if lleno else((0,'d'),(2,'t')):put(darb(k),B(b,q),g*(.42 if k=='d' else .17),.25,.12)
def cas(b,g=.10):
    for q in(0,1,2):put(casc(),B(b,q),g*(1.3 if q==0 else .8),.45,.15)
for b in range(NB):
    if b<4:mot(b,5,camp,.24)
    elif b<12:mot(b,5,camp,.22);bajo(b,.5);b>=8 and cas(b,.07)
    elif b<20:mot(b,5,camp,.20);mot(b,4,lambda f:pizz(f,.4),.28,0,-.4);bajo(b,.55);acor(b,.055);cas(b)
    elif b<28:mot(b,5,camp,.20,1);mot(b,5,camp,.10);bajo(b,.55);acor(b,.07);cas(b);rit(b,.9)
    elif b<36:mot(b,5,camp,.13);bajo(b,.55);acor(b,.06);cas(b);rit(b)
    elif b<40:cas(b,.08)
    elif b<56:mot(b,5,camp,.17,b%8>3);mot(b,6,camp,.07);bajo(b,.6);acor(b,.07);cas(b);rit(b,1.1)
    elif b<60:cas(b,.08)
    elif b<68:mot(b,5,camp,.18);mot(b,6,camp,.08);bajo(b,.6);acor(b,.075);cas(b);rit(b,1.15);put(timb(hz(BA[b%4]+'2')),B(b),.55,0,.3)
    elif b<74:mot(b,5,camp,.20-.018*(b-68));b<72 and bajo(b,.42);b<71 and cas(b,.05)
# ---- contracanto de los Reyes (melodía propia, sobre los mismos bajos), en trompas
CM=[('D5',0,2),('Eb5',2,1),('C5',3,2),('D5',5,1),('Bb4',6,2),('C5',8,1),('A4',9,2.6),('D5',12,1.5),('F5',13.5,.5),('G5',14,1),('F5',15,2),('Eb5',17,1),('D5',18,1.5),('C5',19.5,.5),('Bb4',20,1),('A4',21,1.5),('F#4',22.5,1.4)]
def canto(b,g,o2=0):
    for n,q,d in CM:
        put(metal(hz(n),d*Q*.93),B(b,q),g,.2,.4)
        if o2:put(metal(hz(n[:-1]+str(int(n[-1])-1)),d*Q*.93),B(b,q),g*.7,-.3,.4)
canto(28,.10);canto(40,.11,1);canto(48,.11,1);canto(60,.13,1)
# ---- subidas de escala con redoble
def sube(b):
    E=['D','E','F#','G','A','Bb','C','D'];S=[('D4',0),('E4',.5),('F#4',1),('G4',1.5),('A4',2),('Bb4',2.5),('C5',3),('D5',3.5),('E5',4),('F#5',4.5),('G5',5),('A5',5.5),('Bb5',6),('A5',6.5),('G5',7),('F#5',7.5),('E5',8),('D5',8.5),('D5',9),('D5',10),('D5',11)]
    for n,q in S:put(pizz(hz(n),.35),B(b,q),.34,-.2,.3);put(camp(hz(n),.7),B(b,q),.13,.2,.35);q>=3 and put(cuer(hz(n),.5*Q,7,.02),B(b,q),.10,0,.4)
    for i in range(48):put(timb(73.4,.35),B(b,i*.25),.06+.30*(i/48)**2,0,.25)
    for k,q in enumerate((0,3,6,9)):put(cuer(hz(('D3','D3','D3','D2')[k]),BAR),B(b,q),.13,-.3,.4)
    put(rui(BAR*1.6,2500,12000)*np.linspace(0,1,int(BAR*1.6*SR))**2.5,B(b+4)-BAR*1.6,.16,0,.3)
sube(36);sube(56)
for b in(20,40,48,60,64):put(plato(),B(b),.13,.1,.3)
for b in(12,20,28,40,48,60):put(palo(),B(b),.30,-.35,.3)
for n,t in(('G4',74),('D5',74),('G5',74),('Bb5',74)):put(camp(hz(n),3.5),B(t),.18,0,.5)
put(palo(),B(74,2),.45,0,.5);put(timb(98,1.4),B(74),.4,0,.4)
# ---- sala y mezcla
def sala(x,d,s):
    r=np.random.RandomState(s);h=r.randn(int(d*SR))*np.exp(-T(d)*6.2/d);h=np.convolve(h,np.ones(6)/6,'same');h[:int(.012*SR)]=0;h/=np.sqrt((h**2).sum());n=len(x)+len(h);return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(h,n),n)[:len(x)]
L+=sala(RV,2.1,1)*.8;R+=sala(RV,2.1,2)*.8;x=np.stack([L,R]);x/=np.abs(x).max()/1.5;x=np.tanh(x);x[:,-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR));open('/tmp/m.f32','wb').write(x.T.astype('f4').tobytes());print('dura',N/SR)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','/tmp/m.f32','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','44100','/home/claude/golf/rey/mus/reyes.wav'],check=True)
