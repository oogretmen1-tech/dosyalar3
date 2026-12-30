import cv2,numpy as np
from PIL import Image
from scipy import ndimage as nd
S='/home/claude/dosyalar3/gorseller/dede-korkut/'
sr=cv2.dnn_superres.DnnSuperResImpl_create();sr.readModel('f4.pb');sr.setModel('fsrcnn',4)
def up(n):
    a=cv2.imread(S+n+'.jpg');b=sr.upsample(a);b=cv2.addWeighted(b,1.35,cv2.GaussianBlur(b,(0,0),2),-.35,0)
    return Image.fromarray(b[:,:,::-1])
def can(im,s=1.12,c=1.05):
    from PIL import ImageEnhance as E
    return E.Contrast(E.Color(im).enhance(s)).enhance(c)
for n in ['kapak-1-sinif-kopuz','kapak-2-sinif-bogac-han','kapak-3-sinif-tepegoz','kapak-4-sinif-deli-dumrul']:
    can(up(n)).resize((1728,2304),1).save('im/k%s.jpg'%n[6],quality=90)
for n in ['boyama-1-sinif-dede-korkut','boyama-2-sinif-bogac-han','boyama-3-sinif-tepegoz','boyama-4-sinif-oba']:
    b=up(n).convert('L');b=b.point(lambda v:255 if v>205 else (0 if v<60 else int((v-60)*255/145)));b.resize((1728,2304),1).save('im/b%s.png'%n[7],optimize=True)
def seffaf(im,ic=False):
    a=np.array(im.convert('RGB')).astype(int);w=a.min(2)>238;l,k=nd.label(w)
    edge=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0};m=~np.isin(l,list(edge))
    if ic:
        pass
    al=nd.gaussian_filter(nd.binary_erosion(m,iterations=2).astype(float),1.2)
    return np.dstack([a.astype('uint8'),(al*255).astype('uint8')]),m
def parca(n,grid,names,pre):
    im=can(up(n));A,m=seffaf(im);H,W=m.shape;r,c=grid
    m2=nd.binary_dilation(m[::4,::4],iterations=5);l,k=nd.label(m2);ob=nd.find_objects(l);cs=nd.sum(m2,l,range(1,k+1))
    cell={}
    for i,(o,s) in enumerate(zip(ob,cs)):
        if s<60: continue
        cy=(o[0].start+o[0].stop)/2*4/H*r;cx=(o[1].start+o[1].stop)/2*4/W*c
        cell.setdefault(int(cy)*c+int(cx),[]).append(o)
    for q,nm in enumerate(names):
        os_=cell[q];y0=min(o[0].start for o in os_)*4;y1=max(o[0].stop for o in os_)*4;x0=min(o[1].start for o in os_)*4;x1=max(o[1].stop for o in os_)*4
        Image.fromarray(A[y0:y1,x0:x1]).save(f'im/{pre}{nm}.png');print(nm,x1-x0,y1-y0,len(os_))
parca('kelime-resimleri-sayfasi',(2,3),['kopuz','otag','at','kazan','kaftan','kopru'],'r_')
parca('drama-kuklalari-sayfasi',(2,3),['dede','bogac','boga','tepegoz','dumrul','banu'],'p_')
parca('pano-kopuz',(1,1),['kopuz'],'pn_')
parca('pano-seritler',(4,1),['kirmizi','turkuaz','turuncu','mor'],'s_')
parca('pano-kilim-yuvarlaklar',(2,2),['1','2','3','4'],'m_')
z=can(up('pano-otag-zemin'));z.save('im/zemin.png');print(z.size)
