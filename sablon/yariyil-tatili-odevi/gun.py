import base64
from playwright.sync_api import sync_playwright
css=open('/root/k/dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
u=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def sat():
    return '<svg class="sat" viewBox="0 0 170 14.4" preserveAspectRatio="none"><rect x="0" y="7.2" width="170" height="6.9" fill="#d3ebfb"/>'+''.join(f'<line x1="0" x2="170" y1="{y}" y2="{y}" stroke="#2f7fc1" stroke-width=".35"/>' for y in(.3,7.2,14.1))+'</svg>'
BAS=['','Kartal ile Sincap','Karga ile Mavi Kuş','Leylek ile Serçe',"Elif'in Portakalı",'Yaz ve Kış','Tombul Kuş','Kedi ile Küpler','Kayısı Hoşafı','Yoğurt Kabı','Aslan Berberde']
def sayfa(no,tarih,img,sat_t,c,k,sf,dik=()):
    return f'''<section class="a4" style="--c:{c};--k:{k}"><img class="im" src="{u(img)}"><div class="p"><div class="ust"><b class="g">{no}. gün</b><h1>{BAS[no]}</h1><span class="t">{tarih}</span></div>
<div class="di">Resme bak. Cümleleri dinle, satırlara yaz.</div><div class="dk">{''.join(f'<div><b>{i}</b>{sat()}</div>' for i in range(1,6))}</div>
<div class="ve"><div class="vs"><b>Veliye not</b>Bu cümleleri siz okuyun, çocuğunuz dinleyip yazsın. Görmesin isterseniz kesik çizgiden arkaya katlayın.</div><ol>{''.join(f'<li><b>{i}</b>{x}</li>' for i,x in enumerate(dik,1))}</ol></div>
<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{sf}</b></footer></div></section>'''
st='''*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;background:var(--c);padding:7mm;color:#14284a;display:flex;flex-direction:column;gap:4mm;overflow:hidden}
.im{width:196mm;height:110.25mm;border-radius:6mm;border:1mm solid #fff;display:block;flex:none}.p{flex:1;min-height:0;background:#fff;border-radius:6mm;padding:3mm 7mm 3mm;display:flex;flex-direction:column;justify-content:space-between}
.ust{display:grid;grid-template-columns:1fr auto 1fr;align-items:center}.g{justify-self:start;background:var(--c);color:#fff;font-size:22px;border-radius:4mm;padding:1mm 5mm}h1{font-size:33px;font-weight:800;color:var(--c);line-height:1.1}.t{justify-self:end;font-size:16px}
.tek{background:var(--k);border-radius:5mm;text-align:center;font-size:39px;line-height:1.3;padding:1.5mm 0}
.ok{display:flex;justify-content:space-between;align-items:center;font-size:19px}.ok b{color:var(--c)}.ok span{display:flex;align-items:center;gap:2.5mm}.ok i{width:8.5mm;height:8.5mm;border-radius:50%;border:.7mm solid #14284a;background:#fff}
.di{font-size:22px;text-align:center;background:var(--k);border-radius:4mm;padding:1mm 0}.di b{color:var(--c);font-size:23px;margin-right:2mm;font-weight:800}.dk{display:flex;flex-direction:column;gap:2.9mm}.dk div{display:flex;align-items:center;gap:3mm}.dk b{width:8mm;height:8mm;border-radius:2.5mm;background:var(--c);color:#fff;font-size:19px;display:flex;align-items:center;justify-content:center;flex:none}.sat{flex:1;height:14.6mm;display:block}
footer{display:flex;justify-content:space-between;font-size:13px}'''

G=[(1,'25 Ocak Pazartesi','1-kartal',['Dal sarkar, kartal kalkar.','Kartal kalkar, dal sarkar.'],'#d9381e',['Kartal dala kondu.','Dal birden sallandı.','Sincap dala sarıldı.','Civcivler yukarı baktı.','Kartal gökyüzüne uçtu.']),
(2,'26 Ocak Salı','2-karga',['Karga karga gak dedi,','çık şu dala bak dedi.'],'#1c7a3c',['Karga çimende durdu.','Gagasını kocaman açtı.','Mavi kuş daldan baktı.','Karga ona dalı gösterdi.','Yapraklar havada uçtu.']),
(3,'27 Ocak Çarşamba','3-leylek',['Leylek leylek lekirdek,','hani bana çekirdek.'],'#1f5fb0',['Leylek yuvasında durdu.','Serçe bir çekirdek buldu.','Leylek çekirdeği istedi.','Serçe onu sıkıca tuttu.','Bahçede ayçiçeği açtı.']),
(4,'28 Ocak Perşembe','4-portakal',['Portakalı soydum,','baş ucuma koydum.'],'#6a35b0',['Elif sabah uyandı.','Yanında portakal vardı.','Kabuğu havaya fırladı.','Kedi kabuğu tutmak istedi.','Elif çok güldü.']),
(5,'29 Ocak Cuma','5-kose',['Şu köşe yaz köşesi,','şu köşe kış köşesi,','ortada su şişesi.'],'#c2185b',['Güneş denizi ısıttı.','Elif kumda yürüdü.','Karşı tepeye kar yağdı.','Elif montunu giydi.','Şişesi kumda kaldı.']),
(6,'1 Şubat Pazartesi','6-kus',['İğne battı, canımı yaktı,','tombul kuş, arabaya koş,',"arabanın tekeri, İstanbul'un şekeri."],'#0b7a83',['Ayı sarı arabaya bindi.','Kuşa el salladı.','Tombul kuş hızla koştu.','Yolda toz kalktı.','Ayı kapıyı açtı.']),
(7,'2 Şubat Salı','7-kup',['Kırk küp,','kırkının da kulpu kırık küp.'],'#b85400',['Küpler üst üste dizildi.','Kedi en üste çıktı.','Küpler sallandı.','Kedi düşmemeye çalıştı.','Fare küpten onu izledi.']),
(8,'3 Şubat Çarşamba','8-hosaf',['Üç tunç tas','has kayısı hoşafı.'],'#5b7a00',['Masada üç tas hoşaf vardı.','Eşek hoşafı kokladı.','Bir kayısı havaya zıpladı.','Serçe büyük kaşık getirdi.','Hepsi hoşafı çok sevdi.']),
(9,'4 Şubat Perşembe','9-yogurt',['Bu yoğurdu','sarımsaklasak da mı saklasak,','sarımsaklamasak da mı saklasak?'],'#3a47b0',['Onat yoğurdu tattı.','Burnu yoğurt oldu.','Elif sarımsağı gösterdi.','Kedi dudağını yaladı.','Sonunda birlikte güldüler.']),
(10,'5 Şubat Cuma','10-berber',['Bir berber bir berbere,','gel beraber bir berber','dükkânı açalım demiş.'],'#0f7299',['Aslan berbere geldi.','Kırmızı koltuğa oturdu.','Koyun yelesini taradı.','Horoz ona ayna tuttu.','Aslan kendini çok beğendi.'])]
K={'#d9381e':'#ffe9a8','#1c7a3c':'#dff5c4','#1f5fb0':'#cfe8ff','#6a35b0':'#ffe3b0','#c2185b':'#ffe08a','#0b7a83':'#ffe9a8','#b85400':'#ffe3b0','#5b7a00':'#ffe9a8','#3a47b0':'#ffe3b0','#0f7299':'#ffe9a8'}
b=''.join(sayfa(n,t,f'tekerleme-{f}.jpg',l,c,K[c],4*n-1+(n>5),d) for n,t,f,l,c,d in G)
b=b.replace('<div class="tek"><p>','<div class="tek"><p>')
st+=""".ve{position:relative;display:flex;border-radius:4mm;overflow:hidden;background:var(--k);margin-top:3.4mm;overflow:visible}.ve::before{content:"";position:absolute;left:0;right:0;top:-2.6mm;border-top:.5mm dashed #14284a}.vs{flex:none;width:58mm;background:var(--c);color:#fff;border-radius:4mm;padding:2mm 4mm;font-size:14.5px;line-height:1.35;display:flex;flex-direction:column;justify-content:center}.vs b{font-size:21px}.ve ol{list-style:none;flex:1;padding:1.6mm 5mm;display:flex;flex-direction:column;justify-content:space-between}.ve li{font-size:20.5px;line-height:1.22;display:flex;align-items:center;gap:3mm;white-space:nowrap}.ve li b{width:5.6mm;height:5.6mm;border-radius:50%;background:var(--c);color:#fff;font-size:14px;display:flex;align-items:center;justify-content:center;flex:none}.tek:has(p:nth-child(3)){font-size:29px;line-height:1.26}.tek.w{font-size:33px}
.v{background:#12305c;--c:#12305c}.v .p{padding:6mm 8mm}.v h1{text-align:center;font-size:32px}.v .not{font-size:16.5px;line-height:1.45;background:#ffe9a8;border-radius:4mm;padding:3mm 5mm}
.r{display:flex;gap:4mm;align-items:center;border-top:.3mm solid #b9c4d6;padding-top:2.2mm}.r>b{flex:none;width:22mm;text-align:center;color:#fff;border-radius:3mm;font-size:17px;padding:1.4mm 0}.r p{font-size:17.5px;line-height:1.42}"""
b=b.replace('<div class="tek"><p>Bu yo','<div class="tek w"><p>Bu yo')
v=''
open('gun.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{b+v}</body></html>')
import os;os.makedirs('son',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/gun.html');g.wait_for_timeout(1500)
    print(g.evaluate("[...document.querySelectorAll('.p')].map(e=>[e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
    g.pdf(path='okuma-dikte.pdf',prefer_css_page_size=True,print_background=True)
    g.add_style_tag(content='.a4{margin-bottom:20px}')
    for i,e in enumerate(g.locator('.a4').all()): e.screenshot(path=f'son/okuma-dikte-{i+1:02d}.png')
