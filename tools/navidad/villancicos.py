"""Tres villancicos de dominio público, arreglados y sintetizados para Golfinger (campanitas, bajo, cascabeles)."""
import numpy as np, subprocess, sys
SR=44100
NOTE={'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}
def hz(n):
    name,o=n[:-1],int(n[-1]);m=12*(o+1)+NOTE[name];return 440*2**((m-69)/12)
rng=np.random.default_rng(7)
def env(n,a,d):
    t=np.arange(n)/SR;e=np.minimum(1,t/a)*np.exp(-t/d);return e
def bell(f,dur,v):
    n=int(SR*(dur+1.2));t=np.arange(n)/SR
    s=np.sin(2*np.pi*f*t)*np.exp(-t/0.9)+.35*np.sin(2*np.pi*f*2.0*t)*np.exp(-t/.35)+.22*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.18)+.1*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.06)
    return v*s*np.minimum(1,t/.003)
def lead(f,dur,v):
    n=int(SR*(dur*.92+.08));t=np.arange(n)/SR
    ph=(f*t+.003*np.sin(2*np.pi*5.5*t)*f*t/ max(f*t[-1],1e-9))%1
    sq=np.where((f*t)%1<.5,1.,-1.)
    # suavizar con un paso bajo de un polo
    y=np.empty(n);a=np.exp(-2*np.pi*2400/SR);acc=0.
    for i in range(n):acc=acc*a+(1-a)*sq[i];y[i]=acc
    e=np.minimum(1,t/.01)*np.clip((dur*.92+.08-t)/.08,0,1)*(0.75+.25*np.exp(-t/.15))
    return v*y*e
def bass(f,dur,v):
    n=int(SR*dur);t=np.arange(n)/SR
    tri=2*np.abs(2*((f*t)%1)-1)-1
    return v*(tri*.8+.4*np.sin(2*np.pi*f*t))*np.minimum(1,t/.005)*np.exp(-t/(.35+dur*.3))
def pluck(f,dur,v):
    n=int(SR*(dur+.3));N=int(SR/f);buf=rng.uniform(-1,1,N);out=np.empty(n)
    for i in range(n):
        out[i]=buf[i%N];buf[i%N]=.5*(buf[i%N]+buf[(i+1)%N])*.996
    return v*out
def jingle(v,dur=.12):
    n=int(SR*dur);t=np.arange(n)/SR;x=rng.uniform(-1,1,n)
    y=np.diff(np.concatenate([[0],x]));y=np.diff(np.concatenate([[0],y]))  # paso alto
    shim=sum(np.sin(2*np.pi*f*t) for f in (5200,6900,8300,9700))/4
    return v*(y*.5+shim*.6*x)*np.exp(-t/.045)
def kick(v):
    n=int(SR*.25);t=np.arange(n)/SR;f=55+90*np.exp(-t/.03)
    return v*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.12)
def clap(v):
    n=int(SR*.18);t=np.arange(n)/SR;x=rng.uniform(-1,1,n);y=np.diff(np.concatenate([[0],x]))
    return v*y*np.exp(-t/.05)*.7
CH={'G':['G2','B3','D4','G4'],'C':['C3','C4','E4','G4'],'D':['D3','A3','D4','F#4'],'D7':['D3','A3','C4','F#4'],'A7':['A2','A3','C#4','G4'],
    'Em':['E2','B3','E4','G4'],'B7':['B2','A3','D#4','F#4'],'F':['F2','A3','C4','F4'],'C7':['C3','Bb3','E4','G4'],'Bb':['Bb2','Bb3','D4','F4'],'Am':['A2','A3','C4','E4'],'Dm':['D3','A3','D4','F4'],'G7':['G2','B3','F4','G4']}
def render(name,bpm,beats,melody,chords,swing=0.,tail=2.5,out=None):
    """melody: lista de (nota|None, duración en tiempos); chords: lista de (acorde, tiempos)"""
    sb=60/bpm;total=sum(d for _,d in melody);L=total*sb+tail;n=int(SR*(L+1.5));mix=np.zeros((2,n))
    def add(sig,t,pan=0.,v=1.):
        i=int(t*SR);j=min(n,i+len(sig));
        if j<=i:return
        l,r=np.sqrt(.5*(1-pan)),np.sqrt(.5*(1+pan));mix[0,i:j]+=sig[:j-i]*l*v;mix[1,i:j]+=sig[:j-i]*r*v
    t=0.
    for nt,d in melody:
        if nt:
            f=hz(nt);add(bell(f,d*sb,.30),t,-.15);add(lead(f,d*sb,.07),t,.2)
        t+=d*sb
    t=0.
    for c,d in chords:
        notes=CH[c];root=hz(notes[0])
        for k in range(int(d)):
            bt=t+k*sb
            if k%2==0:add(bass(root if k%4==0 else root*1.5,sb*.9,.42),bt,0)
            else:add(bass(root*2 if k%4==1 else root*1.5,sb*.5,.22),bt,0)
            for q,nn in enumerate(notes[1:]):
                add(pluck(hz(nn),sb*.5,.055),bt+sb*.5+q*.012,(q-1)*.35)
        t+=d*sb
    # percusión: cascabeles a corcheas, bombo en 1 y 3, palmada en 2 y 4
    nb=int(total)
    for k in range(nb*2):
        bt=k*sb/2+(swing*sb/2 if k%2 else 0);add(jingle(.16 if k%2==0 else .09),bt,.45)
    for k in range(nb):
        if k%beats==0 or (beats==4 and k%4==2):add(kick(.5),k*sb,0)
        if (beats==4 and k%2==1) or (beats==3 and k%3!=0):add(clap(.16),k*sb,-.1)
    # cola: acorde final que se apaga y cascabeles
    last=chords[-1][0]
    for q,nn in enumerate(CH[last]):add(bell(hz(nn)*2 if q else hz(nn)*2,2.,.12),t,(q-1.5)*.3)
    for k in range(6):add(jingle(.12*(1-k/6)),t+k*sb/2,.4)
    # eco suave
    d1,d2=int(SR*.19),int(SR*.31)
    wet=np.zeros_like(mix);wet[0,d1:]+=mix[1,:-d1]*.22;wet[1,d2:]+=mix[0,:-d2]*.2;wet[0,2*d1:]+=mix[0,:-2*d1]*.08;wet[1,2*d2:]+=mix[1,:-2*d2]*.07
    mix+=wet;mix=mix[:,:int(SR*L)]
    fade=np.ones(mix.shape[1]);fl=int(SR*tail);fade[-fl:]=np.linspace(1,0,fl)**1.5;mix*=fade
    mix=np.tanh(mix*1.1);mix/=np.abs(mix).max()/.89
    pcm=(mix.T*32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-c:a','aac','-b:a','96k',out],input=pcm,check=True)
    print(name,round(L,2),'s')
    return L

# ---------- Jingle Bells (J. Pierpont, 1857) en Sol ----------
JB=[('B4',1),('B4',1),('B4',2),('B4',1),('B4',1),('B4',2),('B4',1),('D5',1),('G4',1.5),('A4',.5),('B4',4),
    ('C5',1),('C5',1),('C5',1.5),('C5',.5),('C5',1),('B4',1),('B4',1),('B4',.5),('B4',.5),('B4',1),('A4',1),('A4',1),('B4',1),('A4',2),('D5',2),
    ('B4',1),('B4',1),('B4',2),('B4',1),('B4',1),('B4',2),('B4',1),('D5',1),('G4',1.5),('A4',.5),('B4',4),
    ('C5',1),('C5',1),('C5',1.5),('C5',.5),('C5',1),('B4',1),('B4',1),('B4',.5),('B4',.5),('D5',1),('D5',1),('C5',1),('A4',1),('G4',4)]
JBc=[('G',4),('G',4),('G',4),('G',4),('C',4),('G',4),('A7',4),('D7',4),('G',4),('G',4),('G',4),('G',4),('C',4),('G',4),('D7',4),('G',4)]
# ---------- We Wish You a Merry Christmas (tradicional) en Sol, 3/4 ----------
WW=[('G4',1),('G4',.5),('A4',.5),('G4',.5),('F#4',.5),('E4',1),('E4',1),('E4',1),('A4',1),('A4',.5),('B4',.5),('A4',.5),('G4',.5),('F#4',1),('D4',1),('D4',1),
    ('B4',1),('B4',.5),('C5',.5),('B4',.5),('A4',.5),('G4',1),('E4',1),('D4',.5),('D4',.5),('E4',1),('A4',1),('F#4',1),('G4',2),('D4',1)]
WWc=[('G',3),('C',3),('A7',3),('D',3),('B7',3),('Em',3),('C',1.5),('D',1.5),('G',3)]
# segunda vuelta una octava más alta para las campanitas
def up(m):
    out=[]
    for nt,d in m:
        if nt:out.append((nt[:-1]+str(int(nt[-1])+1),d))
        else:out.append((nt,d))
    return out
WW2=WW+up(WW)
WWc2=[(c,d) for c,d in WWc]+[(c,d) for c,d in WWc]
# ---------- Deck the Halls (tradicional galés) en Fa ----------
A1=[('C5',1.5),('Bb4',.5),('A4',1),('G4',1),('F4',1),('G4',1),('A4',1),('F4',1),('G4',.5),('A4',.5),('Bb4',.5),('G4',.5),('A4',1.5),('G4',.5),('F4',1),('E4',1),('F4',2)]
DH=A1+A1+[('G4',1.5),('A4',.5),('Bb4',1),('G4',1),('A4',1.5),('Bb4',.5),('C5',1),('G4',1),('A4',.5),('B4',.5),('C5',1),('D5',.5),('E5',.5),('F5',1),('E5',1),('D5',1),('C5',2),
   ('C5',1.5),('Bb4',.5),('A4',1),('G4',1),('F4',1),('G4',1),('A4',1),('F4',1),('D5',.5),('D5',.5),('D5',.5),('D5',.5),('C5',1.5),('Bb4',.5),('A4',1),('G4',1),('F4',2)]
DHc=[('F',4),('F',2),('C7',2),('F',2),('C7',2),('C7',2),('F',2)]*2+[('C',4),('F',2),('C',2),('F',2),('G7',2),('C',4),('F',4),('F',2),('C7',2),('Bb',2),('F',2),('C7',2),('F',2)]
if __name__=='__main__':
    o='/home/claude/xmus/'
    a=render('Jingle Balls',152,4,JB,JBc,out=o+'x0.m4a')
    b=render('We Wish You a Merry Birdie',168,3,WW2,WWc2,out=o+'x1.m4a')
    c=render('Deck the Greens',138,4,DH,DHc,out=o+'x2.m4a')
    print(a,b,c)
