s=open('v63.html',encoding='utf-8').read()
assert s.count('F>FOR+7&&')==1
s=s.replace('F>FOR+7&&','F>FOR+5&&')
open('index.html','w',encoding='utf-8').write(s)
