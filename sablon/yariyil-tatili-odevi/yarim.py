import subprocess
from PIL import Image
src=open('gun.py').read().split("b=''.join(sayfa(")[0];exec(src)
X=[21,430,839];Y=[21,427]
for f,on in(('ok1.png','o'),('/mnt/user-data/uploads/1139f3dd-image.jpg','a')):
    im=Image.open(f).convert('RGB')
    for i in range(6):
        x,y=X[i%3],Y[i//3]; im.crop((x+4,y+3,x+384,y+379)).resize((1000,990),Image.LANCZOS).save('q.png')
        subprocess.run(['convert','q.png','-unsharp','0x1.4+0.7','-quality','92',f'y-{on}{i+1}.jpg'],check=True)
O=[('Kardan Kale','Tatil sabahı kar yağdı. Elif ile Onat bahçeye koştu. Karları üst üste koydular, kocaman bir kale yaptılar. Onat kalenin tepesine kırmızı atkısını bağladı. Atkı rüzgârda bayrak gibi dalgalandı.','Elif ile Onat ne yaptı?','Onat atkısını nereye bağladı?'),
('Kutudan Kule',"Elif boş kutuları topladı. Onat en büyük kutuyu alta koydu. Kule yükseldi, yükseldi, Elif'in boyunu geçti. O sırada kedi bir zıpladı, kutular yere yuvarlandı. İkisi gülerek kuleyi yeniden yaptı.",'En alta hangi kutuyu koydular?','Kuleyi kim yıktı?'),
('Elektrik Kesildi','Akşam birden elektrik kesildi. Babası masaya bir fener koydu. Elif ellerini birleştirdi, duvarda bir kuş gölgesi uçtu. Annesi tavşan, dedesi deve yaptı. Işıklar yanınca herkes biraz üzüldü.','Babası masaya ne koydu?','Dedesi hangi hayvanı yaptı?'),
('Kütüphane Günü','Onat dedesiyle kütüphaneye gitti. Raflar tavana kadar kitap doluydu. Onat uzay kitabını seçti. Pencerenin yanına oturdu, sessizce okudu. Kitabı eve de götürebileceğini öğrenince çok sevindi.','Onat kütüphaneye kiminle gitti?','Hangi kitabı seçti?'),
('Çantam Hazır','Tatil bitiyordu. Elif kalemlerini açtı, defterlerini topladı. Tatil ödevini en üste koydu. Kedisi çantanın içine girdi, çıkmak istemedi. Elif onu gülerek kucağına aldı, çantasını kapının yanına bıraktı.','Elif en üste ne koydu?','Çantanın içine kim girdi?')]
H=[('Acil Durum',["Acil durumda 112'yi ararım.",'Önce sakin olurum.',"Şaka olsun diye 112'yi ararım.",'Telefonda adresimi söylerim.'],'Ev adresini büyüğünle tekrar et. Sokağının adını yaz.'),
('Ailem',['Resimde yedi kişi var.','Bebek ağlıyor.','Ailem beni korur, bana bakar.','Aile üyeleri yardımlaşır.'],'Bugün ailenle birlikte ne yaptın? Yaz.'),
('Evde Nezaket',['Bir şey isterken lütfen derim.','Ağzım doluyken konuşurum.','Yemeği yapana teşekkür ederim.','Büyüğüme yer veririm.'],'Bugün evde teşekkür et. Kime teşekkür ettiğini yaz.'),
('Evdeki Görevlerim',['Oyuncaklarımı ben toplarım.','Kendi yatağımı düzeltirim.','Ev işlerini yalnız annem yapar.','Tabağımı mutfağa götürürüm.'],'Bugün bir ev işine yardım et. Ne yaptığını yaz.'),
('Yaşadığım Yer',['Resimde bir köprü var.','Evlerin çatıları kırmızı.','Nehirde bir gemi yüzüyor.','Yaşadığım yeri temiz tutarım.'],'Yaşadığın yerde en çok nereyi seviyorsun? Yaz.')]
def ust(g,bas): return f'<div class="ust"><b class="g">{g[0]}. gün</b><h1>{bas}</h1><span class="t">{g[1]}</span></div>'
def sayfa2(i):
    a,z=G[2*i],G[2*i+1]; o,h=O[i],H[i]
    cu=lambda g:f'--c:{g[4]};--k:{K[g[4]]}'
    return f'''<section class="a4" style="background:linear-gradient({a[4]} 0 50%,{z[4]} 50% 100%)">
<div class="p" style="{cu(a)}">{ust(a,o[0])}<div class="or"><img src="{u(f'y-o{i+1}.jpg')}"><div class="me">{o[1]}</div></div>
{''.join(f'<div class="so"><p><b>{n}</b>{s}</p>{sat()}</div>' for n,s in enumerate(o[2:],1))}</div>
<div class="p" style="{cu(z)}">{ust(z,h[0])}<div class="or"><div class="dy"><p class="yo">Resme bak, oku. Cümle doğruysa daireyi boya.</p>{''.join(f'<p><i></i>{x}</p>' for x in h[1])}</div><img src="{u(f'y-a{i+1}.jpg')}"></div>
<div class="so ev"><p><b class="e">Evde yap</b>{h[2]}</p>{sat()}</div>
<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{6+5*i}</b></footer></div></section>'''
q='data:image/png;base64,'+base64.b64encode(open('/home/claude/dosyalar3/sablon/canli-set/im/qr.png','rb').read()).decode()
bel=f'''<section class="a4" style="background:#1f5fb0;padding:11mm 9mm 9mm"><div class="bl"><h2>Tatil Ödevim Bitti</h2><img class="bi" src="{u('y-o6.jpg')}"><p class="bu">10 gün okudum, yazdım, saydım.<br>Okula hazırım.</p><div class="al"><span>Adım soyadım</span><i></i></div><div class="al"><span>Tatilde en sevdiğim gün</span><i></i></div><div class="qr"><p>Değerli öğretmenim, bu ödev Dijital Öğretmen için hazırlandı. Sayfamı paylaşırsanız sevinirim. Kare kodu okutunca Instagram hesabım açılır.</p><img src="{q}"></div></div><footer style="color:#fff"><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>30</b></footer></section>'''
st+='''.p{padding:4mm 6mm 4mm}.or{display:flex;gap:5mm;align-items:stretch}.or img{width:66mm;height:65.3mm;border-radius:5mm;border:1mm solid var(--c);flex:none;display:block}
.me{flex:1;background:var(--k);border-radius:5mm;padding:2mm 5mm;font-size:23px;line-height:1.42;display:flex;align-items:center}
.so p{font-size:21px;display:flex;align-items:center;gap:3mm;margin-bottom:1.2mm;line-height:1.2}.so p b{background:var(--c);color:#fff;border-radius:2.5mm;width:7.5mm;height:7.5mm;font-size:18px;display:flex;align-items:center;justify-content:center;flex:none}.so p b.e{width:auto;padding:0 3.5mm;height:8.5mm}
.sat{width:100%;height:14.4mm;flex:none}
.dy{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:space-between}.dy p{display:flex;align-items:center;gap:3mm;font-size:21.5px;white-space:nowrap;background:var(--k);border-radius:4mm;padding:1.6mm 3mm}.dy p.yo{background:none;padding:0;font-size:16.8px;color:var(--c);font-weight:700}.dy i{width:8.5mm;height:8.5mm;border-radius:50%;border:.7mm solid #14284a;background:#fff;flex:none}
.bl{flex:1;min-height:0;background:#fff;border:1.6mm solid #ffd21f;border-radius:7mm;padding:8mm 11mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between}h2{font-size:54px;font-weight:800;color:#d9381e;line-height:1.1}.bi{width:116mm;height:114.8mm;border-radius:6mm}.bu{font-size:28px;text-align:center;line-height:1.3}
.al{width:100%;display:flex;align-items:flex-end;gap:4mm;font-size:21px}.al i{flex:1;border-bottom:.5mm dotted #14284a;height:10mm}.qr{display:flex;align-items:center;gap:6mm;background:#fff0a3;border-radius:5mm;padding:3mm 5mm;font-size:16.5px;line-height:1.4}.qr img{width:25mm;height:25mm;flex:none}'''
open('yarim.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{"".join(map(sayfa2,range(5)))}{bel}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/yarim.html');g.wait_for_timeout(1500)
    print(g.evaluate("[...document.querySelectorAll('.p,.bl,.me,.dy,.dy p,.ust,.so p')].filter(e=>e.scrollHeight-e.clientHeight>1||e.scrollWidth-e.clientWidth>1).map(e=>[e.className,e.textContent.slice(0,40),e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
    g.pdf(path='yarim.pdf',prefer_css_page_size=True,print_background=True)
    g.add_style_tag(content='.a4{margin-bottom:20px}')
    for i,e in enumerate(g.locator('.a4').all()): e.screenshot(path=f'son/'+(f'okuma-hayat-bilgisi-{i+1}.png' if i<5 else 'bitirme-belgesi.png'))
