"""Musique originale : musique(sortie, cfg). 96 bpm, 1 mesure = 2,5 s. cfg = {"graine":1,"mesures":["calme","plein","tension",...],"sons":[["choc",1.75,-0.5],...]}
mesures : calme (peu de notes), plein (rythme complet), tension (sombre, vide), fin (dernière mesure).
sons : choc, souffle, clic, bulle, piece, descente, clavier, abonne. Le CTA ajoute ses sons tout seul."""
import numpy as np,wave
from scipy.signal import butter,sosfilt
def musique(sortie,cfg,D=30.0,cta=21.25):
    sr=48000;N=int(sr*D);L=np.zeros(N+sr*3);Rr=np.zeros(N+sr*3);rng=np.random.default_rng(cfg.get("graine",1))
    def add(x,t,g=1,pan=0):
        i=int(t*sr);n=min(len(x),len(L)-i)
        if n>0:L[i:i+n]+=x[:n]*g*np.cos((pan+1)*np.pi/4);Rr[i:i+n]+=x[:n]*g*np.sin((pan+1)*np.pi/4)
    f=lambda m:440*2**((m-69)/12)
    T=lambda d:np.arange(int(sr*d))/sr
    lp=lambda x,c,b='low':sosfilt(butter(2,c,b,fs=sr,output='sos'),x)
    timbre=int(rng.integers(0,3))
    def pluck(m,d=1.4,b=1):
        t=T(d);w=2*np.pi*f(m);h=[(2,.35,6,3.98,.22,16),(3,.28,8,5,.12,18),(2,.5,4.5,3,.18,9)][timbre]
        y=np.sin(w*t)*np.exp(-t*3.4)+h[1]*b*np.sin(h[0]*w*t)*np.exp(-t*h[2])+h[4]*b*np.sin(h[3]*w*t)*np.exp(-t*h[5]);return y*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.05)
    def pad(ms,d):
        t=T(d);y=sum(np.sin(2*np.pi*f(m)*t*(1+e)+m)+.3*np.sin(4*np.pi*f(m)*t*(1-e)) for m in ms for e in(-.0016,.0016));return lp(y,1500)*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.45)/len(ms)
    def bass(m,d):t=T(d);return (np.sin(2*np.pi*f(m)*t)+.25*np.sin(4*np.pi*f(m)*t))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.08)*np.exp(-t*.9)
    def kick():t=T(.35);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*11)
    def noise(d,c,k,b='high'):t=T(d);return lp(rng.normal(0,1,len(t)),c,b)*np.exp(-t*k)
    def clap():return sum(np.concatenate([np.zeros(int(o*sr)),noise(.2,[900,5200],26,'band')])[:int(.2*sr)] for o in(0,.011,.022))
    def souffle(d=.45):t=T(d);return lp(rng.normal(0,1,len(t)),[500,3800],'band')*np.sin(np.pi*t/d)**2
    b=.625;tr=int(rng.integers(-3,4))
    A={'I':([60,64,67,71],36),'vi':([57,60,64,67],33),'IV':([53,57,60,64],41),'V':([55,59,62,67],43),'ii':([50,57,60,65],38),'iii':([52,55,59,64],40)}
    plein=[['I','V','vi','IV'],['I','iii','IV','V'],['IV','V','iii','vi'],['vi','IV','I','V']][int(rng.integers(0,4))]
    motifs=[[0,2,1,3,2,1,3,2],[0,1,2,3,2,1,2,1],[3,1,2,0,2,1,3,1],[0,3,2,3,1,3,2,3]];mo=motifs[int(rng.integers(0,4))]
    M=cfg["mesures"];nb=int(round(D/2.5));M=(M+['plein']*nb)[:nb-1]+['fin'];k=0
    for i,h in enumerate(M):
        t0=i*2.5
        if h=='tension':c,r=A[('vi','ii')[i%2]]
        elif h=='fin' or i==0:c,r=A['I']
        else:c,r=A[plein[k%4]];k+=1
        c=[x+tr for x in c];r+=tr;add(pad(c,2.8 if i<nb-1 else 2.5),t0,.055 if h=='tension' else .08)
        pat={'tension':[0,None,2,None,1,None,None,None],'calme':[0,2,None,1,3,None,2,None],'plein':mo,'fin':[0,1,2,3,None,None,None,None]}[h]
        for q,n in enumerate(pat):
            if n is not None:add(pluck(c[n]+12,1.3,.5 if h=='tension' else 1),t0+q*b/2,.17 if q%2==0 else .12,(-.35,.35)[q%2])
        if h!='fin' and i>0:add(bass(r,1.2),t0,.2 if h=='tension' else .26)
        if h=='plein':
            add(bass(r+7,.7),t0+2.5*b,.18)
            for q in(0,2):add(kick(),t0+q*b,.46)
            for q in(1,3):add(clap(),t0+q*b,.14)
            for q in range(8):add(noise(.06,7500,70),t0+q*b/2,.04 if q%2 else .022,.2)
        if h=='fin':add(kick(),t0,.4)
    def son(n,t,p=0):
        if n=='choc':x=T(.28);add(np.sin(2*np.pi*(78*x+4*(1-np.exp(-x*40))))*np.exp(-x*16),t,.45,p)
        elif n=='souffle':add(souffle(),t,.11,p)
        elif n=='clic':add(noise(.03,1800,120),t,.12,p)
        elif n=='bulle':add(pluck(84+tr,.6),t,.08,p)
        elif n=='piece':[add(pluck(m+tr,.8),t+j*.04,.05,p) for j,m in enumerate((84,88,91))]
        elif n=='descente':[add(pluck(m+tr,.6,.5),t+j*.16,.12,p) for j,m in enumerate((67,63,60))]
        elif n=='clavier':[add(noise(.025,2600,160),t+j*.075,.07,rng.uniform(-.2,.2)) for j in range(12)]
        elif n=='abonne':[add(pluck(m+tr,.9),t+j*.045,.10,p) for j,m in enumerate((79,84,91))]
    for s in [['souffle',.7],*cfg.get("sons",[]),['souffle',cta+.05],['bulle',cta+1.1],['clic',cta+2.3],['abonne',cta+2.3],['clavier',cta+3.77]]:son(*s)
    x=np.stack([L,Rr],1);ir=T(1.5);w=np.stack([rng.normal(0,1,len(ir))*np.exp(-ir*4.2) for _ in(0,1)],1);n=2**21
    wet=np.stack([np.fft.irfft(np.fft.rfft(lp(x[:,c],4500),n)*np.fft.rfft(w[:,c],n),n)[:len(x)] for c in(0,1)],1);x=x+wet/np.abs(wet).max()*.16*np.abs(x).max()
    x=x[:N];z=int(.7*sr);x[-z:]*=np.linspace(1,0,z)[:,None]**1.5;x=np.tanh(x/np.abs(x).max()*1.5)/np.tanh(1.5)*.85
    o=wave.open(sortie,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(sr);o.writeframes((x*32767).astype('<i2').tobytes());o.close()
