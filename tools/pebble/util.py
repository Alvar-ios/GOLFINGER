import numpy as np,cv2
R=2;XX0,FF0=-100,-150;H,W=4100,5000
P=lambda p,R=R:np.round(np.array([[(a-XX0)*R-.5,(b-FF0)*R-.5] for a,b in p])*8).astype('int32')
def fill(ps,R=R):
    m=np.zeros((2050*R,2500*R),'uint8')
    for p in ps:cv2.fillPoly(m,[P(p,R)],255,cv2.LINE_AA,3)
    return m
