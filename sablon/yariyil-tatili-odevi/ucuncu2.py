import os
y=open('yarim.py').read()
src=open('gun.py').read().split("b=''.join(sayfa(")[0];exec(src)
exec(y[y.index("H=[("):y.index("def ust")]); exec(y[y.index("def ust"):y.index("def sayfa2")]); exec(y[y.index("q='data"):y.index("st+='''")].replace('<b>30</b>','<b>44</b>'))
M=[('Kardan Kale',['Bahçeye çok kar yağdı.','Elif ile Onat koştu.','Kocaman bir kale yaptılar.','Atkıyı tepesine bağladılar.']),
('Kutudan Kule',['Onat kutuları üst üste koydu.',"Kule Elif'in boyunu geçti.",'Kedi kuleye zıpladı.','Kutular yere yuvarlandı.']),
('Elektrik Kesildi',['Akşam elektrik kesildi.','Babası bir fener yaktı.','Elif duvara gölge yaptı.','Duvarda bir kuş uçtu.']),
('Kütüphane Günü',['Onat kütüphaneye gitti.','Raflar kitap doluydu.','Onat uzay kitabını seçti.','Dedesiyle birlikte okudu.']),
('Çantam Hazır',['Tatil bitti, okul yaklaştı.','Elif çantasını topladı.','Kedi çantanın içine girdi.','Elif ona çok güldü.'])]
R=['Acil durumda yardıma gelen bir aracı çiz, boya.','Aileni çiz, boya.','Ailenle yaptığın kahvaltıyı çiz, boya.','Evde yaptığın bir işi çiz, boya.','Yaşadığın yerde en sevdiğin yeri çiz, boya.']
ft=lambda n:f'<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{4*n+1+(n>5)}</b></footer>'
def kap(g,ic): return f'<section class="a4" style="--c:{g[4]};--k:{K[g[4]]}"><div class="p">{ic}{ft(g[0])}</div></section>'
from metinler import T
def okuma(n):
    g=G[n]; bas,im,mt,so=T[n]; f=f'y-{im}.jpg'
    r=f'<img src="{u(f)}">' if os.path.exists(f) else '<span class="bek">Resim gelecek</span>'
    return f'''<section class="a4 oku" style="--c:{g[4]};--k:{K[g[4]]}"><div class="p">{ust(g,bas)}<div class="mt">{r}<p>{mt}</p></div>
<div class="ok"><b>Oku, boya.</b>{''.join(f'<span><i></i>{x}</span>' for x in('1. okuma','2. okuma','3. okuma'))}</div><p class="y">Soruları cevapla.</p>
{''.join(f'<div class="so"><p><b>{i}</b>{x}</p>{sat()}</div>' for i,x in enumerate(so,1))}{ft2(4*n+2+(n>4))}</div></section>'''
ft2=lambda n:f'<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{n}</b></footer>'
B=[[('o1','Onat kırmızı atkıyı kuleye bağladı.'),('o2','Elif boş kutuları odaya topladı.'),('b1','Küçük serçe yem evine kondu.')],[('b2','Nine fırında sıcak kurabiye pişirdi.'),('b3','Yavru köpek sarı eldivene sarıldı.'),('b4','Onat buğulu cama gemi çizdi.')]]
def baklava(h):
    r=''
    for (im,c),(a,z) in zip(B[h],[('#d9381e','#ffe9a8'),('#1f5fb0','#cfe8ff'),('#1c7a3c','#dff5c4')]):
        w=c.split(); L=[' '.join(w[:k]) for k in (1,2,3,4,5,4,3,2,1)]
        r+=f'<div class="bk" style="--c:{a};--k:{z}"><img src="{u(f"y-{im}.jpg")}"><div class="bl9">'+''.join(f'<p class="{"tam" if j==4 else ""}">{x}</p>' for j,x in enumerate(L))+'</div><div class="uc">'+''.join(f'<i>{q}</i>' for q in (1,2,3))+'</div></div>'
    c=['#6a35b0','#c2185b'][h]
    return f'<section class="a4" style="--c:{c};--k:#fff"><div class="p"><div class="ust"><b class="g">{h+1}. hafta</b><h1>Okuma Baklavası</h1><span class="t">Türkçe</span></div><p class="y">Yukarıdan aşağıya üç kez oku, okudukça daireyi boya.</p>{r}{ft2(22 if h==0 else 43)}</div></section>'
def metin(i):
    g=G[2*i]; b,c=M[i]
    return kap(g,f'''{ust(g,'Metin Yazma')}<p class="y">Okuduğun metnin kısa hâli. Cümleyi oku, altına yaz.</p><div class="al4">{''.join(f'<div class="so"><p><b>{n}</b>{x}</p>{sat()}</div>' for n,x in enumerate(c,1))}</div>
<p class="y">Şimdi cümleleri yan yana, düz yazı olarak yaz.</p><p class="dz">{' '.join(c)}</p><div class="dk dd">{('<div>'+sat()+'</div>')*4}</div>''')
def hb(i):
    g=G[2*i+1]; b,c,e=H[i]
    return kap(g,f'''{ust(g,b)}<p class="y">Resme bak, oku. Cümle doğruysa daireyi boya.</p><div class="or hb"><img src="{u(f'y-a{i+1}.jpg')}"><div class="dy">{''.join(f'<p><i></i>{x}</p>' for x in c)}</div></div>
<p class="y">{e}</p><div class="dk dd">{('<div>'+sat()+'</div>')*2}</div><p class="y">{R[i]}</p><div class="ciz"></div>''')
st+='''.p{padding:4.5mm 7mm 4mm}.y{background:var(--c);color:#fff;border-radius:4mm;font-size:21px;padding:1mm 5mm}
.or{display:flex;gap:5mm;align-items:stretch}.or img{width:62mm;height:61.4mm;border-radius:5mm;border:1mm solid var(--c);flex:none;display:block}
ol{list-style:none;flex:1;min-width:0;background:var(--k);border-radius:5mm;padding:3mm 5mm;display:flex;flex-direction:column;justify-content:space-evenly}li{font-size:24.5px;white-space:nowrap;display:flex;align-items:center;gap:3mm}li b,.dk b{background:var(--c);color:#fff}li b{width:7.5mm;height:7.5mm;border-radius:2.5mm;font-size:18px;display:flex;align-items:center;justify-content:center;flex:none}
.dk{gap:3mm}.sat{height:14.6mm}.dz{font-size:22px;line-height:1.35;background:var(--k);border-radius:4mm;padding:1.5mm 5mm}
.hb img{width:80mm;height:79.2mm}.dy{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:space-between}.dy p{flex:1;margin:1.5mm 0;display:flex;align-items:center;gap:3mm;font-size:21px;line-height:1.25;background:var(--k);border-radius:4mm;padding:1mm 3.5mm}.dy p:first-child{margin-top:0}.dy p:last-child{margin-bottom:0}.dy i{width:9mm;height:9mm;border-radius:50%;border:.7mm solid #14284a;background:#fff;flex:none}
.ciz{flex:1;border:1mm solid var(--c);border-radius:5mm;margin-bottom:3mm}.a4:has(.ciz) .p{gap:3mm}
'''+y[y.index(".bl{flex:1"):y.index("open('yarim.html'")].rsplit("'''",1)[0]
st+='''.bk{background:var(--k);border-radius:6mm;display:flex;align-items:center;padding:2.5mm 4mm;gap:4mm;height:78mm}.bk img{width:56mm;height:55.4mm;border-radius:5mm;border:1mm solid var(--c);flex:none}.bl9{flex:1;text-align:center;font-size:21px;line-height:1.32}.bl9 p{white-space:nowrap}.bl9 .tam{color:var(--c);font-weight:700}.uc{display:flex;flex-direction:column;gap:4mm;flex:none}.uc i{font-style:normal;width:10mm;height:10mm;border-radius:50%;border:.7mm solid var(--c);background:#fff;color:var(--c);font-size:16px;display:flex;align-items:center;justify-content:center}
.mt{background:var(--k);border-radius:5mm;padding:3mm 5mm 3mm;font-size:20.5px;line-height:1.46}.mt img,.bek{float:right;width:64mm;height:63.4mm;border-radius:5mm;border:1mm solid var(--c);margin:0 0 2mm 4mm;display:flex;align-items:center;justify-content:center;background:#fff;color:var(--c)}.mt::after{content:"";display:block;clear:both}
.so p{font-size:21px;display:flex;align-items:center;gap:3mm;margin-bottom:.8mm;line-height:1.2}.so p b{background:var(--c);color:#fff;border-radius:2.5mm;width:7mm;height:7mm;font-size:17px;display:flex;align-items:center;justify-content:center;flex:none}.so .sat{width:100%;height:14.4mm}.al4{display:flex;flex-direction:column;gap:2.4mm}.al4 .so p{font-size:25px}.ok{font-size:18px}.ok i{width:7.5mm;height:7.5mm}'''
open('ucuncu.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{"".join(map(okuma,range(10)))+"".join(metin(i)+hb(i) for i in range(5))}{baklava(0)}{baklava(1)}{bel}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/ucuncu.html');g.wait_for_timeout(1500)
    print(g.evaluate("[...document.querySelectorAll('.p,.bl,.bl9,.bk,.mt,.dy,.dy p,ol,li,.y')].filter(e=>e.scrollHeight-e.clientHeight>1||e.scrollWidth-e.clientWidth>1).map(e=>[e.className,e.textContent.slice(0,40),e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
    print(g.evaluate("[...document.querySelectorAll('.ciz')].map(e=>e.clientHeight/3.78)"))
    print(g.evaluate("[...document.querySelectorAll('.oku .p')].map(p=>Math.round((p.clientHeight-[...p.children].reduce((a,e)=>a+e.offsetHeight,0))/3.78))"))
    g.pdf(path='ucuncu.pdf',prefer_css_page_size=True,print_background=True)
