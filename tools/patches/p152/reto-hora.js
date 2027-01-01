let BFQ=0;const BF={ini:Date.parse('2027-01-01T20:30:00+01:00'),fin:Date.parse('2027-01-06T23:59:59+01:00'),ver:Date.parse('2027-01-08T00:00:00+01:00')},BF_SEED=20270106,BF_SI=true,
 bfOn=()=>BF_SI&&Date.now()>=BF.ini&&Date.now()<BF.fin,bfFin=()=>Date.now()>=BF.fin,bfV=()=>BF_SI&&Date.now()<BF.ver,bfT=()=>BF_SI&&CP.xm===2,rtT=()=>CP.xm===3;
