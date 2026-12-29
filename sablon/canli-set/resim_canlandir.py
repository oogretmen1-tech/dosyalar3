import sys
from PIL import Image,ImageFilter
import numpy as np
def f(src,dst,box=None,vib=.75,con=.55,up=1.8):
    im=Image.open(src).convert('RGB')
    if box: im=im.crop(box)
    a=np.asarray(im).astype(np.float32)/255
    mx,mn=a.max(2),a.min(2);s=(mx-mn)/(mx+1e-4)
    skin=((a[...,0]>.75)&(a[...,0]>a[...,1])&(a[...,1]>a[...,2])&(s>.12)&(s<.5)).astype(np.float32)
    skin=np.asarray(Image.fromarray((skin*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255
    k=1+vib*(1-s*.55)*(1-.55*skin)
    g=(a@np.array([.3,.59,.11],np.float32))[...,None]
    b=np.clip(g+(a-g)*k[...,None],0,1)
    b=b*(1-con)+con*(b*b*(3-2*b));b=np.clip(b*1.04,0,1)
    o=Image.fromarray((b*255).astype('uint8'));o=o.resize((int(o.width*up),int(o.height*up)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2));o.save(dst,quality=91)
