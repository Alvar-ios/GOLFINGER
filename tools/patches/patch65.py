s=open('v64.html',encoding='utf-8').read()
assert s.count('F>FOR+5&&')==1
open('index.html','w',encoding='utf-8').write(s.replace('F>FOR+5&&','F>FOR+12&&'))
