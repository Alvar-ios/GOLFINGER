s=open('v65.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
css='''<style id="p66">
#menu{overflow-x:hidden;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
@media(max-width:700px) and (max-height:790px){
#menu{padding-top:max(2.6vh,calc(26px + env(safe-area-inset-top)));padding-bottom:calc(14px + env(safe-area-inset-bottom))}
#menu #logo>#lg{width:clamp(120px,min(60vw,24vh),310px)}
#menu .nav{gap:10px}
.op6 .seg button{height:40px}
#m6 .bb button,.nav .bb button{min-height:52px}
}
@media(max-width:700px) and (max-height:660px){
#menu #logo>#lg{width:clamp(110px,min(60vw,19vh),310px)}
#menu .nav{gap:6px}#menu{padding-top:max(2vh,calc(22px + env(safe-area-inset-top)))}
.op6 .seg button{height:34px}#m6 .bb button,.nav .bb button{min-height:46px}
}
</style>'''
rep('</body>',css+'</body>')
open('index.html','w').write(s)
