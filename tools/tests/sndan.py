import numpy as np,json
m=json.load(open('/tmp/snd.json'));sr=48000
for i,(n,N,ms) in enumerate(m):
    x=np.fromfile(f'/tmp/snd_{i+1}.f32','<f4');k=min(len(x),4800);S=np.abs(np.fft.rfft(x[:k]*np.hanning(2*k)[k:],4800))**2;f=np.fft.rfftfreq(4800,1/sr);c=(S*f).sum()/S.sum()
    e=np.sqrt(np.convolve(x**2,np.ones(96)/96,'same'));pk=e.max();t20=np.where(e>pk*.1)[0][-1]/sr*1000;ip=np.abs(x).argmax()/sr*1000;rms=np.sqrt((x[:2400]**2).mean())
    b=[10*np.log10(S[(f>=a)&(f<z)].sum()/S.sum()+1e-9) for a,z in((60,250),(250,800),(800,2000),(2000,5000),(5000,12000))]
    print(f'{n:15s} pico {np.abs(x).max():.2f} en {ip:4.1f} ms  rms50 {rms:.3f} cae 20dB {t20:4.0f} ms  centro {c:5.0f} Hz  bandas {" ".join(f"{q:4.0f}" for q in b)} nan {np.isnan(x).any()} calc {ms:.1f}')
