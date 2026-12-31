import cv2,numpy as np,os
from PIL import Image,ImageEnhance as En
from scipy import ndimage as nd
ESIK=96000
G='/home/claude/dosyalar3/gorseller/';O='/home/claude/dz/py/im/'
sr=cv2.dnn_superres.DnnSuperResImpl_create();sr.readModel('/home/claude/dz/f4.pb');sr.setModel('fsrcnn',4)
def up(f,s=1.12):
    p=G+f;p=p+'.jpg' if os.path.exists(p+'.jpg') else p+'.png'
    b=sr.upsample(cv2.imread(p));b=cv2.addWeighted(b,1.35,cv2.GaussianBlur(b,(0,0),2),-.35,0)
    return En.Contrast(En.Color(Image.fromarray(b[:,:,::-1])).enhance(s)).enhance(1.05)
def kes(a,ic):  # dış beyazı sil; ic: içeride kalacak en büyük beyaz sayısı (None=hepsi kalır)
    w=a.min(2)>236;l,k=nd.label(w);kn=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0};m=~np.isin(l,list(kn))
    # en büyük nesne
    q,n=nd.label(m);
    if ic=='tek': pass
    if ic is not None and ic!='tek':
        s=nd.sum(w,l,range(1,k+1));ad=[i+1 for i in np.argsort(-s) if (i+1) not in kn and s[i]>(ESIK if ic==0 else 6000)];m&=~np.isin(l,ad[ic:])
    return m
def parca(f,grid,ad,ic=None,mx=2400):
    im=np.array(up(f));H,W=im.shape[:2];r,c=grid
    D=im.min(2)<236
    def sinir(p,n,U):  # parçalar arasındaki en boş çizgiden kes
        S=[0]
        for i in range(1,n):
            o=U*i//n;d=U//22;v=p[o-d:o+d];z=np.where(v<=v.min()+2)[0];S.append(o-d+int(np.median(z)))
        return S+[U]
    ys_=sinir(D.sum(1),r,H);xs_=sinir(D.sum(0),c,W)
    for q,nm in enumerate(ad):
        y,x=divmod(q,c);A=im[ys_[y]:ys_[y+1],xs_[x]:xs_[x+1]].copy();A[A.min(2)>232]=255
        if r*c>1:  # komşudan taşan kırıntıyı temizle
            m0=A.min(2)<236;m1=nd.binary_dilation(m0[::4,::4],iterations=6);l,n=nd.label(m1);s=nd.sum(m1,l,range(1,n+1));keep=np.zeros_like(m1)
            for i in range(n):
                if s[i]>s.max()*.012: keep|=l==i+1
            kk=np.kron(keep,np.ones((4,4),bool))[:A.shape[0],:A.shape[1]];kk=np.pad(kk,((0,A.shape[0]-kk.shape[0]),(0,A.shape[1]-kk.shape[1])));A[~kk]=255
        A=np.pad(A,((8,8),(8,8),(0,0)),constant_values=255)
        m=kes(A,ic);al=nd.gaussian_filter(nd.binary_erosion(m,iterations=2).astype(float),1.2);ys,xs=np.where(al>.3)
        R=Image.fromarray(np.dstack([A,(al*255).astype('uint8')])[ys.min():ys.max()+1,xs.min():xs.max()+1]);R.thumbnail((mx,mx),1);R.save(O+nm+'.webp',quality=92);print(nm,R.size,round(R.width/R.height,3))
def zemin(f,ad):
    im=up(f).resize((5740,4000),1);im.save(O+ad+'.jpg',quality=92)
    for i in range(16):
        y,x=divmod(i,4);im.crop((x*1435,y*1000,x*1435+1435,y*1000+1000)).save(f'{O}{ad}-{i+1}.jpg',quality=90)
    im.resize((2296,1600),1).save(O+ad+'-o.jpg',quality=88)
if __name__=='__main__':
    D,A,E,M,Y='deyimler-atasozleri/','mehmet-akif-turkce/','evliya-celebi/','misra-turku/','yil-sonu-soleni/'
    for f,a in((D+'pano-damla-zemin','zdamla'),(A+'pano-degerler-agaci','zagac'),(E+'pano-yol-haritasi','zharita'),(M+'pano-kilim','zkilim'),(Y+'pano-sahne','zsahne')): zemin(f,a);print(a)
    parca(D+'pano-damlalar',(1,4),['damla1','damla2','damla3','damla4']);parca(D+'pano-buhar-bulutlari',(2,2),['bulut1','bulut2','bulut3','bulut4'])
    parca(D+'pano-soba',(1,1),['soba'],0,4600);parca(D+'deyim-resimleri-sayfasi',(2,3),['dy1','dy2','dy3','dy4','dy5','dy6']);parca(D+'atasozu-resimleri-sayfasi',(2,3),['at1','at2','at3','at4','at5','at6'])
    parca(A+'pano-yapraklar',(2,2),['yap1','yap2','yap3','yap4']);parca(A+'pano-kelime-gumrugu',(1,1),['gumruk'],None,4600);parca(A+'pano-bavullar',(2,2),['bav1','bav2','bav3','bav4']);parca(A+'turkcesini-soyleyelim-sayfasi',(2,3),['tr1','tr2','tr3','tr4','tr5','tr6'])
    parca(E+'pano-kartpostallar',(2,2),['kart1','kart2','kart3','kart4']);parca(E+'pano-evliya-atli',(1,1),['evliya'],None,4600);parca(E+'pano-heybeler',(2,2),['hey1','hey2','hey3','hey4'],1);parca(E+'yurdumuzdan-yerler-sayfasi',(2,3),['yer1','yer2','yer3','yer4','yer5','yer6'])
    ESIK=9000
    parca(M+'pano-gramofon',(1,1),['gramofon'],0,4600);parca(M+'pano-plaklar',(2,2),['plak1','plak2','plak3','plak4']);parca(M+'pano-kilim-kareler',(1,4),['kare1','kare2','kare3','kare4'])
    parca(Y+'pano-madalyalar',(1,4),['mad1','mad2','mad3','mad4']);parca(Y+'pano-balonlar',(1,4),['bal1','bal2','bal3','bal4'])
