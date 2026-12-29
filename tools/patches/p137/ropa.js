 SW=['#fffdf6','#23282e','#16324a','#3f8fe0','#ff5a3c','#ffc93c','#3fa05a','#c9b48a','#ff7d6b','#8fd3b6','#b79be8','#7cc4f0','#ff9fc0'],PIEL=['#ffdcc2','#f3b98c','#c98a5c','#8a5636','#5a3622'],PELOS=['#2a211d','#5b3a26','#a8642f','#e3b04b','#c4502d','#b9bcc2'],
 /* [clave, nombre, letra de la opción, letra del color, opciones [texto, valor], colores]; cada uno con las suyas */
 ropaL=()=>{const X=cfg.ch.x?1:0;return[['x','Persona','x','',[['Chico',0],['Chica',1]],[]],['h','Pelo','h','hc',X?[['Coleta',0],['Moño',1],['Melena',2]]:[['Corto',0],['Rizado',1],['Rapado',2]],PELOS],['s','Piel','','s',[],PIEL],
 ['t','Parte de arriba','t','tc',X?[['Sin mangas',2],['Polo',1],['Jersey',0]]:[['Jersey',0],['Polo',1]],X?[0,8,11,10,5]:[0,3,4,5,6]],['p',X?'Falda y pantalón':'Pantalón','p','pc',X?[['Falda',2],['Corto',1],['Largo',0]]:[['Largo',0],['Corto',1]],X?[0,2,8,9,12]:[0,1,'#2c5a86',6,7]],
 ['g','Guante','g','gc',[['No',0],['Sí',1]],X?[0,1,3,8,10]:[0,1,3,4,5]],['z','Zapatos','z','zc',[['Clásicos',0],['Deportivas',1]],X?[0,1,2,8,9]:[0,1,2,4,7]]]};
/* un toque en la ropa: x cambia de persona; el resto, una prenda o un color */
function chPon(w,v){if(w==='x')chCambia(+v);else cfg.ch[w]=/^[zptgh]$/.test(w)?+v:v}
