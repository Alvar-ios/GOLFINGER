"""121: la home, con los tamaños sacados de lo alta que es la pantalla: nada se pisa y nada se sale."""

import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cab import P
p=P();rep=p.rep
CSS='''<style id="p121">
#menu:has(#m1:not([hidden])){--xh:clamp(76px,16vh,132px);--rh:clamp(52px,9.6vh,78px);--ch:clamp(46px,7.6vh,58px);--jh:clamp(56px,11.4vh,92px);--mh:clamp(44px,7.6vh,58px);--gp:clamp(9px,1.75vh,15px)}
#m1.nav{gap:var(--gp)}
#m1 .fw,#m1:has(#xrc:not([hidden])) .fw{margin-top:0}
#m1 #bXr,#m1:has(#xrc:not([hidden])) #bXr{min-height:0;height:var(--xh)}#m1 #bXr .tx b{font-size:clamp(22px,calc(var(--xh)*.25),33px)}#m1 #bXr .tx{gap:clamp(4px,.8vh,7px)}
#m1 .imp,#m1 .shb:not(#bXrL){min-height:0;height:var(--rh)}#m1 .imp{padding:4px 8px}#m1 .imp b{font-size:clamp(22px,calc(var(--rh)*.385),30px)}#m1 .imp small{font-size:clamp(12px,calc(var(--rh)*.175),13.5px)}
#m1 .shb:not(#bXrL){flex-basis:clamp(52px,var(--rh),62px)}
#m1 #curW{gap:10px}#m1 #bCur,#m1 #bCurX{min-height:0;height:var(--ch)}#m1 #bCur{padding:4px 14px}#m1 #bCur .ctx{min-width:0}#m1 #bCur small{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#m1 #bCurX{display:grid;place-items:center;width:var(--ch);min-width:0;padding:0;text-align:center;line-height:1}
#m1 #bJug,#m1:has(#xrc:not([hidden])) #bJug{min-height:0!important;height:var(--jh)}#m1 #bJug b{font-size:clamp(30px,calc(var(--jh)*.48),44px)}#m1 #bJug small{font-size:clamp(12.5px,calc(var(--jh)*.17),15px)}
body.xm #m1 #bJug{margin-top:5px}
#m1 #m1x button{min-height:0;height:var(--mh);padding:3px 2px}
#mNow{line-height:1.2}
@media(min-height:521px),(orientation:portrait){
#menu:has(#m1:not([hidden])){grid-template:minmax(88px,1fr) auto/100%;gap:clamp(6px,1.4vh,14px);align-items:stretch;padding:calc(max(10px,env(safe-area-inset-top)) + 46px) 18px calc(12px + env(safe-area-inset-bottom))}
#menu:has(#m1:not([hidden])) #logo{grid-area:1/1;justify-self:stretch;place-content:center;min-height:0;container-type:size}
#menu:has(#m1:not([hidden])) #logo>#lg{margin:0;width:auto!important;height:min(22vh,57vw,292px);height:min(100cqh,57cqw,292px)}
#menu:has(#m1:not([hidden])) #m1{grid-area:2/1}
}
@media(max-height:500px) and (orientation:portrait){#menu:has(#m1:not([hidden])){overflow:hidden auto}}
@media(max-height:520px) and (orientation:landscape){
#menu:has(#m1:not([hidden])){--xh:21vh;--rh:15.5vh;--ch:12.5vh;--jh:16vh;--mh:12.5vh;--gp:2.6vh;grid-template:1fr/minmax(0,1fr) minmax(0,1.1fr);gap:18px;align-items:center;padding:10px max(14px,env(safe-area-inset-right)) 10px max(14px,env(safe-area-inset-left))}
#menu:has(#m1:not([hidden])) #m1{grid-area:1/2;width:100%;max-width:470px;padding:0}
#menu:has(#m1:not([hidden])) #logo{grid-area:1/1;padding-top:44px}#menu:has(#m1:not([hidden])) #logo>#lg{width:auto!important;height:min(58vh,230px)}
#menu:has(#m1:not([hidden])) #mNow{left:max(74px,calc(env(safe-area-inset-left) + 74px));transform:none;max-width:calc(50vw - 160px)}
#menu:has(#m1:not([hidden])) #meB{right:auto;left:calc(50% - 82px)}
#m1 #bXr .tx b{font-size:clamp(17px,6vh,23px)}#m1 #bXr .tx em{padding:3px 8px 4px;font-size:11.5px}#m1 .imp b{font-size:clamp(18px,6vh,23px)}#m1 #bJug b{font-size:clamp(24px,8vh,30px)}#m1 #bCur b{font-size:18px}#m1 #bCur small{font-size:12px}#m1 #m1x svg{width:17px;height:17px}#m1 #bXrL{width:36px;height:36px;bottom:auto;top:50%;margin-top:-18px}
}
@media(min-height:521px),(orientation:portrait){
#menu:has(#m4:not([hidden])){grid-template:minmax(70px,1fr) auto/100%;gap:8px;align-items:stretch;padding:calc(max(10px,env(safe-area-inset-top)) + 44px) 18px calc(10px + env(safe-area-inset-bottom));overflow:hidden auto}
#menu:has(#m4:not([hidden])) #logo{grid-area:1/1;justify-self:stretch;place-content:center;min-height:0;container-type:size}
#menu:has(#m4:not([hidden])) #logo>#lg{margin:0;width:auto!important;height:min(20vh,50vw,250px);height:min(100cqh,57cqw,250px)}
#menu:has(#m4:not([hidden])) #m4{grid-area:2/1;justify-self:center;gap:clamp(6px,1.2vh,10px)}
#m4 .crs .ci{aspect-ratio:auto!important;height:clamp(0px,calc(22vh - 82px),110px)}
}
@media(max-height:520px) and (orientation:portrait){#menu:has(#xrc:not([hidden])) #meB{right:max(10px,env(safe-area-inset-right));left:auto}}
</style>'''
rep('</style><!-- valderrama-2 --></body></html>','</style>'+CSS+'<!-- valderrama-2 --></body></html>')
p.fin(121)
