import base64,re
s=open('v09.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
L='fnt/x_fontsource-lilita-one-5.3.1.tgz/package/files/lilita-one-latin-400-normal.woff2';N='fnt/x_fontsource-variable-nunito-5.3.1.tgz/package/files/nunito-latin-wght-normal.woff2'
i=s.index('<link rel="preconnect" href="https://fonts.gstatic.com"');j=s.index('rel="stylesheet">',i)+17
s=s[:i]+f"""<style>
/* Tipografías dentro del archivo: Lilita One y Nunito (licencia SIL OFL 1.1). Así no dependen de ningún servidor */
@font-face{{font-family:"Lilita One";font-weight:400;font-display:block;src:url(data:font/woff2;base64,{b(L)}) format("woff2")}}
@font-face{{font-family:Nunito;font-weight:200 1000;font-display:block;src:url(data:font/woff2;base64,{b(N)}) format("woff2")}}
@font-face{{font-family:Signos;font-weight:200 1000;font-display:block;unicode-range:U+2197-2198,U+266A;src:url(data:font/woff2;base64,{b('fnt/ico.woff2')}) format("woff2")}}
</style>"""+s[j:]
s=s.replace('"Lilita One",Nunito,sans-serif','"Lilita One",Signos,Nunito,sans-serif').replace("'Lilita One',Nunito,sans-serif","'Lilita One',Signos,Nunito,sans-serif")
r("800 16px/1.3 Nunito,system-ui,sans-serif","800 16px/1.3 Nunito,Signos,system-ui,sans-serif")
r("font:800 16px Nunito,sans-serif","font:800 16px Nunito,Signos,sans-serif")
# las etiquetas y la tarjeta se pintan cuando las letras ya están
r("menu();apply();document.fonts&&document.fonts.load('40px \"Lilita One\"').then(()=>layout()).catch(()=>{});","menu();apply();fonts.then(layout);")
r("const T=THREE,$=s=>document.getElementById(s)","const fonts=Promise.all(['400 40px \"Lilita One\"','800 30px Nunito','900 30px Nunito'].map(f=>document.fonts?document.fonts.load(f,'Golfinger 10').catch(()=>{}):0));\nconst T=THREE,$=s=>document.getElementById(s)")
r("function drawCard(){const R=cfg.last;if(!R)return;","async function drawCard(){const R=cfg.last;if(!R)return;await fonts;")
r("-webkit-touch-callout:none}\nbutton,input,select","-webkit-touch-callout:none;-webkit-text-size-adjust:100%;text-size-adjust:100%}\nbutton,input,select")
r("border:0;background:none;font-size:14px;white-space:nowrap;padding:6px 12px;min-height:34px;opacity:.85}","border:0;background:none;font-family:\"Lilita One\",Signos,Nunito,sans-serif;font-weight:400;font-size:17px;letter-spacing:.3px;color:var(--paper);-webkit-text-stroke:4.5px var(--ink);paint-order:stroke fill;white-space:nowrap;padding:4px 12px;min-height:36px}")
r("#tjN{height:46px;","#tjN{-webkit-appearance:none;appearance:none;margin:0;height:46px;")
r("background:#fff;font-size:13px;line-height:1.1;padding:0 8px}","background:#fff;font-size:14px;line-height:1.1;padding:0 6px}")
r("pointer-events:none;opacity:0;transition:opacity .16s}\n#big b","pointer-events:none;opacity:0}\n#big b")
r("body.fly:not(.all) #big{opacity:1}","body.fly:not(.all) #big{opacity:1;transition:opacity .16s}")
open('index.html','w').write(s);print(len(s),[m for m in re.findall(r'.{30}fonts\.g.{30}',s)])
