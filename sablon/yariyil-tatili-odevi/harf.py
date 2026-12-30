import base64
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('canli.py').read()
im=Image.open('/mnt/user-data/uploads/5b877a74-image.jpg').convert('RGB'); print(im.size)
import subprocess
X=[(4,406),(425,823),(841,1244)];Y=[(4,406),(425,828)]
N=['b','c','s','p','h','f']
for i,n in enumerate(N):
    x,y=X[i%3],Y[i//3]; p=im.crop((x[0],y[0],x[1],y[1])).resize((800,800),Image.LANCZOS); p.save(f'h-{n}.png')
    subprocess.run(f'convert h-{n}.png -modulate 100,112 -sigmoidal-contrast 1.6x55% -unsharp 0x1.2+0.6 -quality 92 h-{n}.jpg',shell=True,check=True)
css=open('/root/k/dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
u=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
T=[('b','b','Berber Bekir','#0a7486','#d5f3f8',['Bıyıklı berber Bekir,','Tarağı bana getir.','Bir bıyık, bir de bukle,','Bekle berber, beni bekle.']),
('c','c','Cici Civciv','#b85400','#ffe3bd',['Cici civciv cıvıl cıvıl,','Camın önü ışıl ışıl.','Cevizi gördü, coştu,',"Can'ın cebine koştu."]),
('s','ş','Şaşkın Şakir','#6a35b0','#e9dcfb',['Şaşkın Şakir şaştı,','Şapkası başını aştı.','Şemsiyeyi şapka sandı,','Şıp şıp yağmurda ıslandı.']),
('p','p','Pofuduk Pamuk','#1c7a3c','#d6f5d9',['Pofuduk kedi Pamuk,','Patisi yumuk yumuk.','Pat pat perdeye tırmandı,','Perdeyi peynir sandı.']),
('h','h','Haylaz Horoz','#8a6400','#fff0a3',['Haylaz horoz hopladı,','Hemen havuç topladı.','Havucun hepsi bitti,','Hop, hamağa gitti.']),
('f','f','Fındık Faresi Fikri','#c2185b','#ffd9e8',['Fındık faresi Fikri,','Fıstık yemekmiş fikri.','Fırına girdi fır fır,','Fıstık çıktı çıtır çıtır.'])]
k=''.join(f'''<div class="k" style="--c:{c};--k:{b}"><img src="{u('h-'+n+'.jpg')}"><div class="m"><h2>{t}</h2>{''.join(f'<p>{x}</p>' for x in l)}</div><div class="s"><b>{h}</b><div class="o"><i>1</i><i>2</i><i>3</i></div></div></div>''' for n,h,t,c,b,l in T)
st='''.alt{color:#fff;text-align:center;font-size:18px;line-height:1.2}
*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;background:#0b4fa0;padding:10mm 10mm 11mm;display:flex;flex-direction:column;gap:2.3mm;color:#14284a;overflow:hidden}
h1{text-align:center;color:#ffd21f;font-size:40px;font-weight:800;line-height:1}
.n{display:flex;justify-content:space-between;gap:3mm;color:#14284a}.n span{flex:1 1 0;background:#fff;border-radius:4mm;padding:1.6mm 3mm;font-size:18px;text-align:center;white-space:nowrap}.n b{color:#0b4fa0}
.k{flex:1;min-height:0;background:var(--k);border:1mm solid #fff;border-radius:5mm;display:flex;align-items:center;gap:5mm;padding:0 4mm 0 2mm}.k img{width:35mm;height:35mm;border-radius:4mm;flex:none;display:block}
.m{flex:1}h2{color:var(--c);font-size:19px;font-weight:800;line-height:1.2}.m p{font-size:21px;line-height:1.23;white-space:nowrap}
.s{flex:none;width:36mm;display:flex;flex-direction:column;align-items:center;gap:2.5mm}.s>b{font-size:50px;font-weight:700;line-height:1;color:#fff;background:var(--c);border-radius:4mm;width:19mm;height:19mm;display:flex;align-items:center;justify-content:center}.o{display:flex;gap:2.5mm}.o i{font-style:normal;width:9mm;height:9mm;border-radius:50%;background:#fff;border:.7mm solid var(--c);font-size:15px;display:flex;align-items:center;justify-content:center;color:var(--c)}
footer{display:flex;justify-content:space-between;color:#fff;font-size:13px}'''
h=f'''<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body><section class="a4"><h1>Harf Tekerlemeleri</h1><p class="alt">Her tekerlemeyi üç kez oku, okudukça daireyi boya.</p><div class="n"><span><b>1</b> Yavaş yavaş oku.</span><span><b>2</b> Biraz hızlan.</span><span><b>3</b> Takılmadan, hızlı oku.</span></div>{k}<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>27</b></footer></section></body></html>'''
open('harf.html','w').write(h)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/harf.html');g.wait_for_timeout(1000)
    print(g.evaluate("[...document.querySelectorAll('.k,.a4,.n')].map(e=>[e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth,e.clientHeight])"))
    g.locator('.a4').screenshot(path='son/harf-tekerlemeleri.png'); g.pdf(path='harf-tekerlemeleri.pdf',prefer_css_page_size=True,print_background=True)
