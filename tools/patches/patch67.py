s=open('v66.html').read()
for k in ('nacional','pedrena'):
    a=f'campos/{k}.jpg"';assert s.count(a)==1,(k,s.count(a))
    s=s.replace(a,f'campos/{k}.jpg?v=2"')
open('index.html','w').write(s)
