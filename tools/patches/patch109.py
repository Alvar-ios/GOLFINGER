# patch109: los avisos salen por encima del menú y de Competir (quedaban tapados por el logo)
s=open('/home/claude/golf/v109.html',encoding='utf-8').read()
a="body.mret[data-z=range]:not(.fly) #toast{"
assert s.count(a)==1
s=s.replace(a,"body.menu #toast,body.cmp #toast{z-index:8;top:calc(70px + env(safe-area-inset-top))}"+a)
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
