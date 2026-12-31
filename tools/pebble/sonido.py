# sonido de ambiente de 32 s en bucle: mar (dos trenes de olas y fondo), gaviotas y leones marinos lejanos. Todo sintetizado
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=32000;T=32;N=SR*T;r=np.random.RandomState(8);t=np.arange(N)/SR
def ruido(k=1.0):   # ruido de espectro 1/f^k, periódico: el bucle no se nota
    f=np.fft.rfftfreq(N,1/SR);a=np.zeros(len(f));a[1:]=1/np.maximum(f[1:],25)**(k/2);x=np.fft.irfft(a*np.exp(2j*np.pi*r.rand(len(f))),N);return x/x.std()
def banda(x,a,b):   # filtro periódico
    F=np.fft.rfft(x);f=np.fft.rfftfreq(N,1/SR);F*=1/(1+(a/np.maximum(f,1))**4)**.5/(1+(f/b)**4)**.5;y=np.fft.irfft(F,N);return y
env=lambda c,s,e:sum(np.where((d:=((t-c+T/2)%T)-T/2)<0,np.exp(-(d/s)**2),np.exp(-(d/e)**1.35 if 0 else -np.abs(d/e)**1.35)) for _ in(0,))
L,R=np.zeros(N),np.zeros(N)
gr=banda(ruido(1.6),60,300)*.16
for i,(ch,s) in enumerate(((L,1),(R,2))):
    ch+=gr*.8+banda(ruido(1.2),60,900)*.10
# olas: retumbe al romper y siseo largo al retirarse
for k,(c,a,p) in enumerate([(2.2,1.,-.3),(8.9,.72,.4),(14.6,1.1,-.1),(21.3,.8,.5),(27.4,.95,-.5)]):
    e1=env(c,1.3,1.5);e2=env(c+.9,.9,3.0);b=banda(ruido(1.1),90,700)*e1*.55+banda(ruido(.5),700,5200)*e2*.17+banda(ruido(.2),2500,9000)*env(c+1.6,.8,2.6)*.05
    b2=banda(ruido(.6),600,5000)*e2*.10;L+=a*(b*(1-.45*max(0,p))+b2*.6);R+=a*(b*(1+.45*min(0,p))+b2*.6*.9)
# sala abierta: eco corto y suave para lo que está lejos
ir=np.exp(-np.arange(int(.9*SR))/(.22*SR))*r.randn(int(.9*SR));ir[:int(.02*SR)]=0;ir/=np.sqrt((ir**2).sum())
def pone(x,c,g,p,h=.35):
    y=x+h*fftconvolve(x,ir)[:len(x)+len(ir)-1][:len(x)] if 0 else np.r_[x,np.zeros(len(ir)-1)]+h*fftconvolve(x,ir)
    i=int(c*SR);j=(i+np.arange(len(y)))%N;np.add.at(L,j,y*g*(1-max(0,p)*.7));np.add.at(R,j,y*g*(1+min(0,p)*.7))
def graz(f0,d,sub=1.,q=0):
    # «kiaaa»: sube deprisa, se queda y cae; voz con armónicos y algo de aspereza
    n=int(d*SR);u=np.arange(n)/n;f=f0*(1+.55*np.exp(-((u-.22)/.16)**2)-.28*u+sub*.06*np.sin(2*np.pi*(23+4*r.rand())*u*d));ph=2*np.pi*np.cumsum(f)/SR
    x=sum(a*np.sin(k*ph+.3*k) for k,a in((1,.55),(2,1.),(3,.62),(4,.34),(5,.17),(6,.08)));am=np.minimum(1,u/.06)*np.clip((1-u)/.35,0,1)**.8*(1+.22*np.sin(2*np.pi*58*u*d))
    s=butter(2,[900,4200],'band',fs=SR,output='sos');return sosfilt(s,x*am)*.5
GG=5.2
def larga(f0,n,g,c,p):   # la llamada larga: varias notas que se aceleran
    tt=c
    for i in range(n):
        d=.42-.022*i+.03*r.rand();pone(graz(f0*(1+.05*r.randn()*.4-.012*i),d),tt,GG*g*(.7+.3*np.sin(np.pi*(i+1)/(n+1))),p,.5);tt+=d*.86
larga(760,7,.055,5.1,-.5);larga(690,5,.040,17.6,.6);pone(graz(820,.34),11.7,GG*.045,.3,.5);pone(graz(800,.30),12.15,GG*.038,.35,.5);larga(735,6,.030,24.2,-.1);pone(graz(700,.4),30.2,GG*.035,-.6,.5)
def foca(f0,d):   # ladrido ronco de león marino
    n=int(d*SR);u=np.arange(n)/n;f=f0*(1+.25*np.sin(np.pi*u));ph=np.cumsum(f)/SR;x=2*(ph%1)-1+.5*r.randn(n)*.5;s=butter(2,[260,1100],'band',fs=SR,output='sos');return sosfilt(s,x)*np.sin(np.pi*np.clip(u,0,1))**.6
for c,p in((9.6,.7),(26.0,.65)):
    for i in range(5):pone(foca(165+12*r.randn(),.26+.05*r.rand()),c+i*.47+.04*r.randn(),.085,p,.9)
x=np.stack([L,R],1);x/=np.abs(x).max()/.80;wavfile.write('mar.wav',SR,(x*32767).astype('int16'))
e=np.sqrt((x**2).mean(1).reshape(T*4,-1).mean(1));print('nivel por cuartos de segundo',e.round(3).tolist()[:64]);print('salto del bucle',abs(x[0]-x[-1]).max())
