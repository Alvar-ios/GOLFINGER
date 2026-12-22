# patch94: la bola bota en calle más tendida y hacia delante (normal y helada)
s=open('/home/claude/golf/v94.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("fairway:{e:1,   mu:.40,soft:.60,keep:.92,","fairway:{e:.90, mu:.34,soft:.38,keep:.92,")
rep("fairway:{bst:1.732,c0:.95,c1:.64,mu:.34,keep:.93,roll:.14,","fairway:{bst:1.45,c0:.62,c1:.46,mu:.30,soft:.34,keep:.93,roll:.14,")
rep("semi:{bst:1.45,c0:.8,c1:.6}","semi:{bst:1.25,c0:.62,c1:.48}")
rep("""La altura del bote va con el cuadrado de la velocidad de salida: por 1,73 son 3 veces más altura. La calle helada bota el triple que
   la normal y el lago, el triple que la calle helada. bst""","""La altura del bote va con el cuadrado de la velocidad de salida. La calle helada bota unas dos veces más alto que la normal,
   pero tendida y hacia delante. bst""")
open('/home/claude/golf/index.html','w').write(s)
