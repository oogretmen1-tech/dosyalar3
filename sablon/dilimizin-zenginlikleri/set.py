import base64,sys,html,random,subprocess,os,re,qrcode,io
from playwright.sync_api import sync_playwright
def u(f):
    e=f.split('.')[-1];return f"data:image/{'jpeg' if e=='jpg' else e};base64,"+base64.b64encode(open('im/'+f,'rb').read()).decode()
W=lambda n:f'<img src="{u("w_"+n+".webp")}">'
fnt=open('okul.css').read()
q=qrcode.QRCode(border=1,box_size=12);q.add_data('https://www.instagram.com/snfn_ogretmeni');q.make();b=io.BytesIO();q.make_image().save(b);QR='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
REN={1:('#0a93a8','#e0f6f9'),2:('#c8283c','#fdeaec'),3:('#e06c00','#fff0df'),4:('#6b2aa0','#f3e8fb')}
def kil(c,h=5):
    return f'<svg class="kl" style="height:{h}mm" width="100%"><defs><pattern id="k" width="34" height="19" patternUnits="userSpaceOnUse"><rect width="34" height="19" fill="{c}"/><path d="M0 9.5 8.5 0 17 9.5 8.5 19ZM17 9.5 25.5 0 34 9.5 25.5 19Z" fill="#fff"/><path d="M3.6 9.5 8.5 4 13.4 9.5 8.5 15Z" fill="#c8283c"/><path d="M20.6 9.5 25.5 4 30.4 9.5 25.5 15Z" fill="#0a93a8"/><path d="M6.4 9.5 8.5 7.2 10.6 9.5 8.5 11.8ZM23.4 9.5 25.5 7.2 27.6 9.5 25.5 11.8Z" fill="#ffc83d"/></pattern></defs><rect width="100%" height="100%" fill="url(#k)"/></svg>'
CSS='''*{box-sizing:border-box;margin:0;padding:0}@page{size:210mm 297mm;margin:0}body{color:#18233f;-webkit-print-color-adjust:exact}
.a4{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page;background:var(--d)}
.uh{position:absolute;left:15mm;right:15mm;top:8mm;display:flex;justify-content:space-between;color:#fff;font-weight:600;font-size:11.5pt}
.im{position:absolute;left:15mm;right:15mm;bottom:8mm;display:flex;justify-content:space-between;color:#fff;font-weight:600;font-size:11pt}
.pn{position:absolute;left:10mm;right:10mm;top:17mm;bottom:17mm;background:#fff;border-radius:6mm;overflow:hidden;display:flex;flex-direction:column}
.kl{display:block;flex:none}.ic{flex:1;min-height:0;padding:5mm 8mm 6mm;display:flex;flex-direction:column;gap:4mm}
h1{font-size:28pt;line-height:1.12;text-align:center;color:var(--d);font-weight:800}.yo{text-align:center;font-size:14.5pt;font-weight:500;line-height:1.35}
.doldur{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-between}
.sat{border-bottom:.45mm solid #5a7fb8;height:11mm}.b{font-weight:700}.v{color:var(--d);font-weight:700}
.no{flex:none;width:10mm;height:10mm;border-radius:2.5mm;background:var(--d);color:#fff;font-weight:800;font-size:15pt;display:grid;place-items:center}
.kutu{background:var(--a);border-radius:5mm;padding:4mm 6mm}img{display:block;object-fit:contain}
/* kapak */.kp{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.kt{position:absolute;left:12mm;right:12mm;top:14mm;text-align:center}
.kt .r{display:inline-block;background:var(--d);color:#fff;font-weight:700;font-size:16pt;border-radius:9mm;padding:2mm 8mm}
.kt h1{font-size:54pt;line-height:1.02;margin-top:4mm;color:#fff;-webkit-text-stroke:3.2mm #16264f;paint-order:stroke fill;font-weight:900}.kt .s{display:inline-block;margin-top:4mm;background:#fff;color:#16264f;font-weight:700;font-size:18pt;border-radius:9mm;padding:1.6mm 9mm}
.ka{position:absolute;left:0;right:0;bottom:0;height:19mm;background:var(--d);color:#fff;text-align:center;font-weight:600;font-size:12.5pt;padding-top:4.2mm}
/* metin */.yan{height:52mm;width:34mm;flex:none}.mr{height:78mm;border-radius:5mm;width:100%;object-fit:cover;flex:none}.mt{flex:1;display:flex;flex-direction:column;justify-content:space-between}.mt p{line-height:1.42}
.sr{display:flex;gap:4mm;align-items:flex-start}.sr>div{flex:1}.sr p{font-size:15.5pt;line-height:1.35;font-weight:600;padding-top:1mm}
.res3{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:2mm}.res3>div{border:.6mm solid var(--d);border-radius:4mm;height:34mm;position:relative;display:grid;place-items:center;padding:2mm 2mm 2mm 10mm;grid-template-columns:minmax(0,1fr)}.res3 img{max-width:100%;height:29mm}.res3 i{position:absolute;left:2mm;top:2mm;width:7mm;height:7mm;border:.6mm solid #18233f;background:#fff}
.kart{flex:1;min-height:0;display:grid;gap:0;border:.4mm dashed #55617c}.kart>div{border:.2mm dashed #55617c;padding:3.5mm;display:flex}.kc{flex:1;min-height:0;border-radius:5mm;border:1.2mm solid var(--c);display:flex;flex-direction:column;align-items:center;overflow:hidden;background:#fff}
.kc .w{align-self:stretch;background:var(--c);color:#fff;text-align:center;font-weight:800;font-size:19pt;line-height:1.2;padding:.8mm 0 1.2mm}.kc img{flex:1;min-height:0;max-width:90%;padding:1.5mm 0}.kc .y{font-size:12pt;white-space:nowrap;text-align:center;padding:0 1mm 2mm;line-height:1.3}.kc .y b{color:#c8283c}
.es{display:grid;grid-template-columns:52mm 1fr;column-gap:14mm;flex:1;align-content:space-between}.es>div{border-radius:4mm;font-size:17pt;display:flex;align-items:center;gap:3mm}.es .sol{background:var(--d);color:#fff;font-weight:700;padding:3mm 4mm;min-height:18mm}.es .sag{border:.7mm solid var(--d);padding:2mm 4mm;font-size:14.5pt;line-height:1.3;min-height:18mm}.es .sag i{flex:none;width:9mm;height:9mm;border:.6mm solid var(--d);border-radius:2mm}.es .sol b{background:#fff;color:var(--d);width:9mm;height:9mm;border-radius:2mm;display:grid;place-items:center}
.ht{display:flex;align-items:center;gap:4mm}.ip{flex:1;font-size:18pt;font-weight:600}.kr{display:flex}.kr i{width:12mm;height:12mm;border:.6mm solid #18233f;margin-left:-.6mm;background:#fff}.kr i:first-child{background:#ffd24d}
.dr p{font-size:14.8pt;line-height:1.4}.dr p b{color:var(--d)}.dr .pr{color:#5a6580;font-size:13.5pt;font-weight:600}
.ku{flex:1;display:grid;place-items:center}.et{flex:1;display:grid;grid-template-rows:1fr 1fr;border:.4mm dashed #55617c}
.df{flex:1;border:1.4mm solid var(--c);border-radius:6mm;padding:5mm;display:flex;flex-direction:column;gap:3mm}.dh{text-align:center;font-size:78pt;font-weight:800;line-height:1;color:#fff;-webkit-text-stroke:.9mm var(--c);letter-spacing:4mm;height:34mm}
table{border-collapse:collapse;width:100%;flex:1}th{background:var(--c);color:#fff;font-size:14pt;height:11mm}td{border:.35mm solid var(--c)}
'''
def sy(s,tur,ic,no,ek=''):
    d,a=REN[s];return f'<section class="a4" style="--d:{d};--a:{a};{ek}"><div class="uh"><span>{s}. Sınıf · Dilimizin Zenginlikleri · Ocak</span><span>{tur}</span></div><div class="pn">{kil(d)}<div class="ic">{ic}</div></div><div class="im"><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><span>{no}</span></div></section>'
sat=lambda n,h=11:f'<div class="sat" style="height:{h}mm"></div>'*n
from metin import V,KEL,ANL
HRF='Aa Bb Cc Çç Dd Ee Ff Gg Ğğ Hh Iı İi Jj Kk Ll Mm Nn Oo Öö Pp Rr Ss Şş Tt Uu Üü Vv Yy Zz'.split()
CR=['#c8283c','#0a7f94','#d96400','#6b2aa0','#1d7a43','#1F4FA0']
def yap(s):
    v=V[s];d,a=REN[s];P=[];ad=[]
    if s>1:
        es=v['esle'];sg=es[:];rr=random.Random(s*7);rr.shuffle(sg)
        while any(x==y for x,y in zip(es,sg)): rr.shuffle(sg)
        v['cev']=', '.join(str(es.index(x)+1) for x in sg)+'.';v['kil']=[(x,y.replace('@@',v['cev'])) for x,y in v['kil']]
    def ekle(isim,tur,ic): ad.append(isim);P.append(sy(s,tur,ic,len(P)+1))
    ad.append('Kapak');P.append(f'<section class="a4" style="--d:{d};--a:{a}"><img class="kp" src="{u(f"k{s}.jpg")}" style="object-position:{v.get("op","50% 50%")}"><div class="kt"><span class="r">{s}. SINIF · DİLİMİZİN ZENGİNLİKLERİ · OCAK</span><h1>Dedem Korkut Anlatıyor</h1><span class="s">{v["alt"]}</span></div><div class="ka">Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</div></section>')
    ekle('Öğretmen kılavuzu','Kılavuz','<h1>Öğretmen Kılavuzu</h1><p class="yo">2026-2027 ilkokul eylem planı · Dede Korkut okumaları</p><div class="doldur">'+''.join(f'<div class="sr"><div class="no" style="flex:none">{i}</div><div><p style="font-size:14pt;color:{d}">{x}</p><p style="font-size:12.3pt;font-weight:400;padding:0;line-height:1.4">{y}</p></div></div>' for i,(x,y) in enumerate(v['kil'],1))+'</div>')
    ekle('Veli mektubu','Veli Mektubu',f'<h1>Değerli Velimiz,</h1><div class="doldur" style="font-size:15.5pt;line-height:1.55">'+''.join(f'<p>{x}</p>' for x in v['veli1'])+f'<div class="kutu"><p class="v" style="font-size:17pt;margin-bottom:2mm">Evde birlikte yapabilecekleriniz</p>'+''.join(f'<p style="padding:1.2mm 0">• {x}</p>' for x in v['veli2'])+'</div><p>İlginiz ve desteğiniz için teşekkür ederim.</p><p style="text-align:right;font-weight:700">Sınıf Öğretmeni<br>……………………………</p></div>')
    ekle(v['mbas'],'Dinleme Metni' if s==1 else 'Okuma Metni',(f'<img class="mr" src="{u(f"k{s}.jpg")}" style="height:97mm;object-position:50% 74%">' if s==1 else f'<div style="background:{d};border-radius:5mm;height:{v["rh"]}mm;flex:none;display:flex;align-items:center;justify-content:space-around;padding:3mm">{W("p_dede").replace("<img","<img class=yan")}<img src="{u(f"k{s}.jpg")}" style="height:{v["rh"]-6}mm;width:{(v["rh"]-6)*1.24}mm;object-fit:cover;object-position:50% {v["mp"]};border-radius:4mm;border:1mm solid #fff">{W(v["yan"]).replace("<img","<img class=yan")}</div>')+f'<h1>{v["mbas"]}</h1><div class="mt" style="font-size:{v["pt"]}pt">'+''.join(f'<p>{x}</p>' for x in v['metin'])+'</div>')
    if s==1:
        ekle('Dinledim, işaretledim','Dinlediğini Anlama','<h1>Dinledim, İşaretledim</h1><p class="yo">Soruyu dinle, doğru resmin karesini boya.</p><div class="doldur">'+''.join(f'<div class="sr"><div class="no" style="flex:none">{i}</div><div><p>{x}</p><div class="res3">'+''.join(f'<div><i></i>{W(r)}</div>' for r in rs)+'</div></div></div>' for i,(x,rs) in enumerate(v['soru'],1))+'</div>')
        def hc(c):
            o=''
            for w in c.split():
                o+='<span style="white-space:nowrap">'+''.join(f'<span style="color:{["#1450b4","#d01f2f"][i%2]}">{h}</span>' for i,h in enumerate(w.split('-')))+'</span> '
            return o
        ekle('Okuyorum','Okuma','<h1>Okuyorum</h1><p class="yo">Her satırı üç kez oku. Okudukça kareleri boya.</p><div class="doldur">'+''.join(f'<div style="display:flex;align-items:center;gap:4mm;border-bottom:.5mm solid #c9d3e4;padding-bottom:2.2mm"><div class="no">{i}</div><div style="flex:1;font-size:25pt;font-weight:500">{hc(c)}</div>'+'<i style="width:8mm;height:8mm;border:.6mm solid #18233f;flex:none"></i>'*3+'</div>' for i,c in enumerate(v['oku'],1))+'</div>')
    else:
        ekle('Okudum, anladım','Okuduğunu Anlama','<h1>Okudum, Anladım</h1><p class="yo">Soruları metne göre cevaplayalım.</p><div class="doldur">'+''.join(f'<div class="sr"><div class="no" style="flex:none">{i}</div><div><p>{x}</p>{sat(2,v.get("sh",12))}</div></div>' for i,x in enumerate(v['soru'],1))+'</div>')
    ks=v['kart'];c4=['#c8283c','#0a7f94','#d96400','#6b2aa0'];r1=s==1
    ekle('Anlamını Bul · Oyun kartları','Kelime Oyunu',f'<h1>Anlamını Bul</h1><p class="yo">{v["kyo"]}</p><div class="kart" style="grid-template:repeat(4,minmax(0,1fr))/repeat(2,minmax(0,1fr))">'+''.join(f'<div><div class="kc" style="--c:{c4[(i//2+i)%4]}"><div class="w">{k}</div>'+(W(KEL[k][0]) if KEL[k][0] and s<3 else '')+('' if r1 else (f'<div class="y"><b>Söyleme</b> {" · ".join(KEL[k][1])}</div>' if s==2 else f'<div style="flex:1;display:grid;align-content:space-evenly;text-align:center;font-size:15pt;line-height:1.22;font-weight:600"><span style="font-size:12pt;color:#c8283c;font-weight:700">Bunları söyleme</span>'+''.join(f'<span>{x}</span>' for x in KEL[k][1])+'</div>'))+'</div></div>' for i,k in enumerate(ks))+'</div>')
    if s>1:
        ekle('Kelimeler ve anlamları','Söz Varlığı','<h1>Kelimeler ve Anlamları</h1><p class="yo">Kelimenin numarasını anlamının karesine yaz.</p><div class="es" style="flex:none;row-gap:3.4mm">'+''.join(f'<div class="sol"><b>{i}</b>{x}</div><div class="sag"><i></i>{ANL[y]}</div>' for i,(x,y) in enumerate(zip(es,sg),1))+f'</div><div class="doldur"><p class="yo" style="text-align:left;font-weight:700;padding-top:2mm">{v["cum"]}</p>{sat(4,13)}</div>')
    if s==1:
        ekle('Hatırlatmaca','Kelime Oyunu','<h1>Hatırlatmaca</h1><p class="yo">Üç kelimeyi dinle. Sana neyi hatırlattı, karesini boya.</p><div class="doldur">'+''.join(f'<div class="sr" style="align-items:center"><div class="no" style="flex:none">{i}</div><div class="res3" style="margin:0">'+''.join(f'<div style="height:35mm"><i></i>{W(r)}</div>' for r in rs)+'</div></div>' for i,(x,rs) in enumerate(v['hat'],1))+'</div>')
    else:
        ekle('Hatırlatmaca','Kelime Oyunu','<h1>Hatırlatmaca</h1><p class="yo">Üç kelime sana hangi kelimeyi hatırlatıyor? Kutulara yaz.</p><div class="doldur">'+''.join(f'<div class="ht"><div class="no">{i}</div><div class="ip">{" · ".join(x)}</div><div class="kr" style="width:{len(max((c for _,c in v["hat"]),key=len))*11.4+1}mm">'+'<i></i>'*len(c)+'</div></div>' for i,(x,c) in enumerate(v['hat'],1))+f'</div><div class="kutu" style="display:flex;align-items:center;justify-content:space-between;gap:5mm"><p class="b" style="font-size:15.5pt;line-height:1.35">Sarı kutuları yukarıdan aşağıya oku.<br>Gizli kelimeyi yaz.</p><div class="kr">'+'<i style="background:#ffd24d;width:13mm;height:14mm"></i>'*len(v['hat'])+'</div></div>')
    ekle('Canlandıralım','Drama',f'<h1>Canlandıralım</h1>'+v['dram'](W,s))
    for t,g in((1,('dede','bogac','boga')),(2,('tepegoz','dumrul','banu'))):
        nm={'dede':'Dede Korkut','bogac':'Boğaç Han','boga':'Boğa','tepegoz':'Tepegöz','dumrul':'Deli Dumrul','banu':'Banu Çiçek'}
        ekle(f'Çubuk kuklalar {t}','El İşi',f'<h1>Çubuk Kuklalar</h1><p class="yo">Boyu boyunca kes, arkasına çubuk yapıştır.</p>'.replace('Boyu boyunca','Beyaz kenarından')+'<div style="flex:1;display:grid;grid-template:1fr 1fr/1fr 1fr;justify-items:center;align-items:center;gap:2mm">'+''.join(f'<div style="text-align:center;{"grid-column:1/3" if i==2 else ""}"><img style="height:93mm;max-width:88mm;margin:auto" src="{u("w_p_"+k+".webp")}"></div>' for i,k in enumerate((g[0],g[1],g[2]) if t==1 else (g[1],g[2],g[0])))+'</div>')
    ekle(v['yz'][0],'Yazma' if s>1 else 'Resim',f'<h1>{v["yz"][0]}</h1><p class="yo">{v["yz"][1]}</p>'+(f'<div style="flex:1;border:1mm solid {d};border-radius:5mm"></div><p class="yo b">Hikâyemin adı</p>{sat(1,13)}' if s==1 else f'<div style="height:{v["yz"][2]}mm;border:1mm solid {d};border-radius:5mm;display:flex;align-items:center;justify-content:space-between;padding:3mm 5mm;flex:none">{v["yz"][3](W)}</div><div class="doldur">{sat(v["yz"][4],12)}</div>'))
    ekle('Boyama','Boyama',f'<h1 style="font-size:34pt;color:#fff;-webkit-text-stroke:.6mm #18233f;letter-spacing:1.5mm">{v["boy"]}</h1><div style="flex:1;min-height:0;display:grid;place-items:center"><img style="height:213mm;max-width:174mm" src="{u(f"b{s}.png")}"></div>')
    lb=(lambda:f'<div style="padding:7mm;display:flex"><div style="flex:1;border:1.5mm solid {d};border-radius:6mm;padding:5mm 7mm;display:flex;flex-direction:column;justify-content:space-between"><p style="text-align:center;font-size:20pt;font-weight:800;color:{d}">1. Dönem Sergimiz</p>'+''.join(f'<div style="display:flex;align-items:flex-end;gap:3mm;font-size:14.5pt;font-weight:600"><span>{x}</span><div class="sat" style="flex:1;height:10mm"></div></div>' for x in v['etk'])+'</div></div>')
    ekle('Sergi etiketleri','Dönem Sonu Sergisi',f'<h1>Sergi Etiketleri</h1><p class="yo">Kes, dönem boyunca yaptığın en güzel çalışmanın altına as.</p><div class="et">{lb()}{lb()}</div>')
    ekle('Neler öğrendim','Değerlendirme','<h1>Neler Öğrendim</h1>'+v['deg'](W,s,sat))
    for i,h in enumerate(HRF):
        c=CR[i%6]
        if s==1: g='<div style="flex:1;display:grid;grid-template:repeat(2,1fr)/repeat(2,1fr);gap:4mm">'+f'<div style="border:.8mm solid {c};border-radius:4mm;display:flex;flex-direction:column;justify-content:flex-end;padding:3mm 5mm"><div class="sat" style="height:13mm;margin-bottom:3mm"></div></div>'*4+'</div>'
        else: g=f'<table><tr><th style="width:30%">Kelime</th><th style="width:35%">Anlamı</th><th>Cümlem</th></tr>'+'<tr><td></td><td></td><td></td></tr>'*(8 if s==2 else 10)+'</table>'
        ekle(f'Kelime Defterim · {h[0]}','Kelime Defterim',f'<div class="df" style="--c:{c}"><div class="dh">{h[0]}{h[1]}</div>{g}</div>')
    ekle('Meslektaşlarıma','Not',f'<div class="doldur" style="font-size:17pt;line-height:1.55;justify-content:space-evenly"><h1>Değerli Meslektaşlarım,</h1><p>Bu seti sınıflarınızda gönül rahatlığıyla kullanabilirsiniz. Her sayfayı kendi sınıfımı düşünerek hazırladım, işinize yararsa ne mutlu bana.</p><p>Paylaşırken kaynak olarak Dijital Öğretmen’i belirtir, Instagram’da @snfn_ogretmeni hesabımı etiketlerseniz çok sevinirim.</p><p>Gözünüze takılan bir hata olursa yazın, hemen düzelteyim.</p><p>İyi çalışmalar dilerim.</p><p class="v" style="text-align:right">Hasan Tutuş</p><div style="text-align:center"><img style="width:48mm;margin:auto" src="{QR}"><p class="b" style="font-size:14pt">Kare kodu okutun, Instagram sayfama gidin.</p></div></div>')
    return P,ad
if __name__=='__main__':
    import json
    with sync_playwright() as p:
        br=p.chromium.launch()
        for s in [int(x) for x in sys.argv[1:]] or [1,2,3,4]:
            P,ad=yap(s);h=f'<!doctype html><html lang="tr"><meta charset="utf-8"><style>{fnt}{CSS}</style><body>{"".join(P)}</body></html>'
            open(f'set{s}.html','w').write(h);pg=br.new_page();pg.goto(f'file:///home/claude/dz/set{s}.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(600)
            t=pg.evaluate('''()=>[...document.querySelectorAll('.a4')].map((a,i)=>{const c=a.querySelector('.ic');if(!c)return 0;const k=c.getBoundingClientRect();let m=0,x=0;c.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();m=Math.max(m,r.bottom-k.bottom+20);x=Math.max(x,r.right-k.right+28)});c.querySelectorAll('.kc').forEach(e=>{if(e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1)m=99});return [i+1,Math.round(m),Math.round(x)]}).filter(r=>r&&(r[1]>0.9||r[2]>1.5))''')
            print(s,len(P),'tasma',t,'cevap',V[s].get('cev'));pg.pdf(path=f'set{s}.pdf',prefer_css_page_size=True,print_background=True);json.dump(ad,open(f'set{s}.json','w'),ensure_ascii=False);pg.close()
