# Tarjetas de Navidad. Lee v92.html y escribe index.html
import re,json
s=open('/home/claude/golf/v92.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function paintCard(R){",open('/home/claude/golf/card92.js').read()+"function paintCard(R){const M=R.xr?2:XM?1:0;")
rep("g.addColorStop(0,'#1fa9ea');g.addColorStop(1,'#bdeefb');x.fillStyle=g;x.fillRect(0,0,KW,KH);","g.addColorStop(0,M===2?'#0f1c5a':M?'#3f8fd8':'#1fa9ea');if(M===2)g.addColorStop(.55,'#2c4fb0');g.addColorStop(1,M===2?'#7fb2ea':M?'#e6f5fd':'#bdeefb');x.fillStyle=g;x.fillRect(0,0,KW,KH);if(M===2){for(let i=0;i<26;i++)kStar(x,(i*431)%KW,40+(i*197)%560,5+(i*5)%9);{const k=document.createElement('canvas');k.width=k.height=160;const q=k.getContext('2d');q.fillStyle='#fff6d6';q.beginPath();q.arc(80,80,62,0,7);q.fill();q.globalCompositeOperation='destination-out';q.beginPath();q.arc(52,64,54,0,7);q.fill();x.save();x.shadowColor='#fff3c0';x.shadowBlur=44;x.drawImage(k,862,168);x.restore()}}")
rep("x.fillStyle=i%2?'#ffffff30':'#ffffff00';","x.fillStyle=i%2?(M===2?'#9cc4ff22':'#ffffff30'):'#ffffff00';")
rep("g.addColorStop(0,'#fff6c8');g.addColorStop(.55,'#ffe58a90');g.addColorStop(1,'#ffe58a00');","g.addColorStop(0,M===2?'#bfe3ffd0':'#fff6c8');g.addColorStop(.55,M===2?'#7fb6ff70':'#ffe58a90');g.addColorStop(1,M===2?'#7fb6ff00':'#ffe58a00');")
rep("hill('#8ad79a',[700,560,800,620]);hill('#5fc04a',[800,720,650,790]);hill('#4ca63e',[900,820,900,860]);","const HC=M===2?['#8fb2e4','#bcd6f3','#7fa9dc']:M?['#dbe9f4','#f7fbfe','#cfe2ee']:['#8ad79a','#5fc04a','#4ca63e'];hill(HC[0],[700,560,800,620]);hill(HC[1],[800,720,650,790]);hill(HC[2],[900,820,900,860]);if(M===2)kIce(x,KW,812,KH);if(M===1)for(const[X,Y,q]of[[70,730,.9],[1012,690,.62],[150,715,.55]]){x.lineWidth=8;x.strokeStyle=ink;x.lineJoin='round';for(let i=0;i<3;i++){const w=(74-i*16)*q,y=Y-i*44*q;x.beginPath();x.moveTo(X-w,y);x.lineTo(X,y-84*q);x.lineTo(X+w,y);x.closePath();x.fillStyle='#2f8f4e';x.fill();x.stroke()}x.beginPath();x.arc(X,Y-172*q,9*q,0,7);x.fillStyle=sunc;x.fill()}")
rep("x.clip();x.fillStyle='#ffffff1c';for(let i=-2;i<16;i++)","x.clip();x.fillStyle=M?'#ffffff00':'#ffffff1c';for(let i=-2;i<16;i++)")
# bandera con luces, y muñeco en lugar de la bola en el reto
rep("/* rótulo */\n","if(M){const C=['#ffd23f','#ff5a5a','#5fe08a','#6cc4ff'];for(let i=0;i<7;i++){const X=925+(i%2?9:-9),Y=488+i*37,q=x.createRadialGradient(X,Y,1,X,Y,26);q.addColorStop(0,C[i%4]);q.addColorStop(1,C[i%4]+'00');x.fillStyle=q;x.fillRect(X-26,Y-26,52,52);x.beginPath();x.arc(X,Y,8,0,7);x.fillStyle=C[i%4];x.fill();x.lineWidth=3;x.strokeStyle=ink;x.stroke()}}\n if(M===2)kMan(x,134,752,1.12);if(M===1)kHat(x,176,347,.62,-.28);\n if(M)kGar(x,KW,-6);if(M)kFlk(x,KW,790,M===2?70:90,.95);\n /* rótulo */\n")
rep("x.setLineDash([3,32]);x.lineWidth=13;x.strokeStyle=pap;x.beginPath();x.moveTo(60,742);","if(M!==2){x.setLineDash([3,32]);x.lineWidth=13;x.strokeStyle=pap;x.beginPath();x.moveTo(60,742);")
rep("circ(184+a,376+b,3.6);x.fill()}\n","circ(184+a,376+b,3.6);x.fill()}}\n")
rep("x.fillStyle=pap;x.fillText('Golfinger',0,0);x.restore();","x.fillStyle=M===2?'#dff3ff':pap;x.fillText('Golfinger',0,0);x.restore();if(M){kHat(x,262,72,.92,-.30)}")
rep("pillT(R.xr?'Reto Navideño, 18 hoyos congelados':","if(M===2){const t=LT('RETO NAVIDEÑO','CHRISTMAS CHALLENGE');x.font='46px \"Lilita One\",sans-serif';const w=x.measureText(t).width+76;box(KW/2-w/2,184,w,76,38,'#e23b3f',8);kSnow(x,KW/2-w/2+26,186,w-52,15);F(46);txt(t,KW/2,240,'#fff',13)}else pillT(")
rep("x:'Valderrama, los 18 hoyos'}[R.c]","x:'Valderrama, los 18 hoyos'}[R.c]") if 0 else None
rep("', desde '+R.tee,226,ink,pap);","', desde '+R.tee,226,M?'#c62f38':ink,pap);")
rep("F(80);txt(say,KW/2,330,sunc,24);","F(80);txt(M===2&&df<0?LT('¡Hielo en las venas!','Ice in your veins!'):M===2&&df>9*u?LT('Te has quedado helado','Frozen solid'):say,KW/2,M===2?344:330,sunc,24);")
rep("txt(String(tot),KW/2,by,pap,42);","txt(String(tot),KW/2,by,M===2?'#dff3ff':pap,42);if(M===2){x.save();x.globalCompositeOperation='source-atop';x.restore()}")
rep("if(R.rec){","if(M===2&&R.pos){const t=R.pos<=10?LT(`${R.pos}.º del mundo · ¡gorro!`,`#${R.pos} in the world · hat!`):LT(`${R.pos}.º del mundo`,`#${R.pos} in the world`);x.save();x.translate(KW/2+40,742);x.rotate(-.025);x.font='46px \"Lilita One\",sans-serif';const w=x.measureText(t).width+76;box(-w/2,-44,w,76,24,sunc,8);F(46);txt(t,0,11,ink,0);x.restore();if(R.pos<=10)kHat(x,KW/2+40+w/2-8,716,.62,.24)}else if(R.rec){")
s=s.replace("x.fillStyle=ink;if(two){x.fillRect(X0,Y0,W0,44)","x.fillStyle=M===2?'#1c2f80':M?'#c62f38':ink;if(two){x.fillRect(X0,Y0,W0,44)")
rep(" /* tres datos */"," if(M)kSnow(x,X0+22,Y0-1,W0-44,9);\n /* tres datos */")
rep("txt(a[1],X+w/2,1210,ink,0)});","txt(a[1],X+w/2,1210,ink,0);if(M)kSnow(x,X+20,1100,w-40,12)});")
rep("const KW=1080,KH=1350;","const KW=1080,KH=1350,LT=(a,b)=>cfg.lang==='es'?a:b;")
# el puesto llega después de pintar la tarjeta: se guarda y se repinta
rep("if(o&&o.pos){say(","if(o&&o.pos){if(cfg.last&&cfg.last.xr){cfg.last.pos=o.pos;cfg.last.of=o.of;save();if(document.body.classList.contains('tj'))drawCard()}say(")
rep("m=`${t} golpes (${d?toPar(d):'par'}) en ${donde(R.c)}, en Golfinger.","m=R.xr?LT(`${t} golpes en el Reto Navideño de Golfinger${R.pos?`, ${R.pos}.º del mundo`:''}. ¿Me ganas? https://golfinger.vercel.app`,`${t} strokes in the Golfinger Christmas Challenge${R.pos?`, #${R.pos} in the world`:''}. Can you beat me? https://golfinger.vercel.app`):`${t} golpes (${d?toPar(d):'par'}) en ${donde(R.c)}, en Golfinger.")
rep("window.lab={meUI2:meUI,","window.lab={paintCard,meUI2:meUI,")
open('/home/claude/golf/index.html','w').write(s);print('ok',len(s))
