import sys;sys.path.insert(0,'../g19')
from get import ortho,grid
import subprocess,os
E0,N0=437900,4809900
TILES=dict(P=(30,530,80,800),Q=(420,920,80,620),R=(350,870,120,840))
if __name__=='__main__':
  for t,(a,b,c,d) in TILES.items():
      f=f'p{t}.jpg'
      if not os.path.exists(f):ortho(f,E0+a,N0+c,E0+b,N0+d,4)
  u=f"https://servicios.idee.es/wcs-inspire/mdt?SERVICE=WCS&VERSION=2.0.1&REQUEST=GetCoverage&CoverageId=Elevacion25830_5&SUBSET=x({E0-200},{E0+1100})&SUBSET=y({N0-150},{N0+950})&FORMAT=application/asc"
  print(subprocess.run(['curl','-s','-m','180','-o','z.asc','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
