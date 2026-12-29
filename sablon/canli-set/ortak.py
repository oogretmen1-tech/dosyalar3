import base64,re
from playwright.sync_api import sync_playwright
def u(f): return "data:image/%s;base64,"%f.split('.')[-1].replace('jpg','jpeg')+base64.b64encode(open('im/'+f,'rb').read()).decode()
fnt=open('im/meb-okul-yazisi.css').read()
def sat(h=15,w='100%'):
    return f'<svg class="sat" style="height:{h}mm;width:{w}" viewBox="0 0 100 100" preserveAspectRatio="none"><rect x="0" y="50" width="100" height="47" fill="#dff0fb"/>'+''.join(f'<line x1="0" x2="100" y1="{y}" y2="{y}" stroke="{c}" stroke-width="1.4" vector-effect="non-scaling-stroke"/>' for y,c in((3,'#2b6cb0'),(50,'#d64545'),(97,'#2b6cb0')))+'</svg>'
sf=0
def sayfa(gun,ders,bas,tarih,ic,renk):
    global sf; sf+=1
    return f'''<section class="a4" style="--d:{renk}"><header><b class="gun">{gun}</b><div><small>{ders}</small><h1>{bas}</h1></div><span>{tarih}</span></header>{ic}<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{sf}</b></footer></section>'''
def dikte(img,cls):
    return f'''<div class="ust"><img class="{cls}" src="{u(img)}"><div class="yon"><p><b>1.</b> Cümleyi dinle.</p><p><b>2.</b> Satıra yaz.</p><p><b>3.</b> Resimde eksik olanı bul, çiz.</p></div></div><div class="dk">'''+''.join(f'<div><b class="no">{i}</b>{sat(16)}</div>' for i in range(1,6))+'</div>'
