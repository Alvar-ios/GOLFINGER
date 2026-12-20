s=open('v59.html',encoding='utf-8').read()
a='#flyB{position:fixed;'
assert s.count(a)==1
css='.nav .hs{gap:8px}.nav .hs .shb{flex:0 0 54px}.nav .hs .fire{left:calc(54px + 8px + 2%);right:calc(54px + 8px + 2%)}.nav .hs .imp{min-height:62px;padding:6px 4px}.nav .hs .imp b{font-size:clamp(18px,6.3vw,25px);white-space:nowrap;line-height:1.05}.nav .hs .imp small{font-size:clamp(9px,2.9vw,11.5px);white-space:nowrap;line-height:1.2}@media(max-width:340px){.nav .hs .imp small{font-size:8px}}'
s=s.replace(a,css+a)
open('index.html','w',encoding='utf-8').write(s)
