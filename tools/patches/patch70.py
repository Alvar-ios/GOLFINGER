s=open('index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
rep('<button type="button" value="easy">Fácil</button>','')
rep("sg('swing',[['easy','Fácil'],['mid','Normal'],['real','Real']],o.swing)","sg('swing',[['mid','Normal'],['real','Real']],o.swing)")
rep("{tee:cfg.tee,hcp:false});if(PED(o.c))","{tee:cfg.tee,hcp:false});if(o.swing==='easy')o.swing='mid';if(PED(o.c))")
rep("window.I18N&&I18N.set(cfg.lang||'en');","if(cfg.assist==='easy')cfg.assist='mid';window.I18N&&I18N.set(cfg.lang||'en');")
open('index.html','w').write(s)
