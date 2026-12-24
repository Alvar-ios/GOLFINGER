import sys,os,subprocess;sys.path.insert(0,'../g19')
from get import ortho,grid
E0,N0=435500,4477200   # origen del Club de Campo Villa de Madrid (ETRS89 / UTM 30N)
# K: 1, 2, 7, 8 y 9 · L: 3 a 6 · M: 10, 11, 12, 16, 17 y 18 · N: 13, 14 y 15
TILES=dict(K=(200,985,880,1520),L=(120,780,1270,1790),M=(0,790,255,955),N=(560,1105,60,785))
MINE=dict(K=[1,2,7,8,9],L=[3,4,5,6],M=[10,11,12,16,17,18],N=[13,14,15])
MG=100
ORI=dict(K=(590,1200),L=(450,1530),M=(390,600),N=(835,420))
if __name__=='__main__':
  for t,(a,b,c,d) in TILES.items():
      if not os.path.exists(f'p{t}.jpg'):ortho(f'p{t}.jpg',E0+a,N0+c,E0+b,N0+d,4)
      w,h=(b-a+2*MG)*2,(d-c+2*MG)*2
      u=f"https://wms-mapa-lidar.idee.es/lidar?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=EL.GridCoverage&STYLES=&CRS=EPSG:25830&BBOX={E0+a-MG},{N0+c-MG},{E0+b+MG},{N0+d+MG}&WIDTH={w}&HEIGHT={h}&FORMAT=image/png"
      if not os.path.exists(f'l{t}.png'):print(t,subprocess.run(['curl','-s','-m','180','-o',f'l{t}.png','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
