s=open('v62.html',encoding='utf-8').read()
a='if(F>FOR&&Math.abs(X)<250&&b.p[1]<9)bkHit()'
assert s.count(a)==1
s=s.replace(a,'if(F>FOR+7&&Math.abs(X)<250&&b.p[1]<9)bkHit()')
open('index.html','w',encoding='utf-8').write(s)
