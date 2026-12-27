# Özgün, sözsüz neşeli fon müziği (telif yok): python3 muzik.py çıktı.wav süre [varyant]
import sys,numpy as np
from scipy.signal import lfilter,butter
from scipy.io import wavfile
out,dur,v=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 0
R=44100;rng=np.random.default_rng(7+v);N=int(R*(dur+2));L=np.zeros(N);Rr=np.zeros(N)
f=lambda m:440*2**((m-69)/12)
def pluck(m,d,b=.5):
    n0=int(R*d);p=R/f(m);k=int(p-.5);r=(k+.5)/p;n=int(n0*r)+4;x=np.zeros(n);e=rng.uniform(-1,1,k);e=lfilter([b],[1,-(1-b)],e);x[:k]=e-e.mean()
    a=np.zeros(k+2);a[0]=1;a[k]=-.4975;a[k+1]=-.4975
    y=lfilter([1],a,x);y=np.interp(np.arange(n0)*r,np.arange(n),y);n=n0;y/=abs(y).max()+1e-9;t=np.arange(n)/R
    return y*np.minimum(1,(d-t)/.05)
def bell(m,d):
    t=np.arange(int(R*d))/R;w=2*np.pi*f(m)*t
    return (np.sin(w)*np.exp(-4*t)+.35*np.sin(4*w)*np.exp(-9*t)+.12*np.sin(9.2*w)*np.exp(-22*t))*np.minimum(1,t/.002)*np.minimum(1,(d-t)/.05)
def kick():
    t=np.arange(int(R*.22))/R;return np.sin(2*np.pi*(55*t+45*(1-np.exp(-30*t))/30))*np.exp(-16*t)
def shake(d=.06):
    n=int(R*d);b,a=butter(2,6000/(R/2),'high');return lfilter(b,a,rng.normal(0,1,n))*np.exp(-np.arange(n)/R*60)
def snap():
    n=int(R*.12);b,a=butter(2,[1200/(R/2),3500/(R/2)],'band');return lfilter(b,a,rng.normal(0,1,n))*np.exp(-np.arange(n)/R*45)
def put(x,t,g,pan=0):
    i=int(t*R)
    if i>=N:return
    x=x[:N-i];L[i:i+len(x)]+=x*g*np.sqrt((1-pan)/2);Rr[i:i+len(x)]+=x*g*np.sqrt((1+pan)/2)
key=[0,2,-3][v%3];bpm=[116,122,110][v%3];b=60/bpm
ch=[[(48,[60,64,67,72]),(55,[59,62,67,71]),(57,[60,64,69,72]),(53,[60,65,69,72])],
    [(48,[60,64,67,72]),(57,[60,64,69,72]),(53,[60,65,69,72]),(55,[59,62,67,71])],
    [(53,[60,65,69,72]),(55,[59,62,67,71]),(52,[59,64,67,71]),(57,[60,64,69,72])]][v%3]
mel=[[(0,79),(1,76),(1.5,79),(2.5,84)],[(0,83),(1,79),(2,81),(2.5,79)],[(0,81),(1,84),(1.5,83),(2.5,81)],[(0,81),(.5,79),(1.5,77),(2.5,79)]]
if v%3==1: mel=[[(0,76),(.5,79),(1.5,84),(2.5,83)],[(0,81),(1,84),(2,81)],[(0,77),(.5,81),(1.5,84),(3,81)],[(0,83),(1,79),(2,83),(3,86)]]
if v%3==2: mel=[[(0,81),(1.5,84),(2.5,81)],[(0,79),(1,83),(2.5,86)],[(0,83),(1,79),(2,76)],[(0,76),(1,81),(2,84)]]
end=dur-1.1;bar=0
while bar*4*b<end:
    t0=bar*4*b;ba,cs=ch[bar%4]
    for q in (0,2):
        if t0+q*b<end: put(pluck(ba-12+key+(7 if q else 0),1.1,.25),t0+q*b,.55)
    for q,s in ((0,1),(1,.7),(1.5,.55),(2.5,.8),(3,.7),(3.5,.5)):
        if t0+q*b<end:
            for j,c in enumerate(cs if q in(0,1,2.5) else cs[::-1]): put(pluck(c+key,.9,.6),t0+q*b+j*.011,.17*s,-.3)
    for q,m in mel[bar%4]:
        if t0+q*b<end: put(bell(m+key,.9),t0+q*b,.20,.3)
    for q in range(8):
        if t0+q*b/2<end: put(shake(),t0+q*b/2,.035*(1.4 if q%2 else 1),.5)
    for q in (0,2):
        if t0+q*b<end: put(kick(),t0+q*b,.42)
    for q in (1,3):
        if t0+q*b<end: put(snap(),t0+q*b,.16,-.1)
    bar+=1
rt=int(end/b)*b  # son vuruşta bitiş akoru
for j,c in enumerate([48,60,64,67,72,79]): put(pluck(c+key,1.1,.5),rt+j*.02,.3)
put(bell(84+key,1.0),rt+.12,.2)
S=np.stack([L,Rr],1)
for d,g in((.031,.16),(.053,.12),(.083,.08)):
    k=int(d*R);S[k:]+=g*S[:-k,::-1]
n=int(dur*R);S=S[:n];S[-int(.25*R):]*=np.linspace(1,0,int(.25*R))[:,None]
S=np.tanh(S/abs(S).max()*1.5);S*=.8/abs(S).max()
wavfile.write(out,R,(S*32767).astype('int16'))
