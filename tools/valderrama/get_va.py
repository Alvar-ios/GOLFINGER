import sys,os,subprocess;sys.path.insert(0,'../g19')
from get import ortho,grid
E0,N0=290000,4018000   # origen de Valderrama (ETRS89 / UTM 30N)
TILES=dict(V=(-270,390,195,605),W=(210,890,-320,390),X=(590,1210,-200,420),Y=(780,1540,-70,375),Z=(1200,1800,-200,350))
MINE=dict(V=[3,4,5,6],W=[1,2,7,8,9],X=[10,17,18],Y=[11,16],Z=[12,13,14,15])
MG=100
if __name__=='__main__':
  for t,(a,b,c,d) in TILES.items():
      if not os.path.exists(f'p{t}.jpg'):ortho(f'p{t}.jpg',E0+a,N0+c,E0+b,N0+d,4)
      w,h=(b-a+2*MG)*2,(d-c+2*MG)*2
      u=f"https://wms-mapa-lidar.idee.es/lidar?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=EL.GridCoverage&STYLES=&CRS=EPSG:25830&BBOX={E0+a-MG},{N0+c-MG},{E0+b+MG},{N0+d+MG}&WIDTH={w}&HEIGHT={h}&FORMAT=image/png"
      print(t,subprocess.run(['curl','-s','-m','180','-o',f'l{t}.png','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
