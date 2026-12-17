import re,subprocess
s=open('/home/claude/golf/index.html').read()
for i,m in enumerate(re.finditer(r'<script(?![^>]*(?:src|json))[^>]*>(.*?)</script>',s,re.S)):
    open(f'/tmp/s{i}.js','w').write(m[1]);e=subprocess.run(['node','--check',f'/tmp/s{i}.js'],capture_output=True,text=True).stderr[-500:]
    if e:print(i,e)
