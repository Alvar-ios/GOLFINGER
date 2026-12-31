from ele2 import ls,g
import sys
W={'tur':'NS10','tro':'NS32','sta':'NO41','nbe':'NT58'}
S=set()
for p in('phase-1','phase-2','phase-3','phase-4','phase-5','national-lidar-programme'):
    for d in('dtm',):
        a=ls(f'lidar/{p}/{d}/27700/gridded/',None)
        for k,w in W.items():
            q=[x.split('/')[-1] for x in a if w in x.split('/')[-1].upper()[:6]]
            if q:print(p,k,len(q),q[:6])
        print(p,len(a),a[:1])
c=ls('lidar/coastal/coastal-2025-2026/',None);print('coastal',len(c),c[:3]);[print(k,[x for x in c if w in x.upper()][:8]) for k,w in W.items()]
