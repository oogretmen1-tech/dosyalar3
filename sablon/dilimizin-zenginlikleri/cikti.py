import subprocess,json,os,glob,img2pdf
from PIL import Image
from docx import Document
from docx.shared import Mm
from docx.enum.section import WD_ORIENT
O='/home/claude/dz/cikti';os.makedirs(O,exist_ok=True)
def docx(imgs,ks,f):
    d=Document();
    for i,(im,k) in enumerate(zip(imgs,ks)):
        s=d.sections[0] if i==0 else d.add_section()
        w,h=(210,297) if k[-1]=='P' else (297,210)
        s.orientation=WD_ORIENT.PORTRAIT if w<h else WD_ORIENT.LANDSCAPE;s.page_width=Mm(w);s.page_height=Mm(h)
        s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=s.header_distance=s.footer_distance=Mm(0)
        p=d.paragraphs[-1] if i==0 and d.paragraphs else d.add_paragraph();p.paragraph_format.space_after=0;p.paragraph_format.space_before=0;p.paragraph_format.line_spacing=1
        p.add_run().add_picture(im,width=Mm(w-.6),height=Mm(h-.9))
    d.core_properties.author='Dijital Öğretmen · Hasan Tutuş';d.save(f)
def isle(pdf,dr,ids,ks,ad):
    os.makedirs(dr,exist_ok=True);tmp=f'/tmp/{ad}';os.makedirs(tmp,exist_ok=True);[os.remove(x) for x in glob.glob(tmp+'/*')]
    subprocess.run(['pdftoppm','-r','200','-jpeg','-jpegopt','quality=88',pdf,tmp+'/p'],stderr=subprocess.DEVNULL)
    L=sorted(glob.glob(tmp+'/*.jpg'));assert len(L)==len(ids)
    for f,i,k in zip(L,ids,ks):
        im=Image.open(f);W=(1240,1754) if k=='A4P' else (1754,1240);im.resize(W,1).save(f'{dr}/{i}.jpg',quality=84);t=im.copy();t.thumbnail((420,420),1);t.save(f'{dr}/{i}-k.jpg',quality=80)
    docx(L,ks,f'{O}/{ad}.docx');return L
for s in (1,2,3,4):
    ad=json.load(open(f'set{s}.json'));n=f'{s}-sinif-dilimizin-zenginlikleri-ocak';isle(f'set{s}.pdf',f'{O}/ocak/{s}-sinif',[f's-{i:02d}' for i in range(1,len(ad)+1)],['A4P']*len(ad),n);subprocess.run(['cp',f'set{s}.pdf',f'{O}/{n}.pdf'])
al=[];ak=[]
for q,n in ((1,'otag'),(2,'kopuz')):
    J=json.load(open(f'p{q}.json'));ks=['A4'+x[2] for x in J];L=isle(f'p{q}.pdf',f'{O}/ocak/pano',[x[0] for x in J],ks,f'pano-dz-ocak-{n}-seti');subprocess.run(['cp',f'p{q}.pdf',f'{O}/pano-dz-ocak-{n}-seti.pdf']);al+=L;ak+=ks
docx(al,ak,f'{O}/pano-dz-ocak-tum-set.docx');subprocess.run(['pdfunite','p1.pdf','p2.pdf',f'{O}/pano-dz-ocak-tum-set.pdf'],stderr=subprocess.DEVNULL)
for i in (1,2): Image.open(f'bitmis{i}.png').convert('RGB').resize((1800,round(1800*Image.open(f'bitmis{i}.png').height/Image.open(f'bitmis{i}.png').width)),1).save(f'{O}/ocak/pano/bitmis-{i}.jpg',quality=88)
