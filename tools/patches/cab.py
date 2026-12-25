"""Cabecera común de los parches desde el 119: abre index.html, rep() cambia un texto que tiene que aparecer n veces, cut() cambia un tramo y fin() guarda."""
import os,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');F=os.path.join(R,'index.html')
class P:
    def __init__(s): s.t=open(F,encoding='utf-8',newline='').read()
    def rep(s,a,b,n=1):
        c=s.t.count(a);assert c==n,(c,a[:160]);s.t=s.t.replace(a,b)
    def cut(s,a,z,b):
        assert s.t.count(a)==1,(s.t.count(a),a[:140]);i=s.t.index(a);j=s.t.index(z,i);s.t=s.t[:i]+b+s.t[j:]
    def fin(s,n): open(F,'w',encoding='utf-8',newline='').write(s.t);print(n,'ok',len(s.t))
