(function(){
if(window.I18N)return;
var D=/*DICT*/{},PAT=/*PAT*/[];
var lang='en';try{var c0=JSON.parse(localStorage.getItem('golpeo')||'{}');if(c0.lang==='es')lang='es'}catch(e){}
var LET=/[A-Za-z\u00C0-\u00FF]/,cache=new Map();
var NOFR={'Con':1,'Sin':1,'Hay':1,'Final':1,'Juega':1,'Individual':1,'Calles':1,'Siempre':1,'mejor':1,'gana':1,'ganan':1,'ganas':1,'Centro':1,'Real':1,'Normal':1,'Hcp':1,'Medio':1,'Libre':1,'Dentro':1,'Alta':1,'Baja':1,'Nuevo':1,'Tono':1,'Vale':1,'Efecto':1,'Recto':1,'Recta':1,'recta':1,'aro':1,'tras':1,'Camino':1,'Punta':1,'Bueno':1,'buena':1,'Mapa':1,'Menú':1};
var keys=Object.keys(D).filter(function(k){return k.length>=3&&!NOFR[k]}).sort(function(a,b){return b.length-a.length});
var esc=function(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')};
var lk=keys.filter(function(k){return LET.test(k.charAt(0))}),pk=keys.filter(function(k){return !LET.test(k.charAt(0))});
var FR=keys.length?new RegExp('(?:(^|[^A-Za-z\\u00C0-\\u00FF])('+lk.map(esc).join('|')+')(?![A-Za-z\\u00C0-\\u00FF])|('+(pk.length?pk.map(esc).join('|'):'(?!)')+'))','g'):null;
for(var i=0;i<PAT.length;i++)PAT[i][0]=new RegExp(PAT[i][0]);
function core(s){
 if(!LET.test(s))return s;
 var o=D[s];if(o!==undefined)return o;
 for(var i=0;i<PAT.length;i++){var p=PAT[i];if(p[0].test(s)){s=s.replace(p[0],p[1]);break}}
 return FR?s.replace(FR,function(a,p,k,q){return q!==undefined?D[q]:p+D[k]}):s;
}
var POST=[[/\b(wind|swing) (flojo|medio|fuerte|f\u00E1cil|normal|real)\b/g,function(a,w,v){return w+' '+{flojo:'light',medio:'medium',fuerte:'strong','fácil':'easy',normal:'normal',real:'real'}[v]}],[/\blleva (\d+) holes?\b/g,'$1 holes played'],[/\bmejor (\d+):/g,'best $1:'],[/\btras (\d+)/g,'after $1'],[/([a-z\u00E1-\u00FA]) y ([A-Z\u00C1-\u00DA])/g,'$1 and $2'],[/\bVas /g,"You're "],[/\ben (?=[A-Z\u00C1-\u00DA])/g,'at '],[/, a (\d[\d.,]* ?(?:m|cm|yd|yds)\b)/g,', $1 away'],[/\bplayed (\d+) days\b/g,'played $1 days ago'],[/\bhace (\d+) days\b/g,'$1 days ago'],[/\ba (\d+(?:[.,]\d+)? ?(?:km\/h|mph))/g,'at $1'],[/(\d) de (\d)/g,'$1 of $2'],[/\b([Tt])ees (yellow|white|black|red)\b/g,function(a,t,c){return (t==='T'?c.charAt(0).toUpperCase()+c.slice(1):c)+' tees'}],[/\bTees\b(?= [A-Z])/g,'Tees']];
function post(o){for(var i=0;i<POST.length;i++)o=o.replace(POST[i][0],POST[i][1]);return o}
function tr(s){
 var m=/^(\s*)([\s\S]*?)(\s*)$/.exec(s);if(!m[2])return s;
 var out=post(core(m[2]));
 if(out.indexOf(',')>0)out=out.replace(/(\d),(\d)/g,'$1.$2');
 return m[1]+out+m[3];
}
function T(s){
 if(lang!=='en'||typeof s!=='string'||!s)return s;
 var r=cache.get(s);if(r!==undefined)return r;
 r=tr(s);if(cache.size>3000)cache.clear();cache.set(s,r);return r;
}
var tx=new WeakMap(),at=new WeakMap(),ATTR=['aria-label','title','placeholder','alt','content'];
function skip(p){return p&&(p.nodeName==='SCRIPT'||p.nodeName==='STYLE'||p.nodeName==='TEXTAREA')}
function doText(n,force){
 if(skip(n.parentNode))return;
 var v=n.nodeValue,st=tx.get(n),base=v;
 if(st&&v===st.en){if(!force)return;base=st.es}
 var en=T(base);tx.set(n,{es:base,en:en});if(en!==v)n.nodeValue=en;
}
function doAttrs(e,force){
 if(e.nodeType!==1)return;
 for(var i=0;i<ATTR.length;i++){var a=ATTR[i];if(a==='content'&&e.nodeName!=='META')continue;
  var v=e.getAttribute(a);if(v===null)continue;
  var m=at.get(e);if(!m){m={};at.set(e,m)}var st=m[a],base=v;
  if(st&&v===st.en){if(!force)continue;base=st.es}
  var en=T(base);m[a]={es:base,en:en};if(en!==v)e.setAttribute(a,en);
 }
}
function walk(n,force){
 if(n.nodeType===3){doText(n,force);return}
 if(n.nodeType!==1&&n.nodeType!==9&&n.nodeType!==11)return;
 if(n.nodeType===1){if(n.nodeName==='SCRIPT'||n.nodeName==='STYLE')return;doAttrs(n,force)}
 for(var c=n.firstChild;c;c=c.nextSibling)walk(c,force);
}
function restore(n){
 if(n.nodeType===3){var st=tx.get(n);if(st&&n.nodeValue===st.en){n.nodeValue=st.es;tx.set(n,{es:st.es,en:st.es})}return}
 if(n.nodeType===1){var m=at.get(n);if(m)for(var a in m){var s=m[a];if(n.getAttribute(a)===s.en){n.setAttribute(a,s.es);m[a]={es:s.es,en:s.es}}}}
 for(var c=n.firstChild;c;c=c.nextSibling)restore(c);
}
var mo=new MutationObserver(function(ms){
 if(lang!=='en')return;
 for(var i=0;i<ms.length;i++){var m=ms[i];
  if(m.type==='characterData')doText(m.target);
  else if(m.type==='attributes'){var e=m.target,a=m.attributeName,s=(at.get(e)||{})[a];if(s&&e.getAttribute(a)===s.en)continue;doAttrs(e)}
  else for(var j=0;j<m.addedNodes.length;j++)walk(m.addedNodes[j]);
 }
});
mo.observe(document,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:ATTR});
function set(l){
 l=l==='es'?'es':'en';if(l===lang&&window.__i18nInit)return;
 window.__i18nInit=1;lang=l;cache.clear();
 document.documentElement.lang=l;
 if(l==='en')walk(document,true);else restore(document);
}
var P=window.CanvasRenderingContext2D&&CanvasRenderingContext2D.prototype;
if(P)['fillText','strokeText','measureText'].forEach(function(f){var o=P[f];P[f]=function(t,a,b,c){if(lang==='en'&&typeof t==='string')t=T(t);return c===undefined?o.call(this,t,a,b):o.call(this,t,a,b,c)}});
try{var ns=navigator.share;if(ns)navigator.share=function(d){if(lang==='en'&&d){d=Object.assign({},d);if(d.title)d.title=T(d.title);if(d.text)d.text=T(d.text)}return ns.call(navigator,d)}}catch(e){}
try{var cw=navigator.clipboard&&navigator.clipboard.writeText;if(cw)navigator.clipboard.writeText=function(t){return cw.call(navigator.clipboard,T(t))}}catch(e){}
['alert','confirm','prompt'].forEach(function(f){var o=window[f];window[f]=function(m,d){return o.call(window,T(m),d)}});
window.I18N={T:T,set:set,lang:function(){return lang},dict:D};
document.documentElement.lang=lang;
document.addEventListener('DOMContentLoaded',function(){if(lang==='en')walk(document,true)});
})();
