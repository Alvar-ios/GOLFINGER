from p3v import *
import subprocess
from PIL import ImageDraw
subprocess.run(['python3','p3c.py','shots/_card.jpg',"1:0,70,16>0,140,2;17:-6,60,14>2,120,0;3:4,150,16>-40,262,8;14:10,95,10>1,160,1;12:-30,60,9>-14,125,1;18:0,-6,3>0,400,-250",'x'],check=True,stdout=subprocess.DEVNULL)
s=Image.open('shots/_card.jpg');print(s.size)
V=[s.crop((844*(i%3),480*(i//3),844*(i%3)+844,480*(i//3)+480)) for i in range(6)]
W,H=800,444;S=2;o=Image.new('RGB',(W*S,H*S));d=ImageDraw.Draw(o)
ord_=[(2,.53),(0,.5),(1,.52)];n=3;inc=70
for i,(k,cx) in enumerate(ord_):
    im=V[k].resize((int(844*H*S/480),H*S),Image.LANCZOS);x0=i*W/n;xc=(x0+W/n/2)*S;px=int(xc-cx*im.width)
    m=Image.new('L',o.size,0);a=x0-(0 if i==0 else 0);L=lambda x,t:(x+(inc/2 if t else -inc/2))
    l0,l1=(-200,-200) if i==0 else (L(x0,1),L(x0,0));r0,r1=(W+200,W+200) if i==n-1 else (L(x0+W/n,1),L(x0+W/n,0))
    ImageDraw.Draw(m).polygon([(l0*S,0),(r0*S,0),(r1*S,H*S),(l1*S,H*S)],fill=255)
    lay=Image.new('RGB',o.size,(120,190,240));lay.paste(im,(px,0));o.paste(lay,(0,0),m)
for i in (1,2):
    x=i*W/n;d.line([((x+inc/2)*S,-4),((x-inc/2)*S,H*S+4)],fill=(255,253,244),width=9*S)
o.resize((W,H),Image.LANCZOS).save('/home/claude/golfinger/campos/pares3.jpg',quality=86)
hoja([o.resize((W,H)),s.resize((1266,480))],'shots/card.jpg',1) if 0 else None
z=Image.new('RGB',(1266,940));z.paste(s.resize((1266,480)),(0,0));z.paste(o.resize((W,H)),(0,490));z.save('shots/card.jpg')
