# patch114: error del largo del nombre, en inglés
s=open('/home/claude/golf/v114.html',encoding='utf-8').read()
a='["^Te reta (.+)$", "$1 challenges you"]';assert s.count(a)==1
s=s.replace(a,a+', ["^El nombre tiene que tener entre (\\\\d+) y (\\\\d+) letras\\\\.?$", "The name must be $1 to $2 characters long."]')
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
