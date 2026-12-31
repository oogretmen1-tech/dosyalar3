import sys,json,os,re
os.chdir('/home/claude/dz');sys.path.insert(0,'/home/claude/dz')
from set import kil,fnt,sync_playwright
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
I='/home/claude/dz/py/im/';BW,BH=1148,800
A='Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org'
sz={}
def ar(n):
    if n not in sz: sz[n]=(lambda s:s[0]/s[1])(Image.open(I+n).size)
    return sz[n]
im=lambda n,st='':f'<img src="file://{I}{n}" style="{st}">'
# w: panodaki gerçek genişlik (mm). Sayfada da aynı boyda basılır.
def el(n,w,ic='',cl=''): 
    h=w/ar(n+'.webp');return dict(w=w,h=h,h_=f'<div class="el {cl}" style="width:{w}mm;height:{h:.2f}mm">{im(n+".webp","width:100%;height:100%")}{ic}</div>')
def kutu(l,t,r,b,ic,st=''): return f'<div class="ku" style="left:{l}%;top:{t}%;right:{r}%;bottom:{b}%;{st}">{ic}</div>'
def bas(t,c,w=277,p=52): return dict(w=w,h=62,h_=f'<div class="bas" style="width:{w}mm;background:{c}"><span style="font-size:{p}pt">{t}</span></div>')
def cift(a,ca,b,cb):
    p=min(100,int(246/(max(len(a),len(b))*.245)));return bas(a,ca,277,p),bas(b,cb,277,p)
def soz(t,p,c,w=277,h=150,a=40,b=27): return dict(w=w,h=h,h_=f'<div class="soz" style="--c:{c};width:{w}mm;height:{h}mm">{kil(c,7)}<h2 style="font-size:{a}pt">{t}</h2><div style="font-size:{b}pt">{p}</div>{kil(c,7)}</div>')
K,T,O,M,Y,L='#c8283c','#0a7f94','#d96400','#6b2aa0','#2e7d32','#17306b'
css=fnt+'''*{box-sizing:border-box;margin:0;padding:0}body{color:#18233f;-webkit-print-color-adjust:exact}img{display:block}@page p{size:210mm 297mm;margin:0}@page l{size:297mm 210mm;margin:0}
.s{position:relative;overflow:hidden;break-after:page;background:#fff}.P{page:p;width:210mm;height:297mm}.L{page:l;width:297mm;height:210mm}
.o{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding:4mm 4mm 9mm}.o.r{flex-direction:row}.i{position:absolute;bottom:5mm;left:0;right:0;text-align:center;font-size:8.5pt;color:#5a6580}
.el{position:relative;flex:none}.ku{position:absolute;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.ku b{font-weight:800;line-height:1.2}.ku span{font-weight:600;line-height:1.24}
.bas{height:62mm;border-radius:8mm;display:grid;padding:3mm;color:#fff;flex:none}.bas span{border:1.1mm solid #fff;border-radius:5.5mm;display:grid;place-items:center;font-weight:900;white-space:nowrap}
.soz{border:2.6mm solid var(--c);border-radius:7mm;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;background:#fff;text-align:center;flex:none}.soz h2{color:var(--c);font-weight:800;padding:0 5mm;line-height:1.2}.soz div{line-height:1.36;font-weight:600;padding:0 8mm}
.bp{position:relative;transform-origin:0 0;width:1148mm;height:800mm;overflow:hidden}.bp>*{position:absolute}
.ks{position:absolute;border:.6mm dashed #fff;display:grid;place-items:center;font-size:30pt;font-weight:800;color:#fff;-webkit-text-stroke:1.8mm #16264f;paint-order:stroke fill}
.reh{position:relative;width:186mm;height:129.6mm;flex:none}.adim{font-size:14pt;line-height:1.5;width:182mm;font-weight:500}.adim p{margin-bottom:1.6mm}'''
def koy(x,y,e): return f'<div style="left:{x}mm;top:{y}mm">{e["h_"]}</div>'
def orta(y,e): return koy((BW-e['w'])/2,y,e)
def ayna(x,y,a,b): return koy(x,y,a)+koy(BW-x-b['w'],y,b)   # sağ-sol eşit uzaklık
def tahta(zem,ic): return f'<div class="bp" style="{"background:"+zem if zem[0]=="#" else ""}">{"" if zem[0]=="#" else im(zem+"-o.jpg","left:0;top:0;width:1148mm;height:800mm")}{ic}</div>'
def sf(id,ad,o,ic,cls=''): return (id,ad,o,f'<section class="s {o}"><div class="o {cls}">{ic}</div><div class="i">{A}</div></section>')
def coklu(on,ad,L_,o,n,cls=''):
    R=[]
    for i in range(0,len(L_),n): R.append(sf(f'{on}-{i//n+1}' if len(L_)>n else on,ad if len(L_)<=n else f'{ad} {i//n+1}',o,''.join(e['h_'] for e in L_[i:i+n]),cls))
    return R
def zparca(z): return [(f'zemin-{i}',f'Zemin parçası {i}','L',f'<section class="s L">{im(f"{z}-{i}.jpg","position:absolute;left:5mm;top:5mm;width:287mm;height:200mm")}<span style="position:absolute;right:9mm;bottom:8mm;font-size:8pt;font-weight:700;color:#fff;-webkit-text-stroke:.6mm #16264f;paint-order:stroke fill">{i}</span></section>') for i in range(1,17)]
# büyük figür: 574 x 600 mm kutu, 6 yatay sayfa (2 x 3)
def dev(n):
    a=ar(n+'.webp');w,h=(574,574/a) if a>574/600 else (600*a,600);return dict(w=w,h=h,h_=f'<div style="width:{w:.1f}mm;height:{h:.1f}mm">{im(n+".webp","width:100%;height:100%")}</div>',n=n)
def dparca(e,ad):
    R=[];Z=Image.new('RGB',(2870*2//1,3000*2//1),'white');f=Image.open(I+e['n']+'.webp').resize((round(e['w']*10),round(e['h']*10)),1);Z=Image.new('RGB',(5740,6000),'white');Z.paste(f,((5740-f.width)//2,(6000-f.height)//2),f)
    for i in range(6):
        y,x=divmod(i,2);Z.crop((x*2870,y*2000,(x+1)*2870,(y+1)*2000)).resize((1722,1200),1).save(f"{I}d-{e['n']}-{i+1}.jpg",quality=90)
        R.append((f'buyuk-{i+1}',f'{ad} · parça {i+1}','L',f'<section class="s L">{im(f"d-{e['n']}-{i+1}.jpg","position:absolute;left:5mm;top:5mm;width:287mm;height:200mm;outline:.25mm dashed #9aa6bd")}<span style="position:absolute;right:9mm;bottom:8mm;font-size:8pt;font-weight:700;color:#fff;-webkit-text-stroke:.6mm #16264f;paint-order:stroke fill">{i+1}</span></section>'))
    return R
def rehber(n,z,t,tur,adim,e=None):
    k=186/1148
    if tur=='zemin': iz=''.join(f'<div class="ks" style="left:{(i%4)*46.5}mm;top:{(i//4)*32.4}mm;width:46.5mm;height:32.4mm">{i+1}</div>' for i in range(16))
    else:
        x0=(1148-574)/2*k;y0=e*k;iz=''.join(f'<div class="ks" style="left:{x0+(i%2)*287*k}mm;top:{y0+(i//2)*200*k}mm;width:{287*k}mm;height:{200*k}mm">{i+1}</div>' for i in range(6))
    B=im((z+'-o.jpg') if tur=='zemin' else f'b-{n}.jpg','position:absolute;left:0;top:0;width:186mm;height:129.6mm')
    return sf('rehber','Birleştirme rehberi ve ölçüler','P',f'<div style="text-align:center"><h1 style="font-size:25pt;color:{K};font-weight:800">{t}</h1><p style="font-size:15pt;font-weight:700">Pano boyu: 115 × 80 cm</p></div><div class="reh">{B}{iz}</div><div class="adim">'+''.join(f'<p>{i+1}. {a}</p>' for i,a in enumerate(adim))+'</div>')
ZA=['16 zemin sayfasını yazdırırken “Gerçek boyut” ya da “%100” seçin. “Sığdır” seçilirse parçalar küçülür.','Her sayfanın çevresindeki beyaz payı kesin. Pay dört yanda da 5 mm’dir.','Parçaları resimdeki numaralara göre dörder dörder yan yana yapıştırın. Zemin 115 × 80 cm olur.']
def BA(renk,boy): return ['Panoya 115 × 80 cm '+renk+' fon kartonu serin.',f'6 büyük sayfayı “Gerçek boyut” ya da “%100” seçerek yazdırın. Beyaz payı kesik çizgiden kesin, numara sırasıyla ikişer ikişer birleştirin.',f'Birleşen resmin boyu {boy} olur. Çevresini kesip panonun ortasına yapıştırın.']
P={}
# ---------- ŞUBAT ----------
at=[('Damlaya<br>damlaya<br>göl olur.',1),('Ağaç<br>yaşken eğilir.',2),('Sakla samanı,<br>gelir zamanı.',3),('Üzüm üzüme<br>baka baka<br>kararır.',4),('Ayağını<br>yorganına<br>göre uzat.',5),('Mum dibine<br>ışık vermez.',6)]
def dam(i,k=None): return el(f'damla{i%4+1}',150,kutu(18,29,18,15,(im(f'at{k[1]}.webp','max-width:74mm;height:46mm;object-fit:contain;margin-bottom:3mm') +f'<b style="font-size:31pt;color:{L};white-space:nowrap">{k[0]}</b>') if k else ''))
D=[dam(i,k) for i,k in enumerate([at[0],at[1],at[2],at[3],at[4],at[5]])];s1=soz('Atasözü Nedir?','Atalarımızdan kalan, öğüt veren kısa sözlerdir. Az sözle çok şey anlatır.',T,277,122,48,31)
t1,t2=cift('DAMLAYA DAMLAYA',K,'GÖL OLUR',T)
def b():
    o=koy(288,160,t1)+koy(583,160,t2);ys=[262,302,330];xs=[39,223,407]
    for j in range(3): o+=ayna(xs[j],ys[j],D[j],D[5-j])
    return o+orta(640,s1)
P['subat-damla']=dict(ay='Şubat',ad='Damlaya Damlaya Göl Olur',tur='zemin',z='zdamla',bp=lambda:tahta('zdamla',b()),adim=ZA+['Altı damlayı saçaktan göle inecek gibi, sağda ve solda eşit uzaklıkta yerleştirin.','Boş damlalara çocuklar sevdikleri atasözünü yazar.'],par=lambda:coklu('baslik','Başlık yazıları',[t1,t2],'L',2)+coklu('damla','Atasözü damlası',D,'P',1)+coklu('bos-damla','Boş damla',[dam(i) for i in range(4)],'P',1)+[sf('soz','Söz kartı · Atasözü Nedir?','L',s1['h_'])])
dy=[('Küplere<br>binmek','Çok öfkelenmek',1),('Ağzı<br>kulaklarına<br>varmak','Çok sevinmek',2),('Kulak<br>kabartmak','Belli etmeden<br>dinlemek',3),('Dut yemiş<br>bülbüle dönmek','Susup kalmak',4),('Havalara<br>uçmak','Sevinçten yerinde<br>duramamak',5),('Kulağına<br>küpe olmak','Bir sözü hiç<br>unutmamak',6)]
def bul(i,k=None): return el(f'bulut{i%4+1}',264,(kutu(13,23,57,24,im(f'dy{k[2]}.webp','width:100%;height:100%;object-fit:contain'))+kutu(43,15,10,16,f'<b style="font-size:37pt;color:{K};line-height:1.12">{k[0]}</b><span style="font-size:26pt;margin-top:3mm;line-height:1.15">{k[1]}</span>')) if k else '')
B_=[bul(i,k) for i,k in enumerate(dy)];so=dev('soba');t3,t4=cift('SOBANIN BAŞINDA',K,'DEYİMLER',O)
def b2():
    o=koy(288,24,t3)+koy(583,24,t4)+koy((BW-so['w'])/2,790-600,so)
    for j in range(3): o+=ayna(14,140+j*212,B_[j],B_[j+3])
    return o
P['subat-soba']=dict(ay='Şubat',ad='Sobanın Başında Deyimler',tur='dev',e=so,ey=190,bp=lambda:tahta('#8fd3ee',b2()),adim=BA('açık mavi','56 × 60 cm')+['Buhar bulutlarını sobanın iki yanına üçer üçer, alt alta yapıştırın.','Boş bulutlara çocuklar yeni öğrendikleri deyimi yazar.'],par=lambda:coklu('baslik','Başlık yazıları',[t3,t4],'L',2)+dparca(so,'Soba')+coklu('bulut','Deyim bulutu',B_,'L',1)+coklu('bos-bulut','Boş bulut',[bul(i) for i in range(4)],'L',1))
# ---------- MART ----------
dg=['Vatan sevgisi','Çalışkanlık','Dürüstlük','Saygı','Umut','Cesaret','Yardımlaşma','Sabır','Özgürlük','Adalet','Alçak gönüllülük','Sözünde durmak']
def yap(i,k=None):
    p=min(40 if ' ' not in (k or '') else 32,int(77/(max(map(len,k.split()))*.222))) if k else 0
    return el(f'yap{i%4+1}',138,kutu(22,38 if ' ' in k else 33,22,20 if ' ' in k else 24,f'<b style="font-size:{p}pt;color:{L};line-height:1.15">{k.replace(" ","<br>")}</b>') if k else '')
YP=[yap(i,k) for i,k in enumerate(dg)];t5,t6=cift('MEHMET ÂKİF’İN',K,'DEĞERLER AĞACI',Y)
def b3():
    o='';yer=[(262,22),(424,18),(92,118),(252,172),(22,280),(172,345)]
    for j,(x,y) in enumerate(yer): o+=ayna(x,y,YP[j*2],YP[j*2+1])
    return o+ayna(34,560,t5,t6)
P['mart-agac']=dict(ay='Mart',ad='Mehmet Âkif’in Değerler Ağacı',tur='zemin',z='zagac',bp=lambda:tahta('zagac',b3()),adim=ZA+['On iki yaprağı dalların ucuna, sağda ve solda altışar olacak biçimde yapıştırın.','Boş yapraklara çocuklar önem verdikleri bir değeri yazar.'],par=lambda:coklu('baslik','Başlık yazıları',[t5,t6],'L',2)+coklu('yaprak','Değer yaprakları',YP,'P',2)+coklu('bos-yaprak','Boş yapraklar',[yap(i) for i in range(4)],'P',2))
tr=[('selfie','özçekim',1),('laptop','dizüstü bilgisayar',2),('mouse','fare',3),('printer','yazıcı',4),('drone','uçangöz',5),('e-mail','e-posta',6)]
def bav(i,k=None): return el(f'bav{i%4+1}',212,(kutu(13,14,48,44,im(f'tr{k[2]}.webp','width:100%;height:100%;object-fit:contain'))+kutu(47,14,13,44,f'<b style="font-size:40pt;color:{K};text-decoration:line-through;text-decoration-thickness:1mm">{k[0]}</b>')+kutu(9,62.5,9,17.5,f'<b style="font-size:{44 if len(k[1])<10 else 35}pt;color:{T};white-space:nowrap">{k[1]}</b>','background:#fff;border:1mm solid '+T+';border-radius:5mm')) if k else '')
BV=[bav(i,k) for i,k in enumerate(tr)];gu=dev('gumruk');t7,t8=cift('KELİME',K,'GÜMRÜĞÜ',T);s2=soz('Türkçesi Varken','Türkçesini söyleyelim.<br>Türkçemize sahip çıkalım.',K,214,121,46,31)
def b4():
    gy=190+(600-gu['h'])
    o=koy(288,24,t7)+koy(583,24,t8)+koy((BW-gu['w'])/2,gy,gu)+orta(gy+gu['h']*.352,s2)
    for j in range(3): o+=ayna(30,140+j*220,BV[j],BV[j+3])
    return o
P['mart-gumruk']=dict(ay='Mart',ad='Kelime Gümrüğü',tur='dev',e=gu,ey=190+(600-gu['h'])/2,bp=lambda:tahta('#ffd95c',b4()),adim=BA('sarı','57 × 53 cm')+['Söz kartını gümrüğün penceresine, bavulları iki yana üçer üçer yapıştırın.','Boş bavulun kapağına yabancı sözcük, içine Türkçesi yazılır.'],par=lambda:coklu('baslik','Başlık yazıları',[t7,t8],'L',2)+dparca(gu,'Gümrük')+[sf('soz','Söz kartı · Türkçesi Varken','L',s2['h_'])]+coklu('bavul','Kelime bavulu',BV,'L',1)+coklu('bos-bavul','Boş bavul',[bav(i) for i in range(4)],'L',1))
# ---------- NİSAN ----------
yr=[('Kız Kulesi','İstanbul',1),('Peribacaları','Nevşehir',2),('Pamukkale','Denizli',3),('Nemrut Dağı','Adıyaman',4),('Safranbolu Evleri','Karabük',5),('Galata Kulesi','İstanbul',6)]
def kpt(i,k=None): return el(f'kart{i%4+1}',214,kutu(14,20,14,20,(im(f'yer{k[2]}.webp','width:72mm;height:76mm;object-fit:contain;position:absolute;left:1mm;top:3mm')+f'<div style="position:absolute;left:74mm;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:10mm"><b style="font-size:{min(36,int(76/(max(map(len,k[0].split()))*.24)))}pt;color:{K};line-height:1.12">{k[0].replace(" ","<br>")}</b><span style="font-size:26pt">{k[1]}</span></div>') if k else ''))
KP=[kpt(i,k) for i,k in enumerate(yr)];ev=el('evliya',190);t9,t10=cift('EVLİYA ÇELEBİ’NİN',K,'YOL HARİTASI',T)
def b5():
    o=koy(288,16,t9)+koy(583,16,t10)
    yer=[(30,322),(254,258),(398,104)]
    for j,(x,y) in enumerate(yer): o+=koy(x,y,KP[j])+koy(BW-x-214,BH-y-139,KP[5-j])
    return o+orta(290,ev)
P['nisan-harita']=dict(ay='Nisan',ad='Evliya Çelebi’nin Yol Haritası',tur='zemin',z='zharita',bp=lambda:tahta('zharita',b5()),adim=ZA+['Evliya Çelebi’yi yolun ortasına, kartpostalları yolun iki yanına yapıştırın.','Boş kartpostallara çocuklar gezdikleri yeri çizip yazar.'],par=lambda:coklu('baslik','Başlık yazıları',[t9,t10],'L',2)+[sf('evliya','Evliya Çelebi','P',ev['h_'])]+coklu('kartpostal','Kartpostal',KP,'L',1)+coklu('bos-kartpostal','Boş kartpostal',[kpt(i) for i in range(4)],'L',1))
hy=[('seyyah','Çok gezen kimse'),('kervan','Birlikte giden yolcular'),('han','Yolcuların kaldığı yapı'),('menzil','Varılacak durak'),('rehber','Yol gösteren kimse'),('hatıra','Yaşananlardan kalan')]
def hey(i,k=None): return el(f'hey{i%4+1}',214,kutu(17.5,57.5,17.5,16.5,f'<b style="font-size:46pt;line-height:1.1;margin-bottom:2mm;color:{K}">{k[0]}</b><span style="font-size:26pt;white-space:nowrap">{k[1]}</span>') if k else '')
HY=[hey(i,k) for i,k in enumerate(hy)];eb=dev('evliya');t11,t12=cift('GEZGİNİN',K,'HEYBESİ',O)
def b6():
    o=koy(288,24,t11)+koy(583,24,t12)+koy((BW-eb['w'])/2,190,eb)
    for j in range(3): o+=ayna(34,130+j*220,HY[j],HY[j+3])
    return o
P['nisan-heybe']=dict(ay='Nisan',ad='Gezginin Heybesi',tur='dev',e=eb,ey=190,bp=lambda:tahta('#f6dfa4',b6()),adim=BA('bej','51 × 60 cm')+['Heybeleri iki yana üçer üçer, alt alta yapıştırın.','Boş heybelere çocuklar gezi yazılarından buldukları kelimeleri yazar.'],par=lambda:coklu('baslik','Başlık yazıları',[t11,t12],'L',2)+dparca(eb,'Evliya Çelebi')+coklu('heybe','Kelime heybesi',HY,'L',1)+coklu('bos-heybe','Boş heybe',[hey(i) for i in range(4)],'L',1))
# ---------- MAYIS ----------
tk=[('Uzun İnce<br>Bir Yoldayım','Sivas'),('Üsküdar’a<br>Gider İken','İstanbul'),('Gesi<br>Bağları','Kayseri'),('Çayeli’nden<br>Öteye','Rize'),('Bitlis’te<br>Beş Minare','Bitlis'),('Misket','Ankara')]
def plk(i,k=None): return el(f'plak{i%4+1}',196,kutu(28,28,28,28,(f'<i style="position:absolute;left:35%;top:35%;width:30%;height:30%;background:#fff;border-radius:50%"></i><b style="font-size:28pt;color:{K};position:relative;white-space:nowrap">{k[0]}</b><span style="font-size:24pt;position:relative;margin-top:1.5mm">{k[1]}</span>') if k else ''))
PL=[plk(i,k) for i,k in enumerate(tk)];gr=dev('gramofon');t13,t14=cift('TÜRKÜ',K,'PLAKLARI',O)
def b7():
    o=koy(288,24,t13)+koy(583,24,t14)+koy((BW-gr['w'])/2,190,gr)
    for j in range(3): o+=ayna(50,122+j*224,PL[j],PL[j+3])
    return o
P['mayis-gramofon']=dict(ay='Mayıs',ad='Türkü Plakları',tur='dev',e=gr,ey=190,bp=lambda:tahta('#5cc6cf',b7()),adim=BA('turkuaz','41 × 60 cm')+['Plakları iki yana üçer üçer, alt alta yapıştırın.','Boş plaklara sınıfta dinlediğiniz türkünün adını ve yöresini yazın.'],par=lambda:coklu('baslik','Başlık yazıları',[t13,t14],'L',2)+dparca(gr,'Gramofon')+coklu('plak','Türkü plağı',PL,'L',1)+coklu('bos-plak','Boş plak',[plk(i) for i in range(4)],'L',1))
ms=[('Gelin tanış<br>olalım,<br>İşi kolay<br>kılalım.','Yunus Emre'),('İlim ilim<br>bilmektir,<br>İlim kendin<br>bilmektir.','Yunus Emre'),('İncecikten bir<br>kar yağar,<br>Tozar Elif,<br>Elif diye.','Karacaoğlan'),('Çıktım yücesine<br>seyran<br>eyledim.','Karacaoğlan'),('Bahçelerde<br>saz olur,<br>Gül açılır,<br>yaz olur.','Mâni'),('Ak koyun<br>meler gelir,<br>Dağları<br>deler gelir.','Mâni'),('Dandini dandini<br>dastana,<br>Danalar girmiş<br>bostana.','Ninni'),('Sevelim,<br>sevilelim,<br>Dünya kimseye<br>kalmaz.','Yunus Emre')]
def kar(i,k=None): return el(f'kare{i%4+1}',194,kutu(19,19,19,19,f'<b style="font-size:36pt;line-height:1.22;white-space:nowrap;font-weight:700">{k[0]}</b><span style="font-size:25pt;color:{K};font-weight:800;margin-top:3mm">{k[1]}</span>') if k else '')
KR=[kar(i,k) for i,k in enumerate(ms)];t15,t16=cift('MISRA',K,'KİLİMİ',T)
def b8():
    o=koy(288,150,t15)+koy(583,150,t16);x0=(BW-4*194-3*12)/2
    for i in range(8): o+=koy(x0+(i%4)*206,234+(i//4)*212,KR[[0,1,2,3,5,4,7,6][i] if 0 else i])
    return o
P['mayis-kilim']=dict(ay='Mayıs',ad='Mısra Kilimi',tur='zemin',z='zkilim',bp=lambda:tahta('zkilim',b8()),adim=ZA+['Sekiz mısra karesini kilimin ortasına, dörder dörder iki sıra yapıştırın.','Boş karelere çocuklar kendi mısralarını yazar. Yazılanlar basılı karelerin yerine asılabilir.'],par=lambda:coklu('baslik','Başlık yazıları',[t15,t16],'L',2)+coklu('misra','Mısra karesi',KR,'L',1)+coklu('bos-misra','Boş kare',[kar(i) for i in range(4)],'L',1))
# ---------- HAZİRAN ----------
bl=[('EKİM','Klasik<br>Eserler'),('KASIM','Çocuk<br>Şiirleri'),('ARALIK','Eş<br>Anlamlılar'),('OCAK','Dede<br>Korkut'),('ŞUBAT','Deyim ve<br>Atasözü'),('MART','Güzel<br>Türkçemiz'),('NİSAN','Evliya<br>Çelebi'),('MAYIS','Mısra ve<br>Türkü')]
def bal(i,k=None): return el(f'bal{i%4+1}',130,kutu(13,12,13,38,f'<b style="font-size:42pt;color:{K}">{k[0]}</b><span style="font-size:34pt;line-height:1.15;white-space:nowrap">{k[1]}</span>') if k else '')
BL=[bal(i,k) for i,k in enumerate(bl)];md=['Kelime<br>Avcısı','Şiir<br>Dostu','Hikâye<br>Ustası','Türkü<br>Sesi','Deyim<br>Ustası','Gezgin<br>Yazar']
def mad(i,k=None): return el(f'mad{i%4+1}',92,kutu(16,12,16,34,f'<b style="font-size:30pt;color:{L};line-height:1.1">{k}</b>') if k else '')
MD=[mad(i,k) for i,k in enumerate(md)];t17,t18=cift('YIL SONU',K,'ŞÖLENİ',T)
def b9():
    o=koy(288,104,t17)+koy(583,104,t18)
    for i in range(8):
        r,c=divmod(i,4);o+=koy(217+c*(714-130)/3,178+r*226,BL[i])
    x0=(BW-6*92)/2-5*30
    for i in range(6): o+=koy(x0+i*(92+60),642,MD[i])
    return o
P['haziran-sahne']=dict(ay='Haziran',ad='Yıl Sonu Şöleni',tur='zemin',z='zsahne',bp=lambda:tahta('zsahne',b9()),adim=ZA+['Sekiz balonu perdenin arasına, dörder dörder iki sıra yapıştırın.','Madalyaları sahnenin önüne dizin. Boş madalyalara çocukların adını yazabilirsiniz.'],par=lambda:coklu('baslik','Başlık yazıları',[t17,t18],'L',2)+coklu('balon','Ay balonu',BL,'P',1)+coklu('bos-balon','Boş balon',[bal(i) for i in range(4)],'P',1)+coklu('madalya','Madalyalar',MD,'L',3,'r')+coklu('bos-madalya','Boş madalyalar',[mad(i) for i in range(4)]+[mad(0),mad(1)],'L',3,'r'))
KON={'Şubat':'Deyimler ve Atasözleri','Mart':'Mehmet Âkif ve Türkçemiz','Nisan':'Evliya Çelebi ve Gezi Yazıları','Mayıs':'Mısra ve Türküler','Haziran':'Yıl Sonu Şöleni'}
TAS='''[...document.querySelectorAll('.ku b,.ku span,.ku img,.bas span,.soz h2,.soz div')].map(e=>{const p=e.closest('.ku,.bas,.soz').getBoundingClientRect(),r=e.getBoundingClientRect(),g=document.createRange();g.selectNodeContents(e);const t=e.tagName=='IMG'?r:g.getBoundingClientRect();return [Math.round(Math.max(p.left-t.left,t.right-p.right,p.top-t.top,t.bottom-p.bottom)),e.textContent.slice(0,24)]}).filter(x=>x[0]>3)'''
if __name__=='__main__':
    sec=sys.argv[2:] or list(P);os.makedirs('py/c',exist_ok=True)
    with sync_playwright() as p:
        br=p.chromium.launch()
        for n in sec:
            d=P[n];S=1800;k=S/(BW*96/25.4);q=br.new_page(viewport={'width':S,'height':round(S*800/1148)},device_scale_factor=1.4)
            f='/home/claude/dz/py/c/_b.html';open(f,'w').write(f'<meta charset=utf-8><style>{css}body{{overflow:hidden}}</style>'+d['bp']().replace('class="bp" style="',f'class="bp" style="transform:scale({k});',1));q.goto('file://'+f);q.wait_for_timeout(900)
            q.screenshot(path=f'py/c/{n}.png');Image.open(f'py/c/{n}.png').convert('RGB').save(f'py/im/b-{n}.jpg',quality=91);print(n,'pano taşma',q.evaluate(TAS));q.close()
            if sys.argv[1]!='pdf': continue
            L_=[('bitmis','Bitmiş pano · '+d['ad'],'L',f'<section class="s L"><div class="o" style="padding:8mm 10mm 12mm"><div style="text-align:center"><h1 style="font-size:25pt;color:{K};font-weight:800">{d["ad"]}</h1><p style="font-size:12.5pt;font-weight:600">Bitmiş pano örneği · 115 × 80 cm · Dilimizin Zenginlikleri · {d["ay"]}</p></div>{im("b-"+n+".jpg","height:155mm;border:1.8mm solid #b98a4e;border-radius:2mm")}</div><div class="i">{A}</div></section>')]
            L_+=[rehber(n,d.get('z'),d['ad'],d['tur'],d['adim'],d.get('ey'))]
            pr=d['par']();L_+=(zparca(d['z'])+pr) if d['tur']=='zemin' else pr
            assert len({x[0] for x in L_})==len(L_)
            f=f'/home/claude/dz/py/c/{n}.html';open(f,'w').write(f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{d["ad"]}</title><style>{css}</style><body>{"".join(x[3] for x in L_)}</body></html>')
            q=br.new_page();q.goto('file://'+f);q.wait_for_timeout(2500)
            sx=q.evaluate('''[...document.querySelectorAll('.s')].map((s,i)=>{const p=s.getBoundingClientRect(),m=4.5*96/25.4;return [i+1,Math.round(Math.max(0,...[...s.querySelectorAll('.el,.bas,.soz')].filter(e=>!e.closest('.bp')).map(e=>{const r=e.getBoundingClientRect();return Math.max(p.left+m-r.left,r.right-p.right+m,p.top+m-r.top,r.bottom-p.bottom+m)})))]}).filter(x=>x[1]>0)''')
            q.pdf(path=f'py/c/{n}.pdf',scale=1,prefer_css_page_size=True,print_background=True);json.dump([x[:3] for x in L_],open(f'py/c/{n}.json','w'),ensure_ascii=False);print('  sayfa',len(L_),'kenara yakın',sx,os.path.getsize(f'py/c/{n}.pdf')//1024//1024,'MB');q.close()
