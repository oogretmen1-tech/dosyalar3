from pypdf import PdfReader as R,PdfWriter
from PIL import Image
import subprocess
from playwright.sync_api import sync_playwright
Image.open('/root/k/tatil-odevi-kapak-ayi.png').convert('RGB').save('kapak1.jpg',quality=93)
open('kp.html','w').write('<style>@page{size:A4;margin:0}*{margin:0}img{width:210mm;height:297mm;display:block}</style><img src="kapak1.jpg">')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.goto('file:///root/t/kp.html');g.wait_for_timeout(500);g.pdf(path='kp.pdf',prefer_css_page_size=True,print_background=True)
k,d,m,y,h,v=[R(f).pages for f in('kp.pdf','okuma-dikte.pdf','matematik.pdf','yarim.pdf','harf-tekerlemeleri.pdf','veli.pdf')]
print([len(x) for x in(k,d,m,y,h,v)])
s=[k[0]]
for i in range(5): s+=[d[2*i],m[2*i],d[2*i+1],m[2*i+1],y[i]]
s+=[h[0],v[0],v[1],y[5]]
w=PdfWriter(); [w.add_page(x) for x in s]; w.compress_identical_objects(); w.write('Yariyil-Tatili-Odevim.pdf'); print(len(s))
