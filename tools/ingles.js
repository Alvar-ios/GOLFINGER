// Textos que se quedan en español con el juego en inglés. Uso: node tools/ingles.js [index.html]
// Lee el diccionario del propio juego, lo aplica a todas las frases del código y enseña las que siguen teniendo español.
// Lo que sale como nombre de hoyo o de canción está bien así. Las frases que se montan con números o nombres hay que mirarlas jugando.
const fs=require('fs');const F=process.argv[2]||'index.html';let s=fs.readFileSync(F,'utf8');
const a=s.indexOf('var D={'),b=s.lastIndexOf('<script',a),e=s.indexOf('</script>',a);let t=s.slice(s.indexOf('>',b)+1,e);
let src=t.slice(0,t.indexOf('var tx=new WeakMap()')).replace(/^\s*\(function\s*\(\)\s*\{/,'');
const T=new Function('localStorage','window',src+';return T;')({getItem:()=>null},{});
const rest=(s.slice(0,b)+s.slice(e)).split('\n').filter(l=>l.length<400000&&!/^\s*(\/\/|<!--)/.test(l)).join('\n').replace(/\/\*[\s\S]*?\*\//g,'').replace(/<!--[\s\S]*?-->/g,'');
const ES=/[¿¡áéíóúñ]|\b(el|la|los|las|de|del|con|para|tu|tus|su|una|un|sin|por|hoy|ayer|desde|golpes?|hoyos?|vueltas?|jugar|juega|invitar|amigos?|grupos?|partidas?|viento|salidas?|calles?|palo|bola|volver|cerrar|guardar|otra|nada|todos?|quién|gana|marcas|copiar|enviar|borrar|salir|crear|siguiente|anterior|listo|semana|elige|toca|pulsa|quitar|poner|puesto|reto|que|se|te|tienes|esta|este|cada|ver|lleva|media|entre|hasta|corto|largo|nadie|solo|muy|bien|mal|puro|dentro|fuera|arriba|abajo|dcha|izda|empate|perdido|ganado|puntos?|premio|abre|cierra|faltan?|quedan?)\b/i;
const seen=new Map();
const re=/(?<=[>`'}"])([^<>`'{}"\n]{2,420})(?=[<`'$"])/g;let m;
while(m=re.exec(rest)){const x=m[1];re.lastIndex=m.index+1+Math.max(0,x.length-1);if(!ES.test(x)||/&&|\|\||[=;\[\]]|\w\(|^\s*[,:?+.)]\s*$|\w\.\w+\(|\/[a-z-]+\.(m4a|jpg|png)/.test(x))continue;
 const p=rest.slice(Math.max(0,m.index-520),m.index);let bil=0;for(const g of p.matchAll(/\bL[A-Z]?\(|LZ\(\[|\bes:|lang==='es'\?|\['/g)){const q=p.slice(g.index+g[0].length);let d=0,ok=1;for(const c of q.replace(/'(?:[^'\\]|\\.)*'/g,'')){if(c==='('||c==='['||c==='{')d++;if(c===')'||c===']'||c==='}'){d--;if(d<0){ok=0;break}}if(c===','&&d===0&&0)ok=0}if(ok){bil=1}}
 const y=T(x);if(!ES.test(y))continue;if(!seen.has(x))seen.set(x,[y,bil,p.slice(-40).replace(/\n/g,' ')]);else if(!bil)seen.get(x)[1]=0}
let n=0;for(const [x,[y,bil,p]] of seen)if(!bil){n++;console.log((x===y?'= ':'~ ')+y.slice(0,150)+'   «'+p+'»')}console.log(seen.size,n);
