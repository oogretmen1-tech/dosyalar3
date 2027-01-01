import cv2,numpy as np
from PIL import Image,ImageFilter
def f(src,dst,vib=.6,con=.35,w=1900,ten=.75):
    a=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255
    h,s,v=cv2.split(cv2.cvtColor(a,cv2.COLOR_RGB2HSV))
    m=((h>8)&(h<36)&(s>.13)&(s<.52)&(v>.7)).astype(np.float32);m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))),(0,0),4)
    kat=1+vib*(1-ten*m)*(1-.45*s)*np.clip(s/.07,0,1)      # griler gri kalır
    s2=np.clip(s*kat,0,.97)
    vv=v*(1-con)+con*(v*v*(3-2*v));vv=np.clip(vv*1.05,0,1);vv=vv*(1-.5*m)+np.clip(v*1.03,0,1)*.5*m
    o=cv2.cvtColor(cv2.merge([h,s2,vv]),cv2.COLOR_HSV2RGB)
    o=Image.fromarray((np.clip(o,0,1)*255).astype('uint8'));k=w/o.width
    if k>1:o=o.resize((w,round(o.height*k)),Image.LANCZOS)
    o.filter(ImageFilter.UnsharpMask(2,60,2)).save(dst,quality=92)
if __name__=='__main__':
    P={'kapak':(.75,.4),'bulutlar':(.75,.4),'un-bulutu':(.75,.4),'bebek-uyumadi':(.95,.4)}
    M=Image.new('RGB',(1640,1240))
    for i,(n,(v,c)) in enumerate(P.items()):
        f(f'ham/{n}.jpg',f'im/{n}.jpg',v,c);M.paste(Image.open(f'im/{n}.jpg').resize((816,612)),(i%2*824,i//2*620))
    M.save('canli.jpg')
    for n in ['metin-basket','bisiklet-baba','kayikta-balik-cizme','ham4']: f(f'ham/{n}.png',f'im/{n}.jpg',.6,.35,1300)
