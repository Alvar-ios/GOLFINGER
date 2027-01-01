from pyproj import Transformer
T_=Transformer.from_crs(4326,32611,always_xy=True);TI=Transformer.from_crs(32611,4326,always_xy=True)
E0,N0=600800,5668700   # origen del campo (UTM 11N)
BX=(-500,3100,-300,2600)   # recuadro de las capas de trabajo
def xy(lo,la):
    e,n=T_.transform(lo,la);return e-E0,n-N0
if __name__=='__main__':
    for p in((-115.559,51.163),(-115.521,51.1795),(-115.5618,51.1645)):print(xy(*p))
# teselas: recuadro y hoyos de cada una (el id en el juego es N + letra)
TILES=dict(A=(-120,820,270,890),B=(610,1060,760,1375),C=(835,1475,1050,1705),D=(1180,2045,1350,1765),E=(1430,2140,1605,2190),F=(1960,2630,1650,2170),G=(1905,2585,905,1565),H=(2240,2600,1300,1825))
MINE=dict(A=[13,14,15,16],B=[12,17],C=[11,18],D=[1,2,10],E=[8,9],F=[7],G=[3,4,5],H=[6])
ORI={t:((a+b)//2,(c+d)//2) for t,(a,b,c,d) in TILES.items()}
