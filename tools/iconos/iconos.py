# Iconos propios de Golfinger. Rejilla de 32, contorno azul de 2.3, rellenos planos de la paleta y una luz.
N='#16324a';R='#ff5a3c';Y='#ffc93c';G='#8fe06a';D='#4aa83f';C='#8fd8f5';W='#fffdf6';L='#d3e4ee';P='#f3d6a6'
def svg(b,vb='0 0 32 32'):return f'<svg class="gi" viewBox="{vb}" fill="none" stroke="{N}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{b}</svg>'
hoy=lambda *p:''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a9c0cf" stroke="none"/>' for x,y,r in p)
import math
def rueda(cx,cy,R1,R2,n):
    p=[];
    for i in range(n):
        a=2*math.pi*i/n;w=math.pi/n
        for d,r in((-.62*w,R1),(-.42*w,R2),(.42*w,R2),(.62*w,R1)):p.append((cx+r*math.cos(a+d),cy+r*math.sin(a+d)))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'z'
I={}
# ajustes: un engranaje con una bola de golf en el centro
I['ajustes']=svg(f'<path d="{rueda(16,16,10.6,14.2,8)}" fill="{Y}"/><circle cx="16" cy="16" r="5.9" fill="{W}"/>'+hoy((14.2,14.4,1),(17.6,14,1),(16,17.2,1),(18.8,17,1),(13.6,18,1)))
# pausa: dos barras (los tees no gustaron: se reconocían peor)
I['pausa']=svg(''.join(f'<rect x="{x}" y="4.5" width="7" height="23" rx="3.2" fill="{Y}"/>' for x in(6.5,18.5)))
# clasificación: la copa lleva la bola dentro
I['copa']=svg(f'<circle cx="16" cy="7.600" r="5" fill="{W}"/>'+hoy((14.4,6.2,.9),(17.6,5.8,.9))+f'<path d="M9 10.500H4.600c0 5 2 7.800 5.600 8.200M23 10.500h4.400c0 5-2 7.800-5.600 8.200"/><path d="M8.600 10h14.800v4.500c0 5-3 8-7.400 8s-7.400-3-7.400-8z" fill="{Y}"/><path d="M12.200 13.500v2.200" stroke="{W}" stroke-width="2"/><path d="M16 22.500v3M10.500 28.500c0-2 1.500-3 3-3h5c1.500 0 3 1 3 3z" fill="{Y}"/>')
# compartir: avión hecho con una tarjeta, con la estela de puntos de la bola
I['comparte']=svg(f'<path d="M28.500 4 3.500 13.500l8.500 3.800z" fill="{W}"/><path d="M28.500 4 12 17.300l9.800 6.700z" fill="{C}"/><path d="M12 17.300v7.900l4-5.200" fill="{L}"/><path d="M4 27.500h.01M8 23.500h.01" stroke="{R}" stroke-width="3"/>')
# tutorial: el dedo que juega y la bola
I['dedo']=svg(f'<circle cx="8.300" cy="8.800" r="5.300" fill="{W}"/>'+hoy((6.8,7.4,.95),(9.8,7,.95),(8.2,10.4,.95))+f'<path d="M13.200 12.200c1.200-1.200 3-1.200 4.200 0l4 4 1.500-.9c1-.6 2.200-.4 3 .4l1.700 1.900c2.300 2.700 2.200 6.400-.3 8.900l-1 1c-2.600 2.600-6.400 2.500-9 .2l-6-5.300c-1-.9-1-2.300-.1-3.200.8-.8 2-.8 2.900-.2l1.700 1.100-3.300-4c-.9-1.200-.6-2.700.7-3.900z" fill="{P}"/><path d="M15.500 2.500c2 .6 3.500 2 4.200 4" stroke="{R}"/><path d="M2.500 17.500c.8 1.400 2 2.400 3.500 2.900" stroke="{R}"/>')
# manual: libreta de campo con el lápiz de apuntar
I['manual']=svg(f'<path d="M5 6.500c0-1.400 1-2.500 2.500-2.500H22v22H7.500C6 26 5 27 5 28.200z" fill="{D}"/><path d="M5 28.200C5 27 6 26 7.500 26H22v3.500H7c-1.200 0-2-.5-2-1.300z" fill="{W}"/><path d="M11.500 19V9l6 2.300-6 2.500" fill="{R}"/><path d="M28.800 6.500v15l-1.900 4-1.900-4v-15c0-1 .8-1.900 1.900-1.900s1.900.9 1.900 1.900z" fill="{Y}"/>')
# instalar: el móvil con un green dentro y la bola cayendo
I['instala']=svg(f'<rect x="6.500" y="8.500" width="19" height="21" rx="3.800" fill="{C}"/><path d="M6.500 22.500c5.500-2.800 13.500-2.800 19 0v3.200c0 2.100-1.700 3.800-3.800 3.800H10.300c-2.100 0-3.800-1.700-3.800-3.800z" fill="{G}"/><ellipse cx="16" cy="25.300" rx="3.700" ry="1.300" fill="{N}" stroke="none"/><path d="M13.300 2.500h5.400v9.700h4L16 19.500l-6.700-7.300h4z" fill="{R}"/>')
# mapa: el hoyo visto desde arriba
I['mapa']=svg(f'<path d="M3.500 8 12 4.500l8 3.500 8.500-3.500V24L20 27.500 12 24l-8.500 3.500z" fill="{D}"/><path d="M8.500 22.500c-.5-6 6-4.500 7-9 .6-2.700 3.500-4 6-3" stroke="{G}" stroke-width="5"/><circle cx="10" cy="11.500" r="2.300" fill="{Y}" stroke="none"/><path d="M22.500 13V5l5 2-5 2" fill="{R}" stroke-width="2"/><circle cx="8.700" cy="22" r="1.500" fill="{W}" stroke="none"/>')
# apuntar: la bandera dentro del punto de mira
I['apunta']=svg(f'<circle cx="16" cy="16" r="10.300" fill="{W}"/><path d="M16 2.500v6M16 23.500v6M2.500 16h6M23.500 16h6"/><path d="M13.500 20.500v-9l6.800 2.600-6.800 2.700" fill="{R}" stroke-width="2"/>')
# lupa del green
I['lupa']=svg(f'<path d="m21 21 7.500 7.500" stroke-width="4.600"/><circle cx="13.500" cy="13.500" r="10" fill="{G}"/><ellipse cx="13" cy="18" rx="3" ry="1.200" fill="{N}" stroke="none"/><path d="M13 18V7.500l6 2.300-6 2.400" fill="{R}" stroke-width="2"/>')
# mover la bola
I['mueve']=svg(f'<circle cx="16" cy="16" r="6.200" fill="{W}"/>'+hoy((14.3,14.4,1),(17.8,14.2,1),(16.2,18,1))+f'<path d="M12.600 6.300 16 3l3.400 3.300M12.600 25.700 16 29l3.400-3.300M6.300 12.600 3 16l3.300 3.400M25.700 12.600 29 16l-3.300 3.400" stroke="{R}" stroke-width="3"/>')
# grabar: cámara de la retransmisión
I['graba']=svg(f'<path d="M21 14.500 29 10v13.500l-8-4.500z" fill="{L}"/><rect x="3" y="11" width="18.500" height="14.500" rx="3.500" fill="{C}"/><circle cx="8.500" cy="7" r="3.700" fill="{Y}"/><circle cx="16.500" cy="7" r="3.700" fill="{Y}"/><circle cx="8" cy="16" r="1.900" fill="{R}" stroke="none"/><path d="M12.500 21h4.500" stroke="{W}"/>')
# saltar: la bola a toda velocidad
I['salta']=svg(f'<path d="M5 7.500 14 16l-9 8.500z" fill="{Y}"/><path d="M14 7.500 23 16l-9 8.500z" fill="{Y}"/><path d="M27.500 7.500v17" stroke-width="3.400"/>')
# reiniciar: otra vez alrededor de la bandera
I['reinicia']=svg(f'<path d="M7.500 9.500a11 11 0 1 1-2.300 8.300" stroke-width="6.400"/><path d="M7.500 9.500a11 11 0 1 1-2.300 8.300" stroke="{Y}" stroke-width="2.400"/><path d="M3.500 4v8h8z" fill="{Y}"/><path d="M14 21v-9l6 2.300-6 2.400" fill="{R}" stroke-width="2"/>')
# jugador: cabeza de bola con gorra, como el personaje de la portada
cara=lambda t='':f'<g{t}><path d="M10.200 30V20.500c0-3.600 2.400-6 5.800-6s5.800 2.400 5.800 6V30z" fill="{P}"/><path d="M15.300 21.500c.3 2 1.900 3 4.200 2.700M16.500 27.500c1-.6 2.300-.8 3.500-.6" stroke-width="1.900"/><circle cx="16" cy="9.600" r="7.300" fill="{W}"/>{hoy((13.2,8.2,1),(16.8,6.4,1),(19.4,9.4,1),(15.4,11.4,1),(18.4,12.9,1))}</g>'
I['jugador']=svg(cara())
I['invita']=svg(cara(' transform="translate(-3.500 0)"')+f'<circle cx="24.500" cy="22.500" r="5.900" fill="{G}"/><path d="M24.500 19.800v5.400M21.800 22.500h5.400" stroke-width="2.300"/>')
# seguir la bola
I['sigue']=svg(f'<path d="M4 11V6.500C4 5 5 4 6.500 4H11M21 4h4.500C27 4 28 5 28 6.500V11M28 21v4.500c0 1.500-1 2.500-2.500 2.500H21M11 28H6.500C5 28 4 27 4 25.500V21"/><circle cx="17.500" cy="14.500" r="5.300" fill="{W}"/>'+hoy((16,13,.95),(19,13,.95),(17.5,16.4,.95))+f'<path d="M9 23h.01M12 19.800h.01" stroke="{R}" stroke-width="3"/>')
# retar: el guante que se lanza
I['guante']=svg(f'<path d="M10 29V19.500L5.600 14c-.9-1.200-.6-2.600.5-3.400 1-.7 2.300-.5 3.100.4l1.600 1.900V5.500c0-1.200.8-2 1.900-2s1.900.8 1.900 2V4.300c0-1.200.8-2 1.900-2s1.900.8 1.900 2v1.400c0-1.100.8-1.900 1.900-1.900s1.900.8 1.900 1.900v2.500c0-1 .8-1.800 1.800-1.800s1.800.8 1.800 1.900V18c0 2-1.300 3.300-1.300 5.500V29z" fill="{W}"/><path d="M10 24h13.800V29H10z" fill="{R}"/><path d="M14.600 5.500V12M18.400 5.700V12M22.200 8.200V12.500" stroke-width="1.900"/>')
# práctica: el cubo de bolas del range
I['cubo']=svg(''.join(f'<circle cx="{x}" cy="{y}" r="4.100" fill="{W}"/>' for x,y in((10,10.500),(22,10.500),(16,7.400)))+hoy((15,6.4,.9),(17.6,7.4,.9),(9,9.6,.9),(22.8,9.6,.9))+f'<path d="M5.500 13h21l-2.300 14.300c-.2 1.300-1.200 2.200-2.500 2.200H10.300c-1.300 0-2.300-.9-2.500-2.200z" fill="{R}"/><path d="M7 21.500c5.500 1.600 12.500 1.600 18 0" stroke="{W}" stroke-width="2.600"/><path d="M5 13h22"/>')
# posición de la bola entre los pies
I['pies']=svg(f'<path d="M5.500 6.500c2.600 0 3.800 2.300 3.500 5.300-.2 1.900-.8 2.600-.7 4.600.1 3.700-.6 6.600-2.800 6.600s-2.900-2.900-2.800-6.600c.1-2-.5-2.700-.7-4.600C1.700 8.800 2.900 6.500 5.500 6.500z" transform="translate(.7 1.300)" fill="{Y}"/><path d="M26.500 6.500c2.600 0 3.800 2.300 3.500 5.300-.2 1.900-.8 2.600-.7 4.600.1 3.700-.6 6.600-2.800 6.600s-2.900-2.900-2.800-6.600c.1-2-.5-2.700-.7-4.600-.3-3 .9-5.300 3.500-5.300z" transform="translate(-.7 1.300)" fill="{Y}"/><circle cx="16" cy="16.300" r="4.700" fill="{W}"/>'+hoy((14.8,15,.85),(17.4,15.2,.85),(16,17.900,.85))+f'<path d="M8.500 27.500h15M11 24.900l-2.600 2.600 2.600 2.600M21 24.900l2.600 2.600-2.600 2.600" stroke="{R}" stroke-width="2.200"/>')
# sonido y música, para la pausa y los ajustes
I['musica']=svg(f'<path d="M12.500 23.500V7.500L26 4.500v16"/><path d="M12.500 11.500 26 8.500"/><ellipse cx="8.800" cy="23.800" rx="4.300" ry="3.600" fill="{Y}"/><ellipse cx="22.300" cy="20.800" rx="4.300" ry="3.600" fill="{Y}"/>')
I['efectos']=svg(f'<path d="M4 12h5.500L17 5.500v21L9.500 20H4z" fill="{Y}"/><path d="M21.500 11.500c2.400 2.500 2.400 6.500 0 9M25.500 7.500c4.700 4.700 4.700 12.300 0 17"/>')
I['menu']=svg(f'<path d="M4.500 15 16 4.500 27.500 15"/><path d="M7.500 13.500V27h17V13.500L16 5.800z" fill="{W}"/><path d="M14.500 24.500V14l6 2.300-6 2.500" fill="{R}" stroke-width="2"/>')
O='#0c0b10'
I['copaN']=svg(f'<circle cx="16" cy="7.400" r="4.600" fill="{W}"/>'+hoy((14.4,6.2,.9),(17.6,5.8,.9))+f'<path d="M9.500 11.200H4.600c0 4.600 2 7 5.600 7.400M22.500 11.200h4.900c0 4.600-2 7-5.600 7.400" stroke="{Y}" stroke-width="2.500"/><path d="M8 10.200h16v4.300c0 5-3.200 8-8 8s-8-3-8-8z" fill="{Y}"/><path d="M12 13.500v2.600" stroke="{W}" stroke-width="2.200"/><path d="M16 22v4M11.500 28h9" stroke="{Y}" stroke-width="3.200"/>').replace(N,O)
I['comparteN']=svg(f'<path d="M30 2.500 2 13.200l9.800 4.300z" fill="{W}"/><path d="M30 2.500 12.600 18l10.400 7z" fill="{C}"/><path d="M12 18.300v8l4.600-5.300" fill="{L}"/><path d="M3.500 28h.01M7.700 23.800h.01" stroke="{R}" stroke-width="3.200"/>').replace(N,O)
if __name__=='__main__':
    import json;
    from playwright.sync_api import sync_playwright
    h='<body style="margin:0;background:#8fd8f5;font:700 13px sans-serif;color:#16324a"><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:14px;padding:16px">'+''.join(f'<div style="text-align:center"><div style="display:flex;align-items:center;justify-content:center;gap:12px;background:#fffdf6;border:3px solid #16324a;border-radius:16px;padding:10px"><span style="width:92px">{v}</span><span style="width:28px">{v}</span></div>{k}</div>' for k,v in I.items())+'</div>'
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1180,'height':600},device_scale_factor=1.4);g.set_content(h);g.screenshot(path='/tmp/ic1.png',full_page=True);b.close()
