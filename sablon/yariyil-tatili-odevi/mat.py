import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
css=open('/root/k/dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
I='/home/claude/dosyalar3/sablon/canli-set/im/'
def u(n):
    im=Image.open(('/root/t/' if n.endswith('_t') else I)+n+'.png').convert('RGBA'); im=im.crop(im.getbbox()); im.thumbnail((420,420),Image.LANCZOS); b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
st='''*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;background:var(--c);padding:7mm;color:#14284a;overflow:hidden}
.p{height:100%;background:#fff;border-radius:6mm;padding:5mm 7mm 6mm;display:flex;flex-direction:column;justify-content:space-between}
.ust{display:grid;grid-template-columns:1fr auto 1fr;align-items:center}.g{justify-self:start;background:var(--c);color:#fff;font-size:22px;border-radius:4mm;padding:1mm 5mm}h1{font-size:36px;font-weight:800;color:var(--c);line-height:1.1}.t{justify-self:end;font-size:16px}
.y{background:var(--c);color:#fff;border-radius:4mm;font-size:21px;padding:1.2mm 5mm}
.kt{border:.9mm solid var(--c);border-radius:3mm;background:#fff;display:flex;align-items:center;justify-content:center;font-size:36px}
.r7{display:grid;grid-template-columns:repeat(7,1fr);gap:2.5mm;background:var(--k);border-radius:5mm;padding:3mm}.r7 .kt{height:16mm}
.s{display:flex;align-items:center;justify-content:space-between;border-radius:5mm;padding:2mm 4mm;border:.8mm solid}.s .kt{width:27mm;height:22mm;border-width:1mm}
.n{display:grid;grid-template-columns:repeat(5,13.2mm) 3.5mm repeat(5,13.2mm);gap:1.6mm 0}.n img{width:12.2mm;height:12.6mm;object-fit:contain;justify-self:center}
.yol{position:relative;height:122mm;border-radius:5mm;background:#bfeaa0}.yol svg{position:absolute;inset:0;width:100%;height:100%}.yol b{position:absolute;width:22mm;height:22mm;margin:-11mm;border-radius:50%;background:#fff;border:1.2mm solid #14284a;display:flex;align-items:center;justify-content:center;font-size:37px;font-weight:400}.yol img{position:absolute;object-fit:contain}
.st{display:flex;align-items:center;gap:4mm;border-radius:5mm;padding:2.6mm 4mm}.st img{width:20mm;height:20mm;object-fit:contain}.st .kt{flex:1;height:20mm}
footer{display:flex;justify-content:space-between;font-size:13px}'''
def sayfa(no,bas,tarih,c,k,ic,sf): return f'<section class="a4" style="--c:{c};--k:{k}"><div class="p"><div class="ust"><b class="g">{no}. gün</b><h1>{bas}</h1><span class="t">{tarih}</span></div>{ic}<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{sf}</b></footer></div></section>'
kt=lambda x:f'<div class="kt">{x}</div>'
ver={0,1,4,7,10,12,15,18,20}
a='<p class="y">Eksik sayıları yaz.</p><div class="r7">'+''.join(kt(i if i in ver else '') for i in range(21))+'</div><p class="y">Say, sayısını kutuya yaz.</p>'
C=[('d_elma',12,'#ffe3e0','#d9381e'),('d_top',15,'#dcecff','#1f5fb0'),('d_muz',11,'#fff3bf','#b85400'),('d_cilek',18,'#d9f5d6','#1c7a3c'),('fl',20,'#ecdffc','#6a35b0')]
for n,s,b,r in C:
    src=u(n); h=''
    for i in range(s):
        kol=i%10; h+=f'<img src="{src}" style="grid-column:{kol+1+(kol>4)};grid-row:{i//10+1}">'
    a+=f'<div class="s" style="background:{b};border-color:{r}"><div class="n">{h}</div><div class="kt" style="border-color:{r}"></div></div>'
P=[];W,H=182,122
xs=[36,65.5,95,124.5,154];ys=[16,46,76,106]
for r in range(4):
    for x in (xs if r%2==0 else xs[::-1]): P.append((x,ys[r]))
d='M'+' '.join(f'{x},{y}' for x,y in P[:5])+f' C176,{ys[0]} 176,{ys[1]} {P[5][0]},{ys[1]} L'+' '.join(f'{x},{y}' for x,y in P[6:10])+f' C14,{ys[1]} 14,{ys[2]} {P[10][0]},{ys[2]} L'+' '.join(f'{x},{y}' for x,y in P[11:15])+f' C176,{ys[2]} 176,{ys[3]} {P[15][0]},{ys[3]} L'+' '.join(f'{x},{y}' for x,y in P[16:20])
goster={20,19,16,14,11,9,6,4,1}
yol=f'<div class="yol"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="none"><path d="{d}" fill="none" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#c98a3a" stroke-width="9" stroke-linejoin="round"/></svg>'
yol+=''.join(f'<b style="left:{x/W*100}%;top:{y/H*100}%">{20-i if 20-i in goster else ""}</b>' for i,(x,y) in enumerate(P))
yol+=f'<img src="{u("d_tavsan")}" style="left:1mm;top:3mm;width:23mm;height:26mm"><img src="{u("d_havuc_t")}" style="left:2mm;bottom:3mm;width:21mm;height:25mm"></div>'
b='<p class="y">Tavşan havuca gidiyor. 20\'den geriye say, boş yerleri yaz.</p>'+yol+'<p class="y">Geriye doğru say, eksik sayıları yaz.</p>'
for n,z,bg,r in [('d_ucurtma',[18,'','',15,''],'#ffe3e0','#d9381e'),('d_kopek',[14,'',12,'',''],'#fff3bf','#b85400'),('d_ucak',[11,'','','',7],'#dcecff','#1f5fb0'),('d_kedi',['',5,'',3,''],'#ecdffc','#6a35b0')]:
    b+=f'<div class="st" style="background:{bg};--c:{r}"><img src="{u(n)}">'+''.join(kt(x) for x in z)+'</div>'
import os
h=sayfa(1,'Say, Yaz','25 Ocak Pazartesi','#d9381e','#ffe9a8',a,3)+sayfa(2,"20'den Geriye",'26 Ocak Salı','#1c7a3c','#dff5c4',b,5)
open('mat.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{h}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/mat.html');g.wait_for_timeout(1000)
    print(g.evaluate("[...document.querySelectorAll('.p')].map(e=>[e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
    g.add_style_tag(content='.a4{margin-bottom:20px}')
    for i,e in enumerate(g.locator('.a4').all()): e.screenshot(path=f'son/matematik-{i+1:02d}-gun.png')
