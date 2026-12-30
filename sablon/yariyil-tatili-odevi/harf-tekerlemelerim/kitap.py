import base64,subprocess,sys,json
from PIL import Image
from playwright.sync_api import sync_playwright
X=[21,430,839];Y=[21,427]
for g,f,L in [(1,'/mnt/user-data/uploads/4c111a5e-image.jpg','a n e t i l'),(2,'g2-temiz.png','o k u r i2 m'),(3,'g3-temiz.png','u2 s o2 y d z'),(4,'g4-temiz.png','c2 g v g2 j son')]:
  im=Image.open(f).convert('RGB')
  for i,n in enumerate(L.split()):
    x,y=X[i%3],Y[i//3]; p=im.crop((x+5,y+3,x+383,y+381)).resize((1000,1000),Image.LANCZOS); p.save('q.png')
    subprocess.run(f'convert q.png -modulate 100,106 -sigmoidal-contrast 1.4x55% -unsharp 0x1.4+0.6 -quality 92 g{g}-{n}.jpg',shell=True,check=True)
css=open('/root/k/dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
u=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
T=json.load(open('tekerlemeler.json'))
R={'t':('#0a7486','#d5f3f8'),'y':('#8a6400','#fff0a3'),'o':('#b85400','#ffe3bd'),'m':('#6a35b0','#e9dcfb'),'p':('#c2185b','#ffd9e8'),'g':('#1c7a3c','#d6f5d9')}
def kart(k):
    c,b=R[k['renk']]
    return f'''<div class="k" style="--c:{c};--k:{b}"><img src="{u(k['resim'])}"><div class="m"><div class="h"><b class="{'al' if k['harf'] in 'yğgpjçş' else ''}">{k['harf']}</b><h2>{k['ad']}</h2></div><div class="s">{''.join(f'<p>{x}</p>' for x in k['satir'])}</div><div class="o"><i>1</i><i>2</i><i>3</i></div></div></div>'''
Z=['#0b4fa0','#b3261e','#6a35b0','#1c7a3c','#c2185b','#0a7486','#b85400','#3a47b0','#1c7a3c','#b3261e']
satr=lambda:'<svg viewBox="0 0 104 11" preserveAspectRatio="none"><rect y="5.5" width="104" height="5.3" fill="#cfe8fb"/>'+''.join(f'<line x2="104" y1="{y}" y2="{y}" stroke="#2f7fc1" stroke-width=".3"/>' for y in(.2,5.5,10.8))+'</svg>'
SEN='<div class="k" style="--c:#1c7a3c;--k:#d6f5d9"><div class="ciz">Resmini çiz.</div><div class="m"><h2>Sen de yaz</h2><p class="ac">Adının ilk harfiyle bir tekerleme yaz.</p>'+satr()*4+'</div></div>'
def belge():
    q='data:image/png;base64,'+base64.b64encode(open('/home/claude/dosyalar3/sablon/canli-set/im/qr.png','rb').read()).decode()
    return f'''<section class="a4" style="background:#6a35b0"><div class="bl"><h1>Tekerleme Ustası</h1><img src="{u('g4-son.jpg')}"><p class="bu">29 harfin tekerlemesini okudum,<br>dilimi çalıştırdım, hızlandım.</p><div class="al"><span>Adım soyadım</span><i></i></div><div class="al"><span>En sevdiğim tekerleme</span><i></i></div><div class="qr"><p>Değerli öğretmenim, bu tekerlemeler Dijital Öğretmen için yazıldı. Sayfamı paylaşırsanız sevinirim. Kare kodu okutunca Instagram hesabım açılır.</p><img src="{q}"></div></div><footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>13</b></footer></section>'''
def mektup():
    return f'''<section class="a4" style="background:#d9381e"><div class="bl me"><h1>Hasan Öğretmen'den<br>Tekerlemeler</h1><img src="{u('mektup.jpg')}"><div class="yz"><p><b>Merhaba çocuklar,</b></p><p>Bu kitapçıktaki 29 tekerlemeyi sizin için sıfırdan yazdık. Her harfin bir kahramanı var. Aç ayı armut arıyor, ikiz inekler ip atlıyor, zıpır zebra zile basıyor.</p><p>Önce yavaş okuyun. Diliniz dolaşırsa gülün, baştan başlayın. Üçüncü okuyuşta ne kadar hızlandığınıza şaşıracaksınız.</p><p>Bu da benim adımın tekerlemesi. 12. sayfada siz de kendi adınızınkini yazın.</p><div class="hh"><b>H</b><div><p>Hasan Hoca harf saçtı,</p><p>Harfler hop hop kaçtı.</p><p>Her harf bir hece buldu,</p><p>Hepsi bir hikâye oldu.</p></div></div><p class="im"><b>Hasan Öğretmen</b></p></div></div><footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>2</b></footer></section>'''
def sayfa(i,l): return f'<section class="a4" style="background:{Z[i]}"><p class="y"><span><b>1</b> Yavaş oku.</span><span><b>2</b> Biraz hızlan.</span><span><b>3</b> Takılmadan oku.</span><span>Daireyi boya.</span></p>{"".join(kart(k) for k in l)+(SEN if len(l)==2 else "")}<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{i+3}</b></footer></section>'
st='''*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;padding:11mm 9mm 12mm;display:flex;flex-direction:column;gap:3.5mm;color:#14284a;overflow:hidden}
.y{display:flex;justify-content:space-between;background:#fff;border-radius:4mm;padding:1.4mm 7mm;font-size:18px}.y b{color:#d9381e}
.k{flex:1;min-height:0;background:var(--k);border:1.2mm solid #fff;border-radius:6mm;display:flex;align-items:center;gap:5mm;padding:0 3mm}.k img{width:73mm;height:73mm;border-radius:5mm;flex:none;display:block}
.m{flex:1;height:73mm;display:flex;flex-direction:column;justify-content:space-between}.h{display:flex;align-items:center;gap:4mm}.h b{width:18mm;height:18mm;flex:none;border-radius:4mm;background:var(--c);color:#fff;font-size:49px;line-height:1;display:flex;align-items:center;justify-content:center}h2{color:var(--c);font-size:27px;font-weight:800;line-height:1.1}
.h b.al{font-size:44px;padding-bottom:3.2mm}.s p{font-size:26px;line-height:1.36;white-space:nowrap}.o{display:flex;gap:4mm}.o i{font-style:normal;width:11mm;height:11mm;border-radius:50%;background:#fff;border:.8mm solid var(--c);color:var(--c);font-size:19px;display:flex;align-items:center;justify-content:center}
.ciz{width:73mm;height:73mm;flex:none;border-radius:5mm;background:#fff;border:.9mm dashed #1c7a3c;color:#1c7a3c;font-size:19px;text-align:center;padding-top:2mm}.ac{font-size:21px}.m svg{width:100%;height:11.6mm;display:block}
.bl{flex:1;background:#fff;border:1.6mm solid #ffd21f;border-radius:7mm;padding:7mm 11mm 6mm;display:flex;flex-direction:column;justify-content:space-between;align-items:center}.bl h1{font-size:54px;font-weight:800;color:#d9381e;line-height:1.1}.bl>img{width:116mm;height:116mm;border-radius:6mm}.bu{font-size:27px;text-align:center;line-height:1.35}
.me h1{font-size:42px;text-align:center}.me>img{width:98mm;height:82.6mm}.hh{display:flex;align-items:center;gap:8mm;background:#fff0a3;border-radius:5mm;padding:3mm 8mm;font-size:25px;line-height:1.34}.hh>b{width:27mm;height:27mm;border-radius:5mm;background:#d9381e;color:#fff;font-size:76px;line-height:1;display:flex;align-items:center;justify-content:center;flex:none}.yz{font-size:21.5px;line-height:1.42;display:flex;flex-direction:column;gap:2.6mm}.im{text-align:right;font-size:25px;color:#d9381e}
.al{width:100%;display:flex;align-items:flex-end;gap:4mm;font-size:21px}.al i{flex:1;border-bottom:.5mm dotted #14284a;height:10mm}.qr{display:flex;align-items:center;gap:6mm;background:#fff0a3;border-radius:5mm;padding:3mm 5mm;font-size:16.5px;line-height:1.4}.qr img{width:25mm;height:25mm;flex:none}
footer{display:flex;justify-content:space-between;color:#fff;font-size:13px}'''
P=[T[i:i+3] for i in range(0,len(T),3)]
open('kitap.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{mektup()}{"".join(sayfa(i,l) for i,l in enumerate(P))}{belge()}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/kitap.html');g.wait_for_timeout(1000)
    print(g.evaluate("[...document.querySelectorAll('.k')].filter(e=>e.querySelector('.s')).map(e=>{let m=e.querySelector('.m');return [m.scrollHeight-m.clientHeight,Math.round(m.getBoundingClientRect().right-Math.max(...[...m.querySelectorAll('.s p')].map(q=>{let r=document.createRange();r.selectNodeContents(q);return r.getBoundingClientRect().right})))]})"))
    g.pdf(path='harf-tekerlemelerim-ic.pdf',prefer_css_page_size=True,print_background=True)
    g.add_style_tag(content='.a4{margin-bottom:20px}')
    for i,e in enumerate(g.locator('.a4').all()): e.screenshot(path=f'son/kitapcik-{i+2:02d}.png')
