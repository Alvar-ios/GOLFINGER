# plantas propias de cada hoyo. matas: 0 lentisco 1 jara 2 retama/tojo 3 lavanda 4 adelfa 5 buganvilla 6 camelia 7 agapanto 8 junco 9 romero 10 uña de gato 11 hierba dorada
import numpy as np
def pon(h,arbol,mata,qD,den,rn,gc,L,TE,box,D,ex,F,FT,wood,A0):
    x0,x1,f0,f1=box
    def al(n,fn,s=(.6,1.1),k=11,t=9):
        c=0
        for _ in range(n*t):
            x,y=rn.uniform(x0+2,x1-2),rn.uniform(f0+2,f1-2)
            if fn(x,y) and mata(x,y,rn.uniform(*s),k if not isinstance(k,tuple) else int(rn.choice(k))):c+=1
            if c>=n:break
        return c
    ph=rn.uniform(0,9,6);man=lambda x,y,s=.06:np.sin(x*s+ph[0])+np.sin(y*s*1.1+ph[1])+np.sin((x+y)*s*.7+ph[2])
    fuera=lambda x,y:qD('in16',x,y)<-.6
    if h in(2,3,5,8,11,15):
        al({2:620,3:420,5:760,8:520,11:380,15:480}[h],lambda x,y:fuera(x,y) and man(x,y)>-.7 and qD('mar',x,y)<-1,(.5,1.05),11)
        al({2:110,3:90,5:40,8:120,11:110,15:70}[h],lambda x,y:fuera(x,y) and man(x,y,.045)<-1.1 and qD('in16',x,y)<-4 and qD('mar',x,y)<-2,(.9,1.7),2)
        al(60,lambda x,y:fuera(x,y) and qD('mar',x,y)<-1,(.5,.9),(0,9))
    if h==16:
        al(260,lambda x,y:qD('mar',x,y)>-6 and qD('water',x,y)<-4 and man(x,y)>-.4,(.7,1.5),10);al(320,lambda x,y:fuera(x,y) and qD('water',x,y)<-9,(.5,1.0),11)
        for x,y in[(-34,L-52),(-52,L-30),(-60,L+6),(-46,L+30),(30,L+32),(44,L+16),(-20,L+40),(6,L+44),(-78,L-70),(-90,L-40),(-30,14),(-44,-8),(-64,24),(24,-28),(-14,-30)]:
            for _ in range(3):arbol(x+rn.uniform(-7,7),y+rn.uniform(-7,7),rn.uniform(3.0,4.8),16,int(rn.choice([0,1,2])))
    if h==1:
        for x,y in[(-24,22),(25,40),(-26,62),(27,84),(-29,104),(29,14)]:arbol(x,y,rn.uniform(1.5,2.1),18)
        al(60,lambda x,y:qD('inb',x,y)>2.5 and qD('in16',x,y)<-1.2,(.4,.8),(0,9,11))
    if h==4:al(120,lambda x,y:fuera(x,y) and qD('water',x,y)<-2,(.5,1.),(0,9))
    if h==6:
        for _ in range(26):
            x,y=rn.uniform(x0,x1),rn.uniform(f0,f1)
            if abs(x)>24:arbol(x,y,rn.uniform(2.4,3.6),10)
    if h==6:al(70,lambda x,y:abs(x)>30 and qD('in16',x,y)<6,(.7,1.3),(0,4,9))
    if h==9:al(150,lambda x,y:-4<qD('water',x,y)<-.8,(.7,1.2),8);al(120,lambda x,y:fuera(x,y),(.5,1.),(0,9,11))
    if h==10:
        al(330,lambda x,y:fuera(x,y) and qD('bunker',x,y)<-.9,(.5,1.15),(0,9,11));al(120,lambda x,y:qD('bunker',x,y)>1.2 and abs(x)>16,(.45,.8),(11,9),12)
    if h in(12,13):   # azaleas
        c=[(-26,L+24,18,5),(4,L+27,22,5),(30,L+20,12,6)] if h==12 else [(-30,L-8,8,14),(-24,L+20,12,7),(20,L+26,16,6),(34,L-4,6,16),(-40,L-60,7,30)]
        for x,y,a,b in c:
            for _ in range(130):
                u,v=x+rn.normal()*a*.6,y+rn.normal()*b*.6;mata(u,v,rn.uniform(.9,1.7),int(rn.choice([4,4,5,6])))
        al(60,lambda x,y:qD('in16',x,y)<0,(.7,1.2),(4,0,5))
    if h==14:
        for r in ex['tierra']:
            m=r.mean(0)
            for p in r[::1]:
                u=(p-m)/np.hypot(*(p-m));q=p-u*2.0
                for s in(-.8,.8):mata(q[0]+u[1]*s,q[1]-u[0]*s,rn.uniform(.55,.85),int(rn.choice([5,5,4,3])),0 if qD('bunker',*q)<-.6 and qD('green',*q)<-1.5 else 1) if qD('bunker',*q)<-.6 and qD('green',*q)<-1.2 else None
        for x,y,q in[(-16,L+13,1.5),(-19,L+3,1.3),(19,L+12,1.6),(23,L+1,1.4),(12,L+18.5,1.3)]:arbol(x,y,q,9,1)
        al(60,lambda x,y:y<40 and qD('water',x,y)<-2 and qD('in16',x,y)<2,(.6,1.1),(5,4,0))
    if h==17:
        arbol(-12.5,L-9,1.6,15);al(90,lambda x,y:-5<qD('water',x,y)<-1 and np.hypot(x-gc[0],y-gc[1])>30,(.6,1.1),(8,0,11))
        for x,y in[(-60,L+10),(62,L-20),(58,L+22),(-66,60),(70,40)]:arbol(x,y,2.6,6)
    if h==18:
        c=0
        for _ in range(900):
            x,y=rn.uniform(x0-50,x1+50),rn.uniform(130,f1+50)
            if abs(x)>42+.0*y or y>L+62:c+=bool(arbol(x,y,rn.uniform(2.2,4.2),3 if rn.rand()<.75 else 12,int(rn.choice([1,1,0]))))
            if c>150:break
        al(260,lambda x,y:y>110 and qD('in16',x,y)<-1,(.6,1.3),(11,11,0,9));al(60,lambda x,y:y<4,(.5,1.),(11,9))
