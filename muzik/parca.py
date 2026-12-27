# Telifsiz fon müzikleri, gerçek enstrüman sesleriyle.
# Kullanım: python3 parca.py PARÇA SÜRE çıktı.wav   (PARÇA: turk-marsi | daha-dun | neseye-ovgu | pop)
# Gerekli: apt install fluidsynth fluid-soundfont-gm ; pip install mido numpy
import sys,random,subprocess,mido
ad,sure,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
random.seed(5);T=480;ev=[]
def n(ch,p,b,d,v=90):
    v=max(1,min(127,int(v+random.randint(-4,4))));s=int(b*T)+(random.randint(0,5) if ch!=9 else 0)
    ev.append((s,1,mido.Message('note_on',channel=ch,note=p,velocity=v)));ev.append((int((b+d)*T),0,mido.Message('note_off',channel=ch,note=p)))
def prog(ch,p,vol=100,pan=64,rev=45):
    for m in (mido.Message('program_change',channel=ch,program=p),*[mido.Message('control_change',channel=ch,control=c,value=x) for c,x in((7,vol),(10,pan),(91,rev))]): ev.append((0,-1,m))
K,S,C,H,O,SH,TB=36,40,39,42,46,70,54
def cym(b,v=80): n(9,49,b,2,v)
if ad=='turk-marsi':
    prog(0,0,112,60);prog(1,0,84,50);prog(2,45,90,80);prog(3,9,70,90)
    B4=71;top=33
    def gec(o):
        m=[(-1,[71,69,68,69]),(1,[74,72,71,72]),(3,[77,76,75,76]),(4,[83,81,80,81]),(5,[83,81,80,81])]
        for b,x in m:
            for i,p in enumerate(x): n(0,p,o+b+i*.25,.24,92);
        n(0,72,o,.45,100);n(0,76,o+2,.45,102)
        n(0,84,o+6,.9,108);n(0,81,o+7,.45,94);n(0,84,o+7.5,.45,98)
        for k in range(2):
            for i,p in enumerate([83,81,79,81]): n(0,p,o+8+2*k+i*.5,.42,98)
        for i,p in enumerate([83,81,79,78]): n(0,p,o+12+i*.5,.42,98)
        n(0,76,o+14,.8,104);n(3,88,o+14,.8,80)
        lh=[(45,(60,64))]*4+[(40,(59,64))]*3+[(40,(59,64))]
        for br in range(8):
            r,(a,c)=lh[br]
            if br==7: n(1,40,o+14,.8,90);n(2,52,o+14,.8,84);continue
            n(1,r,o+br*2,.45,88);n(2,r,o+br*2,.4,90)
            for q in ((1,2,3) if br not in(2,) else (1,3)): n(1,a,o+br*2+q*.5,.35,66);n(1,c,o+br*2+q*.5,.35,66)
            if br==2: n(1,r,o+br*2+1,.45,84)
    for ps in range(2):
        gec(1+16*ps)
        if 1:
            for b in range(15):
                x=1+16*ps+b;n(9,K if b%2==0 else S,x,.2,(84 if b%2==0 else 58)+(8*ps));n(9,TB,x+.5,.1,46+12*ps)
    top=1+16+14;son=[(0,[57,64,69,72,76,81]),(1,[45,52,57]),(2,[45,57])];ek=1.0
    beats=top+.0
elif ad=='daha-dun':
    prog(0,9,118,70);prog(1,24,100,40);prog(2,32,100,64);prog(3,45,86,90);prog(4,73,92,55)
    A=[60,60,67,67,69,69,67,None,65,65,64,64,62,62,60,None];Bm=[67,67,65,65,64,64,62,None]*2
    ak=lambda s:s
    hA=['C','C','F','C','F','C','G','C'];hB=['C','F','C','G']*2
    har={'C':(48,(60,64,67)),'F':(41,(60,65,69)),'G':(43,(59,62,67))}
    seq=[(A,hA)]+([(Bm,hB)] if sure>11 else [])+[(A,hA)]
    x=0
    for si,(mel,h) in enumerate(seq):
        for i,p in enumerate(mel):
            if p is None: continue
            uz=.95 if mel[(i+1)%16] is None else .45
            n(0,p+24,x+i*.5,uz,96);n(4,p+12,x+i*.5,uz,72 if si!=1 else 92)
            if si==len(seq)-1: n(3,p+16 if (p%12) in(0,5,7) else p+15,x+i*.5,.3,60)
        for i,c in enumerate(h):
            r,ch=har[c];n(2,r,x+i,.45,92);n(2,r+7 if c!='F' else r+7,x+i+.5,.3,64)
            for p in ch:
                n(1,p,x+i+.5,.22,84)
                if i%2: n(1,p,x+i+.75,.18,62)
        for b in range(8):
            n(9,K,x+b,.2,86 if b%2==0 else 60)
            if b%2: n(9,C,x+b,.2,74)
            for q in range(4): n(9,SH,x+b+q*.25,.1,60 if q==2 else 38)
        x+=8
    beats=x-.0;son=[(0,[48,60,64,67,72,84])];top=x
elif ad=='neseye-ovgu':
    prog(0,0,112,60);prog(1,48,78,64,70);prog(2,33,104,64);prog(3,9,90,92);prog(4,61,74,40)
    f1=[(64,1),(64,1),(65,1),(67,1),(67,1),(65,1),(64,1),(62,1),(60,1),(60,1),(62,1),(64,1)]
    a=f1+[(64,1.5),(62,.5),(62,2)];b=f1+[(62,1.5),(60,.5),(60,2)]
    h=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(43,(59,62,67))];h2=h[:2]+[(41,(60,65,69)),(48,(60,64,67))]
    nf=2 if sure>11 else 1;x=0
    for k,(m,hh) in enumerate([(a,h),(b,h2)] if nf==2 else [(b,h2)]):
        t=x
        for p,d in m:
            n(0,p+12,t,d*.9,100);n(3,p+24,t,d*.9,84)
            if k or nf==1: n(4,p,t,d*.85,78)
            t+=d
        for i,(r,c) in enumerate(hh):
            for p in c:
                n(1,p,x+i*4,3.9,70)
                for q in (0,1.5,2.5): n(0,p,x+i*4+q,.4,70)
            if i==3 and k==len(hh)*0+nf-1: pass
            for q in (0,.75,1.5,2,2.75,3.5): n(2,r-12 if r>45 else r,x+i*4+q,.4,92)
        for q in range(16):
            n(9,K,x+q,.2,100);n(9,O,x+q+.5,.2,58)
            if q%2: n(9,C,x+q,.2,88);n(9,S,x+q,.2,66)
            n(9,H,x+q+.25,.1,36);n(9,H,x+q+.75,.1,36)
        cym(x,70);x+=16
    top=x;son=[(0,[36,48,60,64,67,72,84])]
else:
    prog(0,4,100,50);prog(1,38,104,64,20);prog(2,81,64,74,60);prog(3,89,64,64,80);prog(4,11,96,88);prog(5,28,78,36)
    bars=max(4,round((sure-1.2)*122/60/4));pr=[(41,(60,65,69,72)),(43,(59,62,67,74)),(45,(60,64,69,72)),(48,(60,64,67,76))]
    hook=[[(0,81),(.5,81),(1,79),(1.5,77),(2.5,76),(3,77)],[(0,79),(.75,79),(1.5,74),(2.5,79),(3,81)],[(0,84),(.5,84),(1,83),(1.5,81),(2.5,79),(3,81)],[(0,79),(1,76),(1.5,79),(2,84)]]
    for i in range(bars):
        x=i*4;r,c=pr[(i+(4-bars%4)%4)%4];hk=hook[(i+(4-bars%4)%4)%4]
        for p in c:
            n(3,p,x,3.9,64)
            for q in (0,.75,1.5,2.5,3.25): n(0,p,x+q,.4,80)
            for q in (.5,1.5,2.5,3.5): n(5,p,x+q,.14,56)
        for q in (0,.75,1.5,2.5,3,3.5): n(1,r-12,x+q,.35,94)
        for q,p in hk: n(4,p,x+q,.45,92);(i>=2) and n(2,p,x+q,.4,64)
        for q in range(4):
            n(9,K,x+q,.2,104)
            if q%2: n(9,C,x+q,.2,92);n(9,S,x+q,.2,70)
            n(9,O,x+q+.5,.2,56);n(9,H,x+q+.25,.1,40);n(9,H,x+q+.75,.1,40)
        if i%4==0: cym(x,72)
    top=bars*4;son=[(0,[29,41,53,60,65,69,77])]
kuy=1.1;last=0
for d,ps in son:
    for p in ps:
        n(0,p,top+d*(.5 if ad!='turk-marsi' else 0.5),1.6,96)
        last=max(last,d*.5)
n(9,K,top,.3,100);cym(top,64)
bpm=(top+last)*60/(sure-kuy);print(ad,'tempo',round(bpm))
mf=mido.MidiFile(ticks_per_beat=T);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
son_t=0
for t,_,m in sorted(ev,key=lambda e:(e[0],e[1])): t=max(0,t);tr.append(m.copy(time=t-son_t));son_t=t
mf.save('/tmp/p.mid')
subprocess.run(['fluidsynth','-ni','-g','0.7','-r','44100','-F','/tmp/p.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','/tmp/p.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/p.wav','-af',f'loudnorm=I=-15:TP=-1.5:LRA=9,apad,atrim=0:{sure},afade=t=out:st={sure-.35}:d=0.35','-ar','44100',out],check=True)
