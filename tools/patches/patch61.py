s=open('v60.html',encoding='utf-8').read()
a='#flyB{position:fixed;'
assert s.count(a)==1
css='.shb{display:flex!important;align-items:center!important;justify-content:center!important;padding:0!important}.shb svg{display:block;margin:0;flex:none}'
s=s.replace(a,css+a)
open('index.html','w',encoding='utf-8').write(s)
