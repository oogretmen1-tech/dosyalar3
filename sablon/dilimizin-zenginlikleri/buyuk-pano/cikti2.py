import subprocess,json,os,glob,sys,img2pdf,shutil
from PIL import Image
sys.path.insert(0,'/home/claude/dz')
from docx import Document
from docx.shared import Mm
from docx.enum.section import WD_ORIENT
C='/home/claude/dz/py/c/';O='/home/claude/dosyalar3/dilimizin-zenginlikleri/'
A=[('subat',['subat-damla','subat-soba']),('mart',['mart-agac','mart-gumruk']),('nisan',['nisan-harita','nisan-heybe']),('mayis',['mayis-kilim','mayis-gramofon']),('haziran',['haziran-sahne'])]
def docx(imgs,ks,f):
    d=Document()
    for i,(im,k) in enumerate(zip(imgs,ks)):
        s=d.sections[0] if i==0 else d.add_section();w,h=(210,297) if k=='P' else (297,210)
        s.orientation=WD_ORIENT.PORTRAIT if w<h else WD_ORIENT.LANDSCAPE;s.page_width=Mm(w);s.page_height=Mm(h)
        s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=s.header_distance=s.footer_distance=Mm(0)
        p=d.paragraphs[-1] if i==0 and d.paragraphs else d.add_paragraph();p.paragraph_format.space_after=0;p.paragraph_format.space_before=0;p.paragraph_format.line_spacing=1
        p.add_run().add_picture(im,width=Mm(w-.6),height=Mm(h-.9))
    d.core_properties.author='Dijital Öğretmen · Hasan Tutuş';d.save(f)
def pdf(imgs,ks,f,t):
    P=[]
    for k in('P','L'): pass
    m=lambda k:(img2pdf.mm_to_pt(210),img2pdf.mm_to_pt(297)) if k=='P' else (img2pdf.mm_to_pt(297),img2pdf.mm_to_pt(210))
    it=iter(ks)
    def lay(w,h,dpi): s=m(next(it));return (s[0],s[1],s[0],s[1])
    open(f,'wb').write(img2pdf.convert(imgs,layout_fun=lay,title=t,author='Dijital Öğretmen · Hasan Tutuş'))
if __name__=='__main__':
    top=0
    for ay,L in A:
        dr=f'{O}{ay}/pano/';os.makedirs(dr,exist_ok=True);al,ak=[],[]
        for n in L:
            J=json.load(open(C+n+'.json'));kk=n.split('-')[1];subprocess.run(f'rm -f /tmp/q-*;pdftoppm -r 300 -png {C}{n}.pdf /tmp/q',shell=True);F=sorted(glob.glob('/tmp/q-*.png'));assert len(F)==len(J)
            im,ks=[],[]
            for f,(i,ad,k) in zip(F,J):
                x=Image.open(f).convert('RGB').resize((1240,1754) if k=='P' else (1754,1240),1);p=f'{dr}{kk}-{i}.jpg';x.save(p,quality=71,optimize=True);x.thumbnail((360,360),1);x.save(p[:-4]+'-k.jpg',quality=66,optimize=True);im.append(p);ks.append(k)
            b=f'{O}pano/pano-dz-{ay}-{kk}-seti';pdf(im,ks,b+'.pdf',n);docx(im,ks,b+'.docx');al+=im;ak+=ks
            Image.open(f'{C}{n}.png').convert('RGB').resize((1600,1115),1).save(f'{dr}bitmis-{kk}.jpg',quality=84);print(n,len(im),round(os.path.getsize(b+'.pdf')/1e6,1),round(os.path.getsize(b+'.docx')/1e6,1))
        if len(L)>1: pdf(al,ak,f'{O}pano/pano-dz-{ay}-tum-set.pdf',ay);print(ay,'tüm',round(os.path.getsize(f'{O}pano/pano-dz-{ay}-tum-set.pdf')/1e6,1))
