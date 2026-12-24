# patch104: en inglés, los miles con coma (5,300 rpm) y los decimales con punto
s=open('/home/claude/golf/v104.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)
rep("if(out.indexOf(',')>0)out=out.replace(/(\\d),(\\d)/g,'$1.$2');","if(/\\d[.,]\\d/.test(out))out=out.replace(/(\\d),(\\d{1,2})(?!\\d)/g,'$1.$2').replace(/(\\d)\\.(\\d{3})(?!\\d)/g,'$1,$2');")
import re
m=re.search(r'"Equilibrada\. Ni castiga ni regala\.": "([^"]*)"',s);print(m[1]);s=s.replace(m[0],'"Equilibrada. Ni castiga ni regala.": "Balanced. It won\'t punish you or bail you out."')
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
