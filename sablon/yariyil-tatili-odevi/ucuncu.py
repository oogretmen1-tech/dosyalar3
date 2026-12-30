y=open('yarim.py').read()
src=open('gun.py').read().split("b=''.join(sayfa(")[0];exec(src)
exec(y[y.index("H=[("):y.index("def ust")]); exec(y[y.index("def ust"):y.index("def sayfa2")]); exec(y[y.index("q='data"):y.index("st+='''")].replace('<b>30</b>','<b>32</b>'))
M=[('Kardan Kale',['Bahçeye çok kar yağdı.','Elif ile Onat koştu.','Kocaman bir kale yaptılar.','Atkıyı tepesine bağladılar.']),
('Kutudan Kule',['Onat kutuları üst üste koydu.',"Kule Elif'in boyunu geçti.",'Kedi kuleye zıpladı.','Kutular yere yuvarlandı.']),
('Elektrik Kesildi',['Akşam elektrik kesildi.','Babası bir fener yaktı.','Elif duvara gölge yaptı.','Duvarda bir kuş uçtu.']),
('Kütüphane Günü',['Onat kütüphaneye gitti.','Raflar kitap doluydu.','Onat uzay kitabını seçti.','Dedesiyle birlikte okudu.']),
('Çantam Hazır',['Tatil bitti, okul yaklaştı.','Elif çantasını topladı.','Kedi çantanın içine girdi.','Elif ona çok güldü.'])]
R=['Acil durumda yardıma gelen bir aracı çiz, boya.','Aileni çiz, boya.','Ailenle yaptığın kahvaltıyı çiz, boya.','Evde yaptığın bir işi çiz, boya.','Yaşadığın yerde en sevdiğin yeri çiz, boya.']
ft=lambda n:f'<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{3*n+1}</b></footer>'
def kap(g,ic): return f'<section class="a4" style="--c:{g[4]};--k:{K[g[4]]}"><div class="p">{ic}{ft(g[0])}</div></section>'
def metin(i):
    g=G[2*i]; b,c=M[i]
    return kap(g,f'''{ust(g,b)}<div class="or"><img src="{u(f'y-o{i+1}.jpg')}"><ol>{''.join(f'<li><b>{n}</b>{x}</li>' for n,x in enumerate(c,1))}</ol></div>
<p class="y">Metni oku. Cümleleri alt alta yaz.</p><div class="dk">{''.join(f'<div><b>{n}</b>{sat()}</div>' for n in range(1,5))}</div>
<p class="y">Şimdi metni düz yazı olarak yaz.</p><p class="dz">{' '.join(c)}</p><div class="dk dd">{('<div>'+sat()+'</div>')*4}</div>''')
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
open('ucuncu.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{"".join(metin(i)+hb(i) for i in range(5))}{bel}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/ucuncu.html');g.wait_for_timeout(1500)
    print(g.evaluate("[...document.querySelectorAll('.p,.bl,.dy,.dy p,ol,li,.y')].filter(e=>e.scrollHeight-e.clientHeight>1||e.scrollWidth-e.clientWidth>1).map(e=>[e.className,e.textContent.slice(0,40),e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
    print(g.evaluate("[...document.querySelectorAll('.ciz')].map(e=>e.clientHeight/3.78)"))
    g.pdf(path='ucuncu.pdf',prefer_css_page_size=True,print_background=True)
