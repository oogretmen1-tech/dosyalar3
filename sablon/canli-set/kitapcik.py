import base64,os,re,sys,json
from playwright.sync_api import sync_playwright
R='#d9480f';KO='#8f2c05';AC='#ffe9e0'
TR,YS,MV,MR,KR,PE='#e06a00','#1f9148','#1f6fd6','#7a3fc4','#dc2f34','#0e8a8a'
IZ=set('anetilokurımüsöydzçb')
OG=[]            # bütün öğrenci metni (denetim)
SAY=[0]
def S(t):
    OG.append((SAY[0],re.sub('<[^>]+>','',t)));return t
def u(f):
    p='im/'+f
    return "data:image/%s;base64,"%f.split('.')[-1].replace('jpg','jpeg')+base64.b64encode(open(p,'rb').read()).decode()
fnt=open('im/meb-okul-yazisi.css').read()
def k(w,c=KR): return re.sub('([bB])',rf'<i class="h" style="color:{c}">\1</i>',S(w))   # b kırmızı
def vur(w,h,c=KR): S(w);return re.sub(h,f'<i class="h" style="color:{c}">{h}</i>',w,flags=re.I) if h in w else w
OKS='<svg class="ok" viewBox="0 0 34 16"><path d="M2 8h26M21 2l8 6-8 6" fill="none" stroke="#5b6577" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ASG='<svg class="asg" viewBox="0 0 16 22"><path d="M8 2v15M2 12l6 7 6-7" fill="none" stroke="#5b6577" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def satir(h=13): return f'<svg style="display:block;height:{h}mm;width:100%" viewBox="0 0 100 100" preserveAspectRatio="none"><rect x="0" y="50" width="100" height="47" fill="#dff0fb"/>'+''.join(f'<line x1="0" x2="100" y1="{y}" y2="{y}" stroke="{c}" stroke-width="1.5" vector-effect="non-scaling-stroke"/>' for y,c in((3,'#2b6cb0'),(50,'#d64545'),(97,'#2b6cb0')))+'</svg>'
css=f'''*{{box-sizing:border-box;margin:0;padding:0}}@page{{size:A4;margin:0}}html,body{{background:{R}}}body{{color:#0b1526;font-family:OkulYazisi;font-weight:500}}i{{font-style:normal}}.h{{font-weight:600}}
.a4{{width:210mm;height:297mm;background:{R};position:relative;page-break-after:always;overflow:hidden}}
.ic{{position:absolute;left:6.2mm;right:6.2mm;top:6.2mm;bottom:6.2mm;background:#fff;border-radius:5mm;padding:5mm 5.5mm 9.4mm;display:flex;flex-direction:column;gap:2.8mm}}
.alt{{position:absolute;bottom:8.6mm;left:0;right:0;text-align:center;color:{KO};font-size:13px;font-weight:600}}.alt b{{position:absolute;right:12mm;font-size:16px;top:-1mm}}
.bas{{display:flex;align-items:center;gap:4mm;border-bottom:1mm solid {R};padding-bottom:2mm}}.bas b{{background:{R};color:#fff;font-size:25px;font-weight:700;border-radius:3mm;min-width:13mm;text-align:center;padding:1mm 2mm}}.bas h1{{font-size:35px;font-weight:800;color:{R};line-height:1.15;white-space:nowrap}}.bas span{{margin-left:auto;display:flex;gap:1.6mm;align-items:center;font-size:14.5px;font-weight:600;color:{KO};white-space:nowrap}}.bas u{{width:6.4mm;height:6.4mm;border:.7mm solid {R};border-radius:1.5mm}}
.y{{font-size:18.5px;font-weight:500;background:{AC};border-radius:3mm;padding:1.8mm 4mm;line-height:1.38}}.y b{{font-weight:700;color:{R}}}
.gb{{display:flex;align-items:center;font-size:20px;font-weight:700;color:#fff;border-radius:3mm;padding:.8mm 4mm}}
.k{{width:6.6mm;height:6.6mm;border:.7mm solid #0b1526;border-radius:1.5mm;flex:none;display:inline-block;background:#fff}}
.ok{{width:8.5mm;height:4mm;flex:none}}.asg{{width:4.5mm;height:6mm}}
.no{{width:8.6mm;height:8.6mm;border-radius:2.4mm;background:{R};color:#fff;font-size:19px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none}}
.gr{{display:grid;gap:3mm;grid-auto-rows:minmax(0,1fr)}}.f1{{flex:1;min-height:0}}
.og{{font-size:12.5px;line-height:1.4;border-top:.3mm solid #cfd6e0;padding-top:1.4mm}}
.im{{display:block;margin:0 auto;border-radius:5mm;border:1mm solid #1d2b44;object-fit:cover;max-width:100%}}
'''
S_=[]
def sayfa(no,bas,ic,oku=True,ek='',hp=35):
    sag='<span>Okudukça boya <u></u><u></u><u></u></span>' if oku else (f'<span>{ek}</span>' if ek else '')
    S_.append((no,f'<section class="a4"><div class="ic"><div class="bas"><b>{no-1}</b><h1 style="font-size:{hp}px">{bas}</h1>{sag}</div>{ic}</div><div class="alt">Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org<b>{no}</b></div></section>'))
def y(t): return f'<p class="y">{t}</p>'
def gb(t,c): return f'<div class="gb" style="background:{c}">{t}</div>'
def img(ad,alternatif,stil,cls='im'):
    if os.path.exists('im/'+ad): return f'<img class="{cls}" src="{u(ad)}" style="{stil}">'
    return f'<div class="{cls}" style="{stil};background:repeating-linear-gradient(45deg,#ffe9e0 0 9mm,#ffd9c9 9mm 18mm);display:flex;align-items:center;justify-content:center;text-align:center;font-size:30px;font-weight:700;color:{KO};width:100%"><span>Resim bekleniyor<br>{alternatif}</span></div>'

# 1 ---------- kapak
GR=[('1. grup','Aa Nn Ee Tt İi Ll'.split(),1),('2. grup','Oo Kk Uu Rr Iı Mm'.split(),1),('3. grup','Üü Ss Öö Yy Dd Zz'.split(),1),('4. grup',['Çç','Bb','','',''],0)]
css+=f'''.gt{{display:grid;gap:1.7mm;justify-content:center}}.gt>div{{display:flex;gap:1.7mm;align-items:center}}.gt em{{font-style:normal;background:{R};color:#fff;font-size:17px;font-weight:700;border-radius:2.2mm;width:22mm;text-align:center;line-height:9.6mm}}.gt s{{text-decoration:none;border:.5mm solid #c9a596;border-radius:2.2mm;width:14.4mm;height:10mm;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:600;position:relative}}.gt s.bo{{border:.5mm dashed #d9b7a8}}.gt s.ye{{border:.9mm solid {KR};color:{KR};background:#fff0ee}}.gt q{{quotes:none;background:{YS};color:#fff;font-size:14.5px;font-weight:700;border-radius:9mm;width:29mm;text-align:center;line-height:8mm}}.gt q.y4{{background:{KR}}}'''
def grup():
    r='<div class="gt">'
    for g,l,t in GR:
        r+=f'<div><em>{g}</em>'+''.join(f'<s class="{"bo" if not x else "ye" if x=="Bb" else ""}">{x}</s>' for x in l)+('<s style="border:0"></s>' if len(l)==5 else '')+(f'<q>tamamlandı</q>' if t else '<q class="y4">yeni ses b</q>')+'</div>'
    return r+'</div>'
S_.append((1,f'''<section class="a4"><div class="ic" style="align-items:center;gap:0;justify-content:space-between;padding:5mm 7mm 9.6mm"><p style="font-size:17px;font-weight:600;letter-spacing:3px;color:{KO}">1. SINIF · İLK OKUMA YAZMA</p>
<div style="display:flex;align-items:center;gap:5mm"><h1 style="font-size:57px;font-weight:800;color:{R};line-height:1.1;white-space:nowrap">Okuma Kitapçığım</h1><b style="background:{MV};color:#fff;font-size:34px;font-weight:800;border-radius:50%;width:19mm;height:19mm;display:flex;align-items:center;justify-content:center;flex:none">17</b></div>
<div style="background:{R};color:#fff;font-size:24px;font-weight:700;border-radius:9mm;padding:1.8mm 9mm">B Sesi · Buse ile Berk bulutlarda okuyor</div>{grup()}
{img('kapak.jpg','Kapak · potanın filesinde okuyan Buse ile Berk','width:184mm;height:134mm')}
<div style="background:{AC};border:.5mm solid {R};border-radius:4mm;padding:2mm 6mm;font-size:18.5px;line-height:1.45;text-align:center;width:100%">Bu kitapçıkta yalnızca öğrendiğimiz 20 harf var. Yeni sesimiz <b style="color:{KR}">b</b> ile hece hece, kelime kelime ilerliyor, sonunda metinleri okuyoruz.</div>
<div style="display:flex;justify-content:space-between;width:100%;font-size:19px;font-weight:600"><span>Adı Soyadı <span style="display:inline-block;width:72mm;border-bottom:.5mm solid #0b1526"></span></span><span>Sınıfı <span style="display:inline-block;width:32mm;border-bottom:.5mm solid #0b1526"></span></span></div></div><div class="alt">Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org<b>1</b></div></section>'''))
SAY[0]=1;S('Buse ile Berk bulutlarda okuyor')

# 2 ---------- harfler
SAY[0]=2
css+=f'''.hs{{display:grid;grid-template-columns:repeat(8,1fr);gap:2mm}}.hs b{{font-size:37px;font-weight:600;border:.8mm solid;border-radius:3mm;text-align:center;line-height:15mm;height:15.6mm}}
.cf{{display:flex;align-items:center;justify-content:center;gap:2.5mm;border:.8mm solid;border-radius:3.5mm;font-size:34px;font-weight:500}}'''
U='aeıioöuü'
def hece8(f,c): return '<div class="hs">'+''.join(f'<b style="border-color:{c};color:#0b1526">{k(f(v))}</b>' for v in U)+'</div>'
cift=[('al','bal'),('iz','biz'),('ot','bot'),('oy','boy'),('ez','bez'),('en','ben'),('elli','belli'),('atı','batı'),('aba','baba')]
sik=['bir','bu','ben','biz','bana','bizi','böyle','biraz']
sayfa(2,'Harflerimizi hatırlayalım',grup()+gb('b ile heceler',TR)+hece8(lambda v:'b'+v,TR)+hece8(lambda v:v+'b',YS)+gb('Başa b gelince yeni kelime',MV)+'<div class="gr f1" style="grid-template-columns:repeat(3,minmax(0,1fr))">'+''.join(f'<div class="cf" style="border-color:{MV};font-size:33px;gap:2mm">{S(a)}{OKS}<span>{k(b)}</span></div>' for a,b in cift)+'</div>'+gb('Çok okuyacağımız kelimeler, bir bakışta tanıyalım',MR)+'<div class="gr" style="grid-template-columns:repeat(4,minmax(0,1fr));gap:2.4mm">'+''.join(f'<div class="cf" style="border-color:{MR};height:15mm;font-weight:600">{S(w)}</div>' for w in sik)+'</div>',hp=31)

# 3 ---------- hece tablosu
SAY[0]=3
css+=f'''.ht{{display:grid;grid-template-columns:19mm repeat(8,1fr);border:.8mm solid {R};border-radius:4mm;overflow:hidden}}.ht>*{{display:flex;align-items:center;justify-content:center;font-size:30px;min-height:0}}.ht .t{{background:{R};color:#fff;font-weight:700;font-size:27px}}.ht .s{{background:#ffd5c4;font-weight:700;color:{KO}}}.ht .c1{{background:#fff4ee}}'''
t='<div class="ht" style="flex:1.5;min-height:0;grid-template-rows:10mm repeat(6,1fr)"><div class="t"></div>'+''.join(f'<div class="t">{v}</div>' for v in U)
for r,s in enumerate('lnrtyz'): t+=f'<div class="s">b · {s}</div>'+''.join(f'<div class="c{r%2}"><span>{k("b"+v+s)}</span></div>' for v in U)
t+='</div>'
ort=[('ab','la'),('kab','lo'),('tab','lo'),('seb','ze'),('kib','rit'),('teb','rik')]
sayfa(3,'Hece tablosu',y('Satırları soldan sağa, sonra yukarıdan aşağı oku.')+t+gb('b hecenin sonunda',YS)+'<div class="gr f1" style="grid-template-columns:repeat(2,minmax(0,1fr));gap:2.6mm 4mm">'+''.join(f'<div class="cf" style="border-color:{YS};justify-content:space-between;padding:0 4mm;font-size:30px;white-space:nowrap"><span>{k(a)} + {S(b)}</span>{OKS}<span style="background:#e2f5e8;border-radius:2.5mm;padding:0 4mm;min-width:33mm;text-align:center">{k(a+b)}</span></div>' for a,b in ort)+'</div>')

# 4 ---------- hece catma
SAY[0]=4
css+='''.hc{display:flex;align-items:center;justify-content:space-between;border:.8mm solid;border-radius:3.5mm;padding:0 3mm}.hc .p{display:flex;gap:1.2mm;align-items:center}.hc .p b{color:#fff;font-size:27px;font-weight:600;border-radius:2.4mm;padding:0 2.6mm;line-height:10.6mm}.hc .w{font-size:31px;font-weight:600}.uz .hc{padding:0 2mm}.uz .hc .p{gap:.6mm}.uz .hc .p b{font-size:22.5px;padding:0 1.6mm}.uz .hc .w{font-size:25px}.uz .ok{width:5.5mm}'''
REN=[MV,KR,'#22304a',YS]
def hc(l,c,n,fl,kl=''):
    r=f'<div class="gr {kl}" style="flex:{fl};grid-template-columns:repeat({n},minmax(0,1fr));gap:2.2mm 3.4mm">'
    for x in l:
        p=x.split();S(x);S(''.join(p))
        r+=f'<div class="hc" style="border-color:{c}"><div class="p">'+''.join(f'<b style="background:{REN[i]}">{h}</b>' for i,h in enumerate(p))+f'</div>{OKS}<span class="w">'+''.join(f'<i style="color:{REN[i]}">{h}</i>' for i,h in enumerate(p))+'</span></div>'
    return r+'</div>'
sayfa(4,'Heceleri birleştirelim',y('Parçaları ayrı ayrı oku, sonra hiç durmadan birleştir.')+gb('Üç sesli heceler',TR)+hc(['ba l','bu z','bo t','bi r','be z','bo y','be l','ba k'],TR,2,1)+gb('İki heceli kelimeler',YS)+hc(['ba lık','bu lut','bı yık','bi don','ço ban','çor ba','so ba','be bek'],YS,2,1)+gb('Üç ve dört heceli kelimeler',MR)+hc(['a ra ba','ke le bek','ba lık çı','sa bun luk'],MR,2,.5,'uz')+hc(['am bu lans','ka la ba lık','a yak ka bı','buz do la bı'],MR,2,.5,'uz'))

# 5 ---------- dikey
SAY[0]=5
css+='''.dk{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:3mm}.dk>div{border:.9mm solid;border-radius:4mm;overflow:hidden;display:flex;flex-direction:column}.dk h3{color:#fff;font-size:18px;font-weight:700;text-align:center;line-height:8mm}.dk .r{height:22mm;display:flex;align-items:flex-end;justify-content:center;overflow:hidden}.dk .r img{width:33mm;display:block}.dk p{flex:1;display:flex;align-items:center;justify-content:space-between;padding:0 3.4mm;font-size:29px;border-top:.3mm solid #d5dbe5;line-height:1}'''
DK=[('tilki',TR,'2 harfli',['b'+v for v in U]),('tavsan',MV,'2 harfli',[v+'b' for v in U]),('ayi',YS,'3 harfli','bal bel bil bol bul bak bat böl'.split()),('kuzu',MR,'3 harfli','bir ben biz bin boy bot buz bez'.split())]
DW=[(TR,4,'soba baba abla bere bina boya boru bura'.split()),(MV,5,'balık bulut biber tabak bebek kabak bıyık sabun'.split()),(YS,6,'bardak bayrak balkon otobüs badana bayram birlik tablet'.split()),(MR,7,'kelebek balıkçı bulutlu bademli sabunlu benekli bezelye bisikle'.split())]
DW[3][2][-1]='balıklı'
for c,n,l in DW: assert all(len(w)==n for w in l),(n,[w for w in l if len(w)!=n])
sayfa(5,'Dikey okuma',y('Şeritleri <b>yukarıdan aşağı</b> oku. Okuduğun satırın kutusunu işaretle.')+'<div class="dk" style="flex:1.18">'+''.join(f'<div style="border-color:{c}"><div class="r"><img src="{u(a+".png")}"></div><h3 style="background:{c}">{b}</h3>'+''.join(f'<p><span>{k(w)}</span><u class="k"></u></p>' for w in l)+'</div>' for a,c,b,l in DK)+'</div><div class="dk f1">'+''.join(f'<div style="border-color:{c}"><h3 style="background:{c}">{n} harfli</h3>'+''.join(f'<p style="font-size:{29 if n<6 else 27.5 if n==6 else 26}px;padding:0 2.2mm 0 2.6mm"><span>{k(w)}</span><u class="k"></u></p>' for w in l)+'</div>' for c,n,l in DW)+'</div>')

# 6 ---------- b mi d mi
SAY[0]=6
css+='''.bd{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4mm}.bd>div{border:1mm solid;border-radius:4mm;display:flex;align-items:center;gap:5mm;padding:1mm 5mm;font-size:20.5px;line-height:1.4}.bd b{font-size:92px;line-height:1;font-weight:600}'''
ikiz=[('bal','dal'),('biz','diz'),('bil','dil'),('bar','dar'),('boy','doy'),('bere','dere'),('beri','deri'),('boldu','doldu'),('budak','dudak')]
def bd(w,ilk=None): S(w);return re.sub('([bB])',rf'<i class="h" style="color:{KR}">\1</i>',re.sub('([dD])(?![^<]*>)',rf'<i class="h" style="color:{MV}">\1</i>',w)) if 0 else ''.join(f'<i class="h" style="color:{KR}">{c}</i>' if c in 'bB' else f'<i class="h" style="color:{MV}">{c}</i>' if c in 'dD' else c for c in w)
seri=['ba da be de bi di bo do'.split(),'du bu dı bı dö bö dü bü'.split(),'bad dab bod dob bud dub bed deb'.split()]
cum=['Dedem bidonu boyadı.','Buse dalda badem buldu.','Bardakta buz dondu.','Bodrumdan iki bidon aldık.','Bebek birden dudak büktü.']
sayfa(6,'b mi, d mi',f'<div class="bd"><div style="border-color:{KR};background:#fff3f2"><b style="color:{KR}">b</b><span>Soldan bakınca önce <b style="font-size:inherit;color:{KR}">çizgiyi</b>, sonra göbeği görürüz.</span></div><div style="border-color:{MV};background:#eff6ff"><b style="color:{MV}">d</b><span>Soldan bakınca önce <b style="font-size:inherit;color:{MV}">göbeği</b>, sonra çizgiyi görürüz.</span></div></div>'+gb('Bir harf değişti, kelime değişti',TR)+'<div class="gr" style="flex:1.1;grid-template-columns:repeat(3,minmax(0,1fr))">'+''.join(f'<div class="cf" style="border-color:{TR};gap:2.2mm;font-size:29.5px"><span>{bd(a)}</span><i style="width:1mm;height:8mm;background:#c9ced8;border-radius:1mm"></i><span>{bd(b)}</span></div>' for a,b in ikiz)+'</div>'+gb('Hiç durmadan oku',YS)+'<div class="gr" style="flex:.95">'+''.join(f'<div class="cf" style="border-color:{YS};justify-content:space-between;padding:0 6mm;font-size:35px;font-weight:600">'+''.join(f'<span>{S(w)}</span>' for w in l)+'</div>' for l in seri)+'</div>'+gb('Cümlede ikisi birlikte',MR)+'<div class="gr" style="flex:1.45;gap:2.2mm">'+''.join(f'<div class="cf" style="border-color:{MR};justify-content:space-between;padding:0 5mm;font-size:30px"><span>{bd(c)}</span><u class="k"></u></div>' for c in cum)+'</div>')

# 7 ---------- heceden kelimeye
SAY[0]=7
css+='''.hk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:1fr 1fr;gap:3.5mm}.hk>div{border:1mm solid;border-radius:4.5mm;overflow:hidden;display:flex;flex-direction:column;align-items:center}.hk h3{color:#fff;font-size:46px;font-weight:700;width:100%;text-align:center;line-height:1.3}.hk p{flex:1;display:flex;align-items:center;font-size:33px;width:100%;justify-content:center;border-top:.3mm solid #d5dbe5}'''
HK=[('ba',TR,'baba bana badem bakır balina'),('bi',YS,'bina biber bilek bizim bidon'),('bu',MV,'bulut burun buket bura burada'),('bak',MR,'bakla bakkal tabak kabak bakmadı'),('bek',KR,'bekle bekçi bebek kelebek beklemek'),('bul',PE,'buldu bulduk bulmak kabul İstanbul')]
HK[2]=('bu',MV,'bulut burun buket budak burada')
sayfa(7,'Heceden kelimeye',y('Üstteki heceyi oku. Aşağıdaki kelimelerde onu renkli göreceksin.')+'<div class="hk f1">'+''.join(f'<div style="border-color:{c}"><h3 style="background:{c}">{S(h)}</h3><div style="height:8mm;display:flex;align-items:center">{ASG}</div>'+''.join(f'<p><span>{vur(w,h,c)}</span></p>' for w in l.split())+'</div>' for h,c,l in HK)+'</div>')

# 8 ---------- merdiven
SAY[0]=8
css+='''.mr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(3,minmax(0,1fr));gap:3.5mm}.mr>div{border:1mm solid;border-radius:4.5mm;position:relative;padding:2mm 2mm 2mm 3mm;display:flex;flex-direction:column;justify-content:space-between}.mr img{position:absolute;right:3mm;top:3mm;width:27mm;height:24mm;object-fit:contain}.mr p{display:flex;align-items:center;gap:2mm;font-size:27px;line-height:1;white-space:nowrap}.mr p:before{content:"";flex:none;width:1.3mm;height:9.6mm;border-radius:1mm;background:var(--c)}'''
MD=[('balik',TR,['balık','çı','lar','ımız','dan']),('bulut',MV,['bulut','lar','da','ki','ler']),('araba',KR,['araba','mız','da','ki','ler']),('kelebek',MR,['kelebek','ler','im','iz','i']),('bardak',YS,['bardak','ta','ki','ler','in']),('sabun',PE,['sabun','la','dı','k','larım'])]
r=''
for a,c,p in MD:
    r+=f'<div style="border-color:{c};--c:{c}"><img src="{u(a+".png")}">';w=''
    for i,e in enumerate(p):
        r+=f'<p style="margin-left:{i*2.3:.1f}mm"><span>{w}<i class="h" style="color:{c}">{e}</i></span><u class="k"></u></p>';w+=e;S(w)
    r+='</div>'
sayfa(8,'Kelime merdivenleri',y('Yukarıdan aşağı in. Kelime her basamakta ek alıyor, yeni ek renkli.')+f'<div class="mr f1">{r}</div>')

# 9 ---------- tablo
SAY[0]=9
css+='''.kt{display:grid;grid-template-columns:9mm .62fr .78fr .95fr 1.1fr 1.6fr 12mm;border:1mm solid #d9480f;border-radius:4.5mm;overflow:hidden}.kt>*{display:flex;align-items:center;justify-content:center;font-size:31px;border-top:.3mm solid #f0c8b6}.kt .b{background:#d9480f;color:#fff;font-size:17px;font-weight:700}.kt .z{background:#fff4ee}'''
KT=['bal soba bebek tablet bezelye','bot boru bidon kibrit barınak','bez bere çoban balkon ambulans','bin bina çorba bayram bisiklet','boy abla bakır baraka ayakkabı','buz boya burun badana buzdolabı','bel biri bilet tebrik basketbol','bir batı biber burada kalabalık']
sayfa(9,'B sesi kelime tablosu',y('Satırı soldan sağa oku. Kelimeler sağa doğru uzuyor.')+'<div class="kt f1" style="grid-template-rows:8mm repeat(8,1fr)">'+''.join(f'<div class="b">{x}</div>' for x in ['','3 harf','4 harf','5 harf','6 harf','7 ve daha çok','']) +''.join(f'<div class="{"z" if i%2 else ""}" style="font-size:18px;font-weight:700;color:{R}">{i+1}</div>'+''.join(f'<div class="{"z" if i%2 else ""}" style="color:{c}">{S(w)}</div>' for w,c in zip(l.split(),['#c92127','#1558b0','#14733a','#9a5200','#5b2aa6']))+f'<div class="{"z" if i%2 else ""}"><u class="k"></u></div>' for i,l in enumerate(KT))+'</div>')
for l in KT: assert [len(w) for w in l.split()][:4]==[3,4,5,6] and len(l.split()[4])>6,l

# 10 --------- zincir
SAY[0]=10
ZN=['bal bel bil bir kir kar','bot boy bay bal dal dil','buz biz diz dil bil bel','bere dere dede dedi yedi yeni','soba soda sona sana bana bina','tabak kabak kazak kızak kızar kazar']
css+='''.zn{display:flex;align-items:center;justify-content:space-between;border:1mm solid;border-radius:4.5mm;padding:0 3mm}.zn b{font-size:33px;font-weight:500;border-radius:3mm;padding:0 2mm;line-height:19mm;flex:1;min-width:0;text-align:center}.zn{gap:.7mm;padding:0 2mm}.zn .ok{width:3.9mm}.zn .k{margin-left:1mm}.zn .no{margin-right:1mm}'''
r=''
for i,l in enumerate(ZN):
    c=[TR,YS,MV,MR,KR,PE][i];w=l.split();r+=f'<div class="zn f1" style="border-color:{c}"><span class="no" style="background:{c}">{i+1}</span>'
    for j,x in enumerate(w):
        S(x);h=x
        if j:
            d=[q for q in range(len(x)) if x[q]!=w[j-1][q]];assert len(d)==1 and len(x)==len(w[j-1]),(x,w[j-1])
            h=x[:d[0]]+f'<i class="h" style="color:{c};font-weight:700">{x[d[0]]}</i>'+x[d[0]+1:]
        r+=(OKS if j else '')+f'<b style="background:{c}1f;{"font-size:24.8px;padding:0" if len(x)>4 else f"padding:0;font-size:{33 if len(x)==3 else 28.5}px"}">{h}</b>'
    r+='<u class="k"></u></div>'
sayfa(10,'Bir harf değişti',y('Her adımda yalnızca <b>bir harf</b> değişiyor. Önce yavaş, sonra hızlı oku.<br><b>Amacımız</b> tahmin etmeden, her harfe bakarak okumak.')+r)

# 11 --------- dikkatli gözler
SAY[0]=11
css+='''.dg{display:grid;grid-template-columns:31mm repeat(5,1fr);align-items:center;border:1mm solid;border-radius:4.5mm;overflow:hidden;font-size:28px;text-align:center}.dg .g{height:100%;display:flex;align-items:center;justify-content:center;border-right:.6mm solid #e3e7ee}.dg img{width:25mm;height:22mm;object-fit:contain}'''
DG=[('balik','balık','balta balık bakır balık kalın'),('bulut','bulut','bulut bulur buruk bulut bütün'),('araba','araba','arada araba baraka araba arama'),('bebek','bebek','benek bebek börek bilek bebek'),('biber','biber','biber biter birer biber bilir'),('tabak','tabak','kabak tabak tarak taban tabak'),('sabun','sabun','saban sabun salon sorun sabun'),('bardak','bardak','bardak bardan bayrak bardak barınak')]
DG[7]=('bardak','bardak','bardak budak bayrak bardak barakа'.replace('а','a'))
r=''
for i,(a,h,l) in enumerate(DG):
    assert l.split().count(h)==2,l
    r+=f'<div class="dg f1" style="border-color:{[TR,MV,KR,YS][i%4]}"><div class="g"><img src="{u(a+".png")}"></div>'+''.join(f'<span>{S(w)}</span>' for w in l.split())+'</div>'
sayfa(11,'Dikkatli gözler',y('Resmin adını söyle. Adı satırda <b>iki kere</b> yazıyor, bul, çevresini çiz.')+r,ek='resim · kelime',oku=False)

# 12 --------- resme uyan cümle
SAY[0]=12
css+='''.ru{display:grid;grid-template-columns:70mm 1fr;gap:4mm;border:1mm solid;border-radius:4.5mm;padding:2mm;align-items:stretch}.ru>div:first-child{position:relative;border-radius:3mm;overflow:hidden}.ru img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.ru .no{position:absolute;left:1.5mm;top:1.5mm;border:.5mm solid #fff}.ru p{display:flex;align-items:center;justify-content:space-between;gap:3mm;font-size:23px;line-height:1.2;flex:1}.ru p+p{border-top:.3mm solid #d5dbe5}'''
RU=[('metin-basket.jpg','50% 50%',['Buse basket attı, Berk üzüldü.','Berk basket attı, Buse mutlu oldu.','Berk ile Buse bankta oturdu.'],1),('kayikta-balik-cizme.jpg','50% 50%',['Oltaya çizme takıldı, içinden balık çıktı.','Berk ile dedesi denizde yüzdü.','Dedesi uyudu, Berk olta attı.'],0),('bisiklet-baba.jpg','50% 50%',['Buse’nin babası bisiklete bindi.','Buse ile babası otobüs bekledi.','Buse bisiklet sürdü, babası arkada kaldı.'],2),('ham4.jpg','50% 62%',['Buse bütün tabakları kırdı.','Babası tabakları yıkadı, burnu beyaz oldu.','Babası tabaklara çorba koydu.'],1)]
sayfa(12,'Resme uyan cümle',y('Resme bak, üç cümleyi de oku. Resme uyan cümlenin kutusunu boya.')+''.join(f'<div class="ru f1" style="border-color:{[TR,MV,YS,MR][i]}"><div><img src="{u(a)}" style="object-position:{o}"><span class="no">{i+1}</span></div><div style="display:flex;flex-direction:column">'+''.join(f'<p><span>{S(x)}</span><u class="k"></u></p>' for x in l)+'</div></div>' for i,(a,o,l,d) in enumerate(RU)),oku=False,ek='oku · seç')

# 13 --------- hangisi uymuyor
SAY[0]=13
css+='''.hu{display:grid;grid-template-columns:9mm 1fr 22mm 46mm;gap:2.5mm;align-items:center;line-height:1.25;font-size:25.5px;border-bottom:.4mm solid #f0c8b6}.hu img{width:22mm;height:18mm;object-fit:contain}.ob{display:flex;align-items:center;justify-content:space-between;border:.9mm solid;border-radius:3.5mm;padding:0 3.4mm;font-size:25.5px;white-space:nowrap}'''
HU=[('balik','Denizde bir kabak yüzdü.','balık'),('bardak','Babam tabakla su içti.','bardak'),('sabun','Ellerimi bal ile yıkadım.','sabun'),('otobus','Durakta bulut bekledim.','otobüs'),('bere','Karda kafama biber taktım.','bere'),('kelebek','Kırda renkli bir lamba uçtu.','kelebek')]
HU[4]=('bere','Kar yağdı, biber taktım.','bere');HU[4]=('bere','Karda ısınmak için biber taktım.','bere')
orn=f'<div class="hu f1" style="background:{AC};border-radius:3mm 3mm 0 0"><i style="font-size:12.5px;font-weight:700;color:{R}">Örnek</i><span>{S("Babam kahvaltıda").replace("kahvaltıda","") if 0 else ""}{S("Babam")} ekmekle <i style="text-decoration:line-through;text-decoration-color:{KR};text-decoration-thickness:1mm">soba</i> yedi.</span><img src="{u("bal.png")}"><div style="position:relative">{satir(13.5)}<i style="position:absolute;left:3mm;top:4.05mm;font-size:39.5px;line-height:1;color:#7a8599">bal</i></div></div>';S('ekmekle soba yedi. bal')
OB=[('Balık suda yüzer.',1),('Otobüs börek yer.',0),('Kelebek laleye konar.',1),('Bardak masal okur.',0),('Bebek sütünü içer.',1),('Biber ninni söyler.',0)]
sayfa(13,'Hangisi uymuyor',y('Cümlede uymayan kelimenin üstünü çiz. Resmin adını satıra yaz.')+f'<div style="flex:2.5;display:flex;flex-direction:column;border:1mm solid {R};border-radius:4.5mm;padding:0 3mm;min-height:0">{orn}'+''.join(f'<div class="hu f1" {"style=border:0" if i==5 else ""}><span class="no">{i+1}</span><span>{S(c)}</span><img src="{u(a+".png")}"><div>{satir(13.5)}</div></div>' for i,(a,c,_) in enumerate(HU))+'</div>'+gb('Olabilir mi',MR)+y(f'Olabilecek cümlenin kutusunu <b style="color:{YS}">yeşile</b>, olamayacak cümlenin kutusunu <b style="color:{KR}">kırmızıya</b> boya.')+'<div class="gr f1" style="grid-template-columns:repeat(2,minmax(0,1fr));gap:2.4mm 4mm">'+''.join(f'<div class="ob" style="border-color:{MR}"><span>{S(c)}</span><u class="k"></u></div>' for c,_ in OB)+'</div>',oku=False,ek='oku · bul · düzelt')

# 14-15 ------ baklavalar
css+='''.bk{border:1mm solid;border-radius:4.5mm;display:flex;flex-direction:column;justify-content:space-between;align-items:center;padding:2.5mm 2mm;position:relative}.bk p{font-size:25px;line-height:1.1;white-space:nowrap;position:relative;z-index:1}.bk>img{position:absolute;left:4mm;top:4mm;width:38mm;height:30mm;object-fit:contain}.bk .no{position:absolute;right:3mm;top:3mm}.bk p.u{z-index:0;margin:1mm 0 .6mm;color:#fff;font-weight:600;border-radius:9mm;padding:1.2mm 5mm}'''
def bakl(ad,f,ekle):
    # ekle: sırayla yüklemin önüne / cümlenin içine giren kelimeler (en son giren özneye en yakın)
    L=[ad,f'{ad} {f}.'];o=[]
    for e in ekle: o.insert(e[1] if isinstance(e,tuple) else 0,e[0] if isinstance(e,tuple) else e);L.append(f'{ad} {" ".join(o)} {f}.')
    return L+L[-2::-1]
BK=[('topb','Buse','atar',['basket','iki','uzaktan','okulda','bazen'],TR),('balik','Berk','tutar',['balık','büyük',('bir',1),'denizde','dedesiyle'],MV),('bebek','Bebek','uyur',['derin','derin','odasında','ılık','erkenden'],YS),('kelebek','Kelebek','konar',['çiçeklere','sarı','kokulu','kırdaki','yazın'],MR)]
BK[2]=('bebek','Bebek','uyur',['derin','derin','odasında',('ılık',0),'erkenden'],YS)
for s in (0,1):
    SAY[0]=14+s
    r=''
    for q in (0,1):
        a,ad,f,e,c=BK[s*2+q];L=bakl(ad,f,e);m=max(range(len(L)),key=lambda i:len(L[i]))
        r+=f'<div class="bk f1" style="border-color:{c}"><img src="{u(a+".png")}"><span class="no" style="background:{c}">{s*2+q+1}</span>'+''.join(f'<p class="{"u" if i==m else ""}" {f"style=background:{c}" if i==m else ""}>{S(x)}</p>' for i,x in enumerate(L))+'</div>'
    sayfa(14+s,'Okuma baklavaları',y('Önce kim, sonra ne yapıyor. Araya birer kelime girer, aynı yoldan dön.')+r)

# 16 --------- cümleler
SAY[0]=16
CU=['Banu balkonda çorba içti.','Baran bozuk radyoyu onardı.','Beyza büyük bir kutu buldu.','Burak borusunu üç kere öttürdü.','Kübra’nın bluzu bembeyaz.','Betül bardakları tek tek sildi.','Bilal, ablasına bir buket lale aldı.','Çoban, kuzuları ambara aldı.','Buzlar eridi, dere bulandı.','Bakkal bize iki ekmek uzattı.','Balıkçı oltasını denize attı.','Tuba, İstanbul’dan otobüsle döndü.','Bisikletimin arka tekeri bozuldu.','Bebek, annesinin burnunu tuttu.','Bayramda bütün aile bir arada oturdu.','Bizim takım bu maçı aldı.']
css+='''.cu{display:flex;align-items:center;gap:4mm;font-size:30px;padding:0 3mm;border-radius:3mm}.cu:nth-child(even){background:#fff0e9}.cu u{margin-left:auto}'''
sayfa(16,'Cümleleri okuyalım',y('Virgülde kısa dur, noktada dur. Takılmadan okuduğunu işaretle.')+'<div class="f1" style="display:flex;flex-direction:column">'+''.join(f'<div class="cu f1"><span class="no" style="background:{[TR,YS,MV,MR][i//4]}">{i+1}</span>{S(c)}<u class="k"></u></div>' for i,c in enumerate(CU))+'</div>')

# 17-19 ------ düz yazı
css+=f'''.mt{{position:relative;display:flex;align-items:center;justify-content:center}}.mt b{{position:absolute;left:0;background:{R};color:#fff;font-size:25px;font-weight:700;border-radius:3mm;min-width:13mm;text-align:center;padding:1mm 2mm}}.mt h1{{font-size:44px;font-weight:800;color:{R};line-height:1.15}}.mt span{{position:absolute;right:0;border:.5mm solid {R};border-radius:9mm;color:{KO};font-size:15px;font-weight:600;padding:1mm 4mm}}
.m{{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;min-height:0;font-size:26px;line-height:1.5}}.m p{{text-indent:9mm}}.kf{{font-size:15.5px;display:flex;justify-content:space-between;align-items:center}}.kf b{{color:{R};font-weight:700}}.kf u{{display:inline-block;width:5.2mm;height:5.2mm;border:.6mm solid #0b1526;border-radius:1.2mm;vertical-align:-.9mm;margin-right:1.2mm}}'''
ME=[(17,'bulutlar.jpg','Bulutlar',['Buse ile Berk çimlere uzandı, bulutlara baktı. Buse beyaz bir balık buldu. Berk kanatlı bir kelebek buldu. Onların yanında uzun bir tren duruyordu.','Birden bir damla indi, Buse’nin burnuna kondu. Buse bir an durdu, sonra burnunu sildi.','Berk bir Buse’ye, bir bulutlara baktı. Ona sorarsanız bulut da basketbol oynuyordu. Üstelik ilk basketini attı.']),
 (18,'un-bulutu.jpg','Un Bulutu',['Buse ile babası börek açıyordu. Babası unu masaya eledi, Buse maydanozları yıkadı.','Kedileri Tarçın birden masaya atladı. Un beyaz bir bulut oldu, bütün odayı doldurdu. Buse’nin burnu, babasının sakalı bembeyaz oldu.','En çok da Tarçın una bulandı. Yarısı beyaz, yarısı sarı kaldı. O artık iki renkli bir kediydi. Börekler ise tam kararında kızardı.']),
 (19,'bebek-uyumadi.jpg','Bebek Uyumadı',['Minik Bora bir türlü uyumuyordu. Anneleri çok yoruldu. Berk ona yardım etmek istedi.','Berk, minderi Bora’nın yanına koydu. Ona bir ninni söyledi, sonra bir masal okudu. Masal bitti, odada ses kalmadı.','Anneleri odaya baktı. Minderde biri derin derin uyuyordu. Ama uyuyan Berk’ti. Bora ise ayakta ona bakıyordu.'])]
for no,a,b,p in ME:
    SAY[0]=no;S(b)
    S_.append((no,f'<section class="a4"><div class="ic">{img(a,b,"width:172mm;height:129mm")}<div class="mt"><b>{no-1}</b><h1>{b}</h1><span>{no-16}. metin</span></div><div class="m">{"".join(f"<p>{S(x)}</p>" for x in p)}</div><div class="kf"><b>Kime okudum</b>'+''.join(f'<span><u></u>{x}</span>' for x in ['kendime','öğretmenime','anneme','babama','arkadaşıma'])+f'</div></div><div class="alt">Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org<b>{no}</b></div></section>'))

# 20 --------- kısa metinler 2x2
SAY[0]=20
css+='''.km{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:1fr 1fr;gap:4mm}.km>div{border:1mm solid;border-radius:4.5mm;display:flex;flex-direction:column;align-items:center;padding:3mm 2mm;justify-content:space-between;position:relative}.km img{height:29mm;width:54mm;object-fit:contain}.km h2{font-size:35px;font-weight:800;line-height:1.1}.km p{font-size:25px;width:100%;text-align:center;border-top:.3mm solid #d5dbe5;padding-top:2mm;line-height:1.3}.km .no{position:absolute;left:2.5mm;top:2.5mm}.km div div{display:flex;gap:3mm}'''
KM=[('otobus','Otobüs',TR,['Otobüs durakta durdu.','Bir dede otobüse bindi.','Burak yerini ona bıraktı.','Dede ona elma uzattı.']),('bere','Bere',YS,['Ninem bir bere ördü.','Bere bana büyük oldu.','Ablam denedi, ona oldu.','Ninem bana da ördü.']),('ambulans','Ambulans',KR,['Yolda siren sesi duyuldu.','Arabalar kenara çekildi.','Ambulans aradan çıktı.','Doktorlar onu bekledi.']),('balik','Balık',MV,['Balık oltaya takıldı.','Bora onu eline aldı.','Balık çok minikti.','Bora onu suya bıraktı.'])]
sayfa(20,'Okuma metinlerim',y('Resme bak, başlığı ve metni oku. Her okumada bir kutu boya.')+'<div class="km f1">'+''.join(f'<div style="border-color:{c}"><span class="no" style="background:{c}">{i+1}</span><img src="{u(a+".png")}"><h2 style="color:{c}">{S(b)}</h2>'+''.join(f'<p>{S(x)}</p>' for x in l)+'<div><u class="k"></u><u class="k"></u><u class="k"></u></div></div>' for i,(a,b,c,l) in enumerate(KM))+'</div>',oku=False,ek='4 kısa metin')

# 21 --------- oku yap
SAY[0]=21
OY=['Burnunu tut.','Dizine dokun.','Bileklerini tut.','Yere çömel, kalk.','Bir sola bak, bir yere bak.','Bebek ol, emekle.','Ayı ol, yürü.','Bisiklet sür, zilini çal.','Buz ol, donakal.','Kayık ol, iki yana sallan.','Kollarını kaldır, üçe kadar say.','Basket at, yerine otur.']
css+='''.oy{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3.4mm}.oy div{border:.9mm dashed;border-radius:4.5mm;display:flex;align-items:center;gap:4mm;padding:0 4mm;font-size:29px;line-height:1.25}.oy u{margin-left:auto}'''
sayfa(21,'Oku, yap',y('Öğretmenimiz kartın numarasını söyler. Kartı <b>içinden oku</b>, hemen yap.<br><b>Amacımız</b> sessiz okuduğumuzu anlamak.')+'<div class="oy f1">'+''.join(f'<div style="border-color:{[TR,YS,MV,MR,KR,PE][i//2]}"><span class="no" style="background:{[TR,YS,MV,MR,KR,PE][i//2]}">{i+1}</span><span>{S(c)}</span><u class="k"></u></div>' for i,c in enumerate(OY))+'</div><p class="og"><b>Öğretmenimiz için</b> Kartlar kolaydan zora sıralıdır. İkinci turda sırayı karıştırın ya da kartları kesip torbadan çektirin.</p>',oku=False,ek='sessiz okuma')

# 22 --------- basket sayacı
SAY[0]=22
BS=['Buse bir adım yana kaydı.','Kollarını kaldırdı, attı.','Berk kenarda sayıları saydı.','Bir oldu, iki oldu, üç oldu.','İkisi de ter içinde kaldı.']
nk=sum(len(x.split()) for x in BS)
css+='''.bs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4mm}.bs>div{border:1mm solid;border-radius:4.5mm;overflow:hidden;display:flex;flex-direction:column}.bs h3{color:#fff;font-size:23px;font-weight:700;text-align:center;line-height:11mm}.bs .a{flex:1;position:relative}.bs p{border-top:.4mm solid #d5dbe5;font-size:19px;padding:0 3mm;display:flex;align-items:center;gap:2mm;height:12.5mm;justify-content:space-between;white-space:nowrap}.bs p:last-child{font-size:16.5px;padding:0 2mm;gap:1.5mm}.bs p:last-child .k{width:5.6mm;height:5.6mm}'''
def atis(n):
    yer=['left:4mm;bottom:3mm;width:20mm','left:3mm;top:34%;width:19mm','right:15.2mm;top:4mm;width:16mm'][n]
    return f'<div class="a"><img src="{u("pota.png")}" style="position:absolute;right:3mm;top:3mm;height:50mm"><img src="{u("topb.png")}" style="position:absolute;{yer}"></div>'
sayfa(22,'Basket sayacı',y(f'Metni üç kere oku, bir büyüğün süreni yazsın. Top her okumada potaya biraz daha yaklaşır. Metin {nk} kelime.<br><b>Amacımız</b> kimseyle yarışmadan kendi okumamızı hızlandırmak.')+f'<div style="border:1mm solid {R};border-radius:4.5mm;background:#fff8f4;padding:3mm 6mm;text-align:center"><h2 style="font-size:38px;font-weight:800;color:{R};line-height:1.25">{S("Üç Sayı")}</h2>'+''.join(f'<p style="font-size:34px;line-height:1.5">{S(x)}</p>' for x in BS)+'</div><div class="bs f1">'+''.join(f'<div style="border-color:{c}"><h3 style="background:{c}">{i+1}. okuma</h3>{atis(i)}<p><span>Sürem</span><i style="flex:1;border-bottom:.5mm solid #0b1526;height:7mm"></i><span>saniye</span></p><p style="justify-content:flex-start"><u class="k"></u>Takılmadan okudum</p></div>' for i,c in enumerate([TR,MV,YS]))+'</div>',oku=False,ek='tekrarlı okuma')

# 23 --------- mini kitapçık
SAY[0]=23
MK=[('Balık',['Tut.','Balık tut.','Büyük balık tut.','Berk, büyük balık tut.'],MV),('Bere',['Tak.','Bere tak.','Yün bere tak.','Burak, yün bere tak.'],YS),('Börek',['Ye.','Börek ye.','Etli börek ye.','Bora, etli börek ye.'],TR),('Sabun',['Al.','Sabun al.','Sarı sabun al.','Banu, sarı sabun al.'],MR),('Bisiklet',['Sür.','Bisiklet sür.','Mor bisiklet sür.','Beril, mor bisiklet sür.'],KR),('Basket',['At.','Basket at.','Bir basket at.','Buse, bir basket at.'],PE)]
css+=f'''.mk{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(4,minmax(0,1fr));border:.5mm dashed #5b6577;position:relative}}.mk>div{{position:relative;border:.25mm dashed #aab2c0}}.mk>div>div{{position:absolute;left:50%;bottom:0;width:54mm;height:90mm;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;text-align:center}}.mk .so>div{{transform:translate(-50%,17.25mm) rotate(90deg)}}.mk .sa>div{{transform:translate(-50%,17.25mm) rotate(-90deg)}}.mk h4{{color:#fff;font-size:22px;font-weight:700;border-radius:2.5mm;padding:.6mm 5mm}}.mk p{{font-size:18.5px;line-height:1.1;white-space:nowrap}}.mk small{{font-size:12px;color:#5b6577}}'''
def mp(i,no):
    b,l,c=MK[i];return f'<div><h4 style="background:{c}">{S(b)}</h4>'+''.join(f'<p>{S(x)}</p>' for x in l+l[-2::-1])+f'<small>{no}</small></div>'
kp=f'<div style="background:{R};border-radius:3mm;color:#fff;height:85mm;width:49mm"><small style="color:#fff">OKUMA KİTAPÇIĞIM 17</small><b style="font-size:25px;line-height:1.25">Hızlı Okuma<br>Kitapçığım</b><b style="background:#fff;border-radius:4mm;font-size:46px;line-height:1.35;padding:0 5mm"><i style="color:{MV}">B</i><i style="color:{KR}">b</i></b><span style="font-size:15px">Adım <i style="display:inline-block;width:28mm;border-bottom:.4mm solid #fff"></i></span></div>'
ar=f'<div><b style="font-size:21px;color:{R}">Kime okudum</b>'+''.join(f'<span style="display:flex;gap:2mm;align-items:center;width:38mm;font-size:18px"><u class="k" style="width:5mm;height:5mm"></u>{x}</span>' for x in ['kendime','öğretmenime','anneme','babama','arkadaşıma'])+'<small>Dijital Öğretmen<br>dijitalogretmen.org</small></div>'
hu=[('so',mp(0,2)),('sa',kp),('so',mp(1,3)),('sa',ar),('so',mp(2,4)),('sa',mp(5,7)),('so',mp(3,5)),('sa',mp(4,6))]
sayfa(23,'Hızlı okuma kitapçığımı yapalım',f'<p class="y" style="font-size:16.5px"><b>1.</b> Dıştaki kesik çizgiden kes. <b>2.</b> Bütün çizgilerden katla, aç. <b>3.</b> Sayfayı enine ikiye katla, ortadaki <b style="color:{KR}">kırmızı çizgiyi</b> kes, aç. <b>4.</b> Boyuna ikiye katla, iki ucundan ortaya doğru it, kapak öne gelecek biçimde kapat.</p><div class="mk" style="height:222mm">'+''.join(f'<div class="{c}">{h}</div>' for c,h in hu)+f'<i style="position:absolute;left:calc(50% - .5mm);top:25%;height:50%;width:1mm;background:{KR}"></i></div>',oku=False,hp=33)

# 24 --------- neler öğrendim
SAY[0]=24
NE=[f'Büyük <b>B</b> ile küçük <b>b</b> harfini tanıyorum, okuyorum.','Yeni heceleri okuyorum. <b>ba be bi bo bu ab</b>','Okurken <b>b</b> ile <b>d</b> harfini karıştırmıyorum.','Ek alıp uzayan kelimeleri okuyorum.','Sessiz okuduğumu anlıyor, yapıyorum.','Düz yazı metni takılmadan okuyorum.']
SO=['basketbol','buzdolabı','kelebek','kalabalık','bembeyaz','ayakkabı','ambulans','bisiklet','balıkçılar']
css+=f'''.ne{{display:flex;align-items:center;gap:4mm;border:.9mm solid;border-radius:3.5mm;font-size:24px;padding:0 4mm}}.ne b{{color:{KR};font-weight:700}}'''
sayfa(24,'Neler öğrendim',y('Cümleleri öğretmeninle oku. Yapabildiğin cümlenin kutusunu boya.')+'<div class="gr" style="flex:1.5;gap:2.6mm">'+''.join(f'<div class="ne" style="border-color:{[TR,YS,MV,MR,KR,PE][i]}"><u class="k"></u><span>{x}</span></div>' for i,x in enumerate(NE))+'</div>'+gb('Bu kelimeleri bir solukta okuyalım',MR)+'<div class="gr" style="flex:.85;grid-template-columns:repeat(3,minmax(0,1fr));gap:2.6mm">'+''.join(f'<div class="cf" style="border-color:{MR};font-size:31px"><span>{k(w)}</span></div>' for w in SO)+f'</div><div style="display:flex;justify-content:space-between;font-size:20px;font-weight:600;padding:3mm 0"><span>Adı Soyadı <span style="display:inline-block;width:72mm;border-bottom:.5mm solid #0b1526"></span></span><span>Tarih <span style="display:inline-block;width:36mm;border-bottom:.5mm solid #0b1526"></span></span></div><div style="display:flex;gap:6mm;align-items:center;justify-content:space-between;background:{AC};border:.7mm solid {R};border-radius:4.5mm;padding:4mm 6mm;font-size:18.5px;line-height:1.5"><div><b style="color:{R};font-size:21px">Değerli Meslektaşlarım,</b><br>Bu çalışmayı sınıfınızda gönül rahatlığıyla kullanabilirsiniz. Paylaşırken kaynak belirtir, sayfamı meslektaşlarınıza önerirseniz çok sevinirim. İyi çalışmalar dilerim.<p style="text-align:right;font-weight:700">Hasan Tutuş</p></div><div style="text-align:center;font-size:14px;font-weight:600;line-height:1.35;flex:none"><img src="{u("qr.png")}" style="width:33mm;height:33mm;display:block;background:#fff;padding:2mm;border-radius:2mm;margin-bottom:1mm">Instagram<br>@snfn_ogretmeni</div></div>',oku=False,ek='değerlendirme')

if __name__=='__main__':
    json.dump(OG,open('og.json','w'),ensure_ascii=False)
    S_.sort();assert [n for n,_ in S_]==list(range(1,25))
    H=f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><title>Okuma Kitapçığım 17 · B Sesi</title><style>{fnt}</style><style>{css}</style><body>{"".join(h for _,h in S_)}</body></html>'
    open('kitap.html','w').write(H)
    with sync_playwright() as p:
        br=p.chromium.launch();pg=br.new_page(viewport={'width':900,'height':1200});pg.goto('file://'+os.path.abspath('kitap.html'));pg.evaluate('Promise.all([...document.images].map(i=>i.decode()))');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(800)
        print('punto',pg.evaluate("[...document.querySelectorAll('.m')].map(e=>{let f=24;const h=()=>[...e.children].reduce((a,c)=>a+c.offsetHeight,0);while(f<40){e.style.fontSize=(f+.5)+'px';if(h()>e.clientHeight-10)break;f+=.5}e.style.fontSize=f+'px';return f})"))
        print('tasma',pg.evaluate('''()=>{const o=[];document.querySelectorAll('.a4').forEach((s,i)=>{const ic=s.querySelector('.ic').getBoundingClientRect();
          s.querySelectorAll('.ic *').forEach(e=>{if(e.closest('svg')&&e.tagName!='svg')return;if(e.closest('.mk')||e.closest('.r'))return;const r=e.getBoundingClientRect(),q=e.parentElement.getBoundingClientRect();if(!r.width)return;
if(r.right>ic.right-14||r.left<ic.left+14||r.bottom>ic.bottom-12||r.top<ic.top+12)o.push([i+1,'ic',e.tagName,(e.textContent||'').slice(0,30),Math.round(r.bottom-ic.bottom),Math.round(r.right-ic.right)]);
else if(r.right>q.right+2||r.left<q.left-2||r.bottom>q.bottom+5||r.top<q.top-5)if(!e.classList.contains('h')&&e.tagName!='I')o.push([i+1,'ust',e.className||e.tagName,(e.textContent||'').slice(0,30),Math.round(r.right-q.right),Math.round(r.bottom-q.bottom)]);})});return o}'''))
        print('dar',pg.evaluate('''()=>{const o=[];document.querySelectorAll('.zn b,.cf,.hc,.ob,.oy div,.dk p,.mr p,.km p,.cu,.hu,.ne,.dg,.ru p,.bk p,.hk p,.kt>div,.ht>div,.y,.hs b,.gt s,.gt q,.mk>div').forEach(e=>{const g=document.createRange();g.selectNodeContents(e);const a=g.getBoundingClientRect(),c=e.getBoundingClientRect();const m=Math.min(a.left-c.left,c.right-a.right);if(m<4&&!e.matches('.dk p,.mr p,.km p,.hk p,.ru p,.dg,.cu,.hu'))o.push([e.className||e.tagName,e.textContent.slice(0,24),Math.round(m)]);
 const k=e.querySelector(':scope>.k');if(k&&k.previousElementSibling){g.selectNodeContents(k.previousElementSibling);const d=k.getBoundingClientRect().left-g.getBoundingClientRect().right;if(d<5)o.push(['kutuya yakin',e.textContent.slice(0,24),Math.round(d)])}});return o}'''))
        pg.pdf(path='kitap.pdf',format='A4',print_background=True);br.close()
