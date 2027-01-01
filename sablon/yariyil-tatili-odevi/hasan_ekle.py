# Hasan Öğretmen karikatürünü 1. tatil ödevine (kapak imzası, 44. sayfa) ve tekerleme kitapçığına (2. sayfa) koyar
import base64,subprocess
from playwright.sync_api import sync_playwright
from pypdf import PdfReader,PdfWriter
css=open('/root/k/dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
J=lambda f,t='jpeg':f'data:image/{t};base64,'+base64.b64encode(open(f,'rb').read()).decode()
H=J('r/hasan-k.png','png');Q=J('/home/claude/b/dosyalar3/sablon/canli-set/im/qr.png','png')
IM='Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org'
B='''*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;padding:11mm 9mm 12mm;display:flex;flex-direction:column;gap:3.5mm;color:#14284a;overflow:hidden;position:relative}footer{display:flex;justify-content:space-between;color:#fff;font-size:13px}
.bl{flex:1;min-height:0;background:#fff;border:1.6mm solid #ffd21f;border-radius:7mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between}'''
# --- tekerleme 2. sayfa
S2=B+'''.bl{padding:6mm 11mm 5mm}h1{font-size:42px;font-weight:800;color:#d9381e;line-height:1.1}.ust{width:92mm;height:77.5mm;border-radius:6mm}.yz{font-size:21.5px;line-height:1.42;display:flex;flex-direction:column;gap:2.4mm;width:100%}
.hh{position:relative;display:flex;align-items:center;gap:6mm;background:#fff0a3;border-radius:5mm;height:66mm;padding:0 6mm;font-size:24.5px;line-height:1.42;overflow:hidden}.hh>b{width:24mm;height:24mm;border-radius:5mm;background:#d9381e;color:#fff;font-size:68px;line-height:1;display:flex;align-items:center;justify-content:center;flex:none}.hh p{white-space:nowrap}.hh em{display:block;font-style:normal;font-weight:700;color:#d9381e;margin-top:2mm}.hh img{position:absolute;right:3mm;bottom:0;height:63mm}'''
p2=f'''<section class="a4" style="background:#d9381e"><div class="bl"><h1>Merhaba Çocuklar</h1><img class="ust" src="{J('harf-tekerlemelerim/mektup.jpg')}"><div class="yz"><p>Bu kitapçıktaki 29 tekerlemeyi sizin için sıfırdan yazdık. Her harfin bir kahramanı var. Aç ayı armut arıyor, ikiz inekler ip atlıyor, zıpır zebra zile basıyor.</p><p>Önce yavaş okuyun. Diliniz dolaşırsa gülün, baştan başlayın. Üçüncü okuyuşta ne kadar hızlandığınıza şaşıracaksınız.</p><p>Bu da benim adımın tekerlemesi. 12. sayfada siz de kendi adınızınkini yazın.</p><div class="hh"><b>H</b><div><p>Hasan Hoca harf saçtı,</p><p>Harfler hop hop kaçtı.</p><p>Her harf bir hece buldu,</p><p>Hepsi bir hikâye oldu.</p><em>Hasan Öğretmen</em></div><img src="{H}"></div></div></div><footer><span>{IM}</span><b>2</b></footer></section>'''
# --- tatil ödevi kapak + 44
S44=B+'''.bl{padding:6mm 10mm 5mm}h2{font-size:54px;font-weight:800;color:#d9381e;line-height:1.1}.bi{width:84mm;height:83mm;border-radius:6mm}
.om{position:relative;width:100%;height:74mm;background:#18a8e8;border-radius:7mm;overflow:hidden}.om>img{position:absolute;left:4mm;bottom:0;height:70mm}.bal{position:absolute;left:62mm;right:5mm;top:6mm;bottom:6mm;background:#fff;border-radius:6mm;display:flex;flex-direction:column;justify-content:center;padding:0 6mm}.bal b{font-size:32px;color:#d9381e;line-height:1.2}.bal p{font-size:25px;line-height:1.43;white-space:nowrap}.bal em{font-style:normal;font-weight:700;font-size:20px;color:#1f5fb0;margin-top:1.5mm}
.al{width:100%;display:flex;align-items:flex-end;gap:4mm;font-size:21px}.al i{flex:1;border-bottom:.5mm dotted #14284a;height:10mm}.qr{display:flex;align-items:center;gap:6mm;background:#fff0a3;border-radius:5mm;padding:3mm 5mm;font-size:16.5px;line-height:1.4}.qr img{width:25mm;height:25mm;flex:none}'''
p44=f'''<section class="a4" style="background:#1f5fb0;padding:11mm 9mm 9mm"><div class="bl"><h2>Tatil Ödevim Bitti</h2><img class="bi" src="{J('y-o6.jpg')}"><div class="om"><img src="{H}"><div class="bal"><b>Başardın</b><p>Okudun, yazdın, saydın.<br>Çok güzel iş çıkardın.<br>Gurur duydum seninle.<br>Okula gel neşenle.</p><em>Hasan Öğretmen</em></div></div><div class="al"><span>Adım soyadım</span><i></i></div><div class="al"><span>Tatilde en sevdiğim gün</span><i></i></div><div class="qr"><p>Değerli öğretmenim, bu ödev Dijital Öğretmen için hazırlandı. Sayfamı paylaşırsanız sevinirim. Kare kodu okutunca Instagram hesabım açılır.</p><img src="{Q}"></div></div><footer><span>{IM}</span><b>44</b></footer></section>'''
S1=B+'''.a4{padding:0}.im2{position:absolute;left:0;right:0;top:275mm;text-align:center}.im2 span{display:inline-flex;align-items:center;height:10.8mm;position:relative;background:#12305c;color:#fff;border-radius:4mm;font-size:15px;font-weight:600;padding:0 8mm 0 21mm}.yv{position:absolute;left:-11mm;top:50%;margin-top:-15mm;width:30mm;height:30mm;border-radius:50%;overflow:hidden;border:1.2mm solid #fff;background:#ffd21f;box-shadow:0 .8mm 1.6mm #0005}.yv img{position:absolute;height:54mm;left:-4.9mm;top:.3mm;max-width:none;clip-path:polygon(0 0,70% 0,70% 44%,100% 44%,100% 100%,0 100%)}'''
subprocess.run('convert tatil-odevi-kapak-ayi.png -quality 94 kap-ayi.jpg',shell=True,check=True)
p1=f'<section class="a4"><img src="{J("kap-ayi.jpg")}" style="position:absolute;width:210mm;height:297mm"><div class="im2"><span><i class="yv"><img src="{H}"></i>{IM}</span></div></section>'
with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']).new_page(viewport={'width':794,'height':1123})
    for n,s,h in(('e1',S1,p1),('e2',S2,p2),('e44',S44,p44)):
        open('e.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{s}</style><body>{h}</body></html>')
        g.goto('file:///home/claude/t2/e.html');g.wait_for_timeout(900)
        print(n,g.evaluate("[...document.querySelectorAll('.a4,.bl,.hh,.bal')].map(e=>[e.className,e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
        g.pdf(path=n+'.pdf',prefer_css_page_size=True,print_background=True)
def degis(src,d,out):
    w=PdfWriter()
    for i,x in enumerate(PdfReader(src).pages,1): w.add_page(PdfReader(d[i]).pages[0] if i in d else x)
    w.compress_identical_objects();w.write(out);print(out,len(w.pages))
degis('Yariyil-Tatili-Odevim.pdf',{1:'e1.pdf',44:'e44.pdf'},'yeni-odev1.pdf')
degis('harf-tekerlemelerim/Hasan-Ogretmenden-Harf-Tekerlemeleri.pdf',{2:'e2.pdf'},'yeni-tekerleme.pdf')
