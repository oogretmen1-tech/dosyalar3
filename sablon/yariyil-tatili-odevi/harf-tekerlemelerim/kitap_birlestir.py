from pypdf import PdfReader as R,PdfWriter
from playwright.sync_api import sync_playwright
open('kpb.html','w').write('<style>@page{size:A4;margin:0}*{margin:0}img{width:210mm;height:297mm;display:block}</style><img src="kapak1b.jpg">')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.goto('file:///root/t/kpb.html');g.wait_for_timeout(500);g.pdf(path='kpb.pdf',prefer_css_page_size=True,print_background=True)
w=PdfWriter()
for f in('kpb.pdf','harf-tekerlemelerim-ic.pdf'):
    for x in R(f).pages: w.add_page(x)
w.compress_identical_objects(); w.write('Hasan-Ogretmenden-Harf-Tekerlemeleri.pdf'); print(len(w.pages))
