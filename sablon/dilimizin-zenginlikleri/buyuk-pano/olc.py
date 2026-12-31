# Baskı denetimi: PDF sayfalarını kesip birleştir, gerçek boyu ölç
import subprocess,glob,json,os,sys,numpy as np
from PIL import Image
os.chdir('/home/claude/dz/py/c');D=127;mm=D/25.4;kotu=[]
for n in sys.argv[1:] or [f[:-4] for f in sorted(glob.glob('*-*.pdf'))]:
    J=json.load(open(n+'.json'));subprocess.run(f'rm -f o-{n}-*;pdftoppm -r {D} -jpeg {n}.pdf o-{n}',shell=True);F=sorted(glob.glob(f'o-{n}-*.jpg'));ok=len(F)==len(J)
    K={j[0]:np.array(Image.open(f)).astype(int) for j,f in zip(J,F)}
    zem='zemin-1' in K;pre,c,r=('zemin',4,4) if zem else ('buyuk',2,3)
    T=[]
    for i in range(1,c*r+1):
        a=K[f'{pre}-{i}'];ok&=abs(a.shape[0]-1050)<3 and abs(a.shape[1]-1485)<3;T.append(a[27:1023,27:1458])
        if zem: ok&=bool(a[:20].min()>215 and a[-20:].min()>215 and a[:,:20].min()>215 and a[:,-20:].min()>215)  # beyaz pay
    B=np.vstack([np.hstack(T[y*c:(y+1)*c]) for y in range(r)]);Image.fromarray(B.astype('uint8')).resize((B.shape[1]//4,B.shape[0]//4)).save(f'bir-{n}.jpg')
    # ek yerlerinde kayma: ek boyunca fark, komşu sütun farkıyla aynı düzeyde mi
    ek=[]
    for x in range(1,c): 
        X=x*1431;d=lambda p:np.abs(B[:,p]-B[:,p-1]).mean();ek.append(round(d(X)/(np.median([d(X+k) for k in range(-12,13) if abs(k)>2])+.6),1))
    for y in range(1,r):
        Y=y*996;d=lambda p:np.abs(B[p]-B[p-1]).mean();ek.append(round(d(Y)/(np.median([d(Y+k) for k in range(-12,13) if abs(k)>2])+.6),1))
    b=[k for k in K if k.startswith('baslik')][0];m=K[b].min(2)<200;m[int(196*mm):]=0;xs=np.where(m.any(0))[0];bw=(xs[-1]-xs[0]+1)/mm
    print(n,'sayfa',len(F),'birleşik',round((B.shape[1]+4*c)/mm),'x',round((B.shape[0]+4*r)/mm),'mm · başlık',round(bw,1),'(277) · ek yeri',max(ek),'TAMAM' if ok and abs(bw-277)<1.5 else 'HATA')
