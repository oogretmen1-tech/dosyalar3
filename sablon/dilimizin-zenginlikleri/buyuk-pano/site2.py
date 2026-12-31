import re,json,os,shutil,subprocess,glob,sys
sys.path.insert(0,'/home/claude/dz/py');sys.path.insert(0,'/home/claude/dz')
R='/home/claude/oogretmen1-tech.github.io';get=lambda f:subprocess.run(['git','-C',R,'show','origin/main:'+f],capture_output=True).stdout.decode()
W='/home/claude/dz/web';D3='dosyalar3/dilimizin-zenginlikleri/';K=D3+'pano/';C='/home/claude/dz/py/c/';OD='/home/claude/dosyalar3/dilimizin-zenginlikleri/'
from cikti2 import A,docx,pdf
from site_tanim import AY,PN
shutil.rmtree(W,ignore_errors=True);os.makedirs(W)
def pg(id,ad,k,no,base): return f'<label class="pg k-A4{k}" data-id="{id}" data-k="A4{k}"><input type="checkbox" data-id="{id}"><span class="on"><img loading="lazy" src="{base}{id}-k.jpg" alt="{ad}"></span><span class="ad">{no}. {ad}</span><span class="kd">A4 {"dikey" if k=="P" else "yatay"}</span></label>'
IP='<p class="ipucu">Yazdırmak istediğiniz sayfalara dokunun; seçtikleriniz alttaki çubukta birlikte yazdırılır ya da Word / PDF olarak iner.</p>'
OP=get('dilimizin-zenginlikleri-ocak-pano.html');T=get('index.html');ARA=[]
ico=re.findall(r'(<svg[^>]*class="do-ico".*?</svg>)',T[T.index('DİLİMİZİN ZENGİNLİKLERİ · OCAK · DEDE KORKUT'):][:9000],re.S);IN,BI=ico[0],ico[1]
oy=T[T.index('<h3>Ocak Panosu · Sayfa Seç</h3>')-900:];OK=re.findall(r'(<svg[^>]*class="do-ico".*?</svg>)',oy[:900],re.S)[-1]
ind=lambda f,t,c='':f'<span class="card-indir{c}" onclick="event.preventDefault();event.stopPropagation();panoIndir(\'{f}\')" role="button">{t}</span>'
def kart(h,p,f,ara='',cls=''): return f'<a class="{cls}card do-genel"{f" data-ara={chr(34)}{ara}{chr(34)}" if ara else ""} download="" href="{f}.pdf"><div class="card-icon">{BI if cls else IN}</div><div class="card-body"><h3>{h}</h3><p>{p}</p>{ind(f+".pdf","⬇ PDF İndir")}{ind(f+".docx","Word İndir"," card-word") if os.path.exists(OD+f[len(D3):]+".docx") else ""}</div></a>\n'
oz=lambda pdf,sayfa,ad,img,g,alt:f'<button type="button" class="cedes-oz " data-pdf="{pdf}" data-sayfa="{sayfa}" data-ad="{ad}"><img loading="lazy" src="{img}" alt="{ad} ön izleme"><span class="cedes-oz-ad">{g}</span><span class="cedes-oz-alt">{alt}<b>Ön İzle</b></span></button>'
tr=lambda s:s.translate(str.maketrans('çğıöşüâîÇĞİÖŞÜ’','cgiosuaicgiosu ')).lower()
pencere='';bolum=''
for ay,L in A:
    a=AY[ay];Ay=a['ad'];fn=f'dilimizin-zenginlikleri-{ay}-pano.html';J={n:json.load(open(C+n+'.json')) for n in L};top=sum(map(len,J.values()));iki=len(L)>1
    kk=lambda n:n.split('-')[1];tum=f'{K}pano-dz-{ay}-tum-set' if iki else f'{K}pano-dz-{ay}-{kk(L[0])}-seti'
    adlar=[PN[n]['ad'] for n in L];desc=f'Dilimizin Zenginlikleri {Ay} panosu: {a["konu"]}. {" ve ".join(adlar)}. 115 × 80 cm büyük boy bitmiş pano örneği, A4 parçalar, yazılı ve boş kartlar. PDF ve Word.'
    t=re.sub(r'<title>.*?</title>',f'<title>Dilimizin Zenginlikleri {Ay} Panosu: {a["konu"]} · Baskıya Hazır | Dijital Öğretmen</title>',OP,count=1,flags=re.S);t=t.replace('dilimizin-zenginlikleri-ocak-pano.html"',fn+'"',1);t=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+desc,t,count=1)
    b=f'<div class="w"><div class="ust"><small>DİLİMİZİN ZENGİNLİKLERİ · {a["BUYUK"]} PANOSU</small><h1>{a["baslik"]}</h1><p>{" · ".join(adlar)}</p></div><div class="arac"><a href="index.html?page=dz">← Dilimizin Zenginlikleri</a><a href="index.html?page=pano">Pano Çalışmaları</a>'
    b+=(f'<a href="{tum}.pdf" download>İki pano · Tüm set PDF</a>' if iki else f'<a href="{tum}.pdf" download>Tüm set · PDF</a><a href="{tum}.docx" download>Tüm set · Word</a>')+f'</div><div class="kutu"><p class="konu" style="margin:0">{a["giris"]} Panonun boyu 115 × 80 cm. Bütün parçalar panoda duracağı gerçek boyda basılır, yazdırırken “Gerçek boyut” ya da “%100” seçin.</p></div>'
    if iki: b+='<div class="sekme">'+''.join(f'<button type="button" class="{"acik" if i==0 else ""}" data-t="{kk(n)}">{PN[n]["ad"]}<span>Bitmiş pano örneği {i+1}</span></button>' for i,n in enumerate(L))+'</div>'
    for i,n in enumerate(L):
        q=kk(n);p=PN[n];s=f'{K}pano-dz-{ay}-{q}'
        bp=f'{OD}pano/pano-dz-{ay}-{q}-bitmis-pano';im=f'{OD}{ay}/pano/{q}-bitmis.jpg';pdf([im],['L'],bp+'.pdf',p['ad']);docx([im],['L'],bp+'.docx')
        b+=f'<section class="panel{" acik" if i==0 else ""}" id="p-{q}"><div class="kutu"><h2>{p["ad"]}</h2><p class="konu">{p["ac"]}</p><img src="{D3}{ay}/pano/bitmis-{q}.jpg" alt="{p["ad"]} bitmiş pano örneği" style="width:100%;border-radius:12px;border:2px solid var(--cizgi);display:block;margin:0 0 12px"><div class="tus" style="margin:0 0 14px"><a class="b" href="{s}-seti.pdf" download>Bu panonun tüm seti · PDF</a><a class="b" href="{s}-seti.docx" download>Bu panonun tüm seti · Word</a></div><h3>Panoyu kurarken</h3><ol>'+''.join(f'<li>{x}</li>' for x in p['kur'])+f'</ol></div><div class="kutu"><div class="ust-satir"><h3>Bu panonun parçaları <small>({len(J[n])} sayfa)</small></h3><div class="tus"><button type="button" class="b" onclick="hepsi(\'{q}\',true)">Hepsini seç</button></div></div>{IP}<div class="izgara">'+''.join(pg(f'{q}-{x[0]}',x[1],x[2],m,f'{D3}{ay}/pano/') for m,x in enumerate(J[n],1))+'</div></div></section>'
    b+='<div class="aylar">'+''.join(f'<a href="dilimizin-zenginlikleri-{x}-pano.html">{y} panoları</a>' for x,y in [('aralik','Aralık'),('ocak','Ocak')]+[(k,v['ad']) for k,v in AY.items()] if x!=ay)+'</div><div class="imza">Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</div></div>\n'
    i=t.index('<div class="w">');j=t.index('<div id="cubuk"');t=t[:i]+b+t[j:];assert t.count(D3+"ocak/pano/'")==1;t=t.replace(D3+"ocak/pano/'",f"{D3}{ay}/pano/'");assert "'dede-korkut-pano-'" in t;t=t.replace("'dede-korkut-pano-'",f"'{ay}-panosu-'");open(f'{W}/{fn}','w').write(t)
    ARA.append([f'Dilimizin Zenginlikleri {Ay} Panosu: {a["konu"]}',desc[:220],fn,' | '.join(adlar)+f' | {a["ara"]} | dilimizin zenginlikleri panosu {ay} | {Ay} ayı panosu | bitmiş pano örneği | büyük boy pano'])
    # aylık pencere
    pencere+=f'<div class="cedes-card" id="dz-{ay}"><span class="cedes-ay">{Ay}</span><span class="cedes-core-badge">{a["konu"]}</span><span class="dz-tarih">{a["tarih"]}</span><p class="cedes-aciklama">{a["kisa"]}</p><div class="cedes-oz-wrap"><span class="cedes-oz-baslik">{"Bitmiş panolar" if iki else "Bitmiş pano"}</span><div class="dz-pano">'+''.join(oz(f'{K}pano-dz-{ay}-{kk(n)}-seti.pdf',f'{fn}#{kk(n)}',f'{Ay} · {PN[n]["ad"]} Panosu',f'{D3}{ay}/pano/bitmis-{kk(n)}.jpg',PN[n]['ad'],f'{len(J[n])} sayfa') for n in L)+f'</div></div><div class="cedes-links"><a class="cedes-link cedes-link-primary" href="{fn}">Panoyu ve parçalarını aç</a><a class="cedes-link" download="" data-ad="{Ay} Panoları Tüm Set" href="{tum}.pdf">{"İki pano · Tüm set PDF" if iki else "Tüm set PDF"}</a></div><p class="cedes-aciklama" style="margin-top:14px">1, 2, 3 ve 4. sınıf setleri ay yaklaşınca buraya eklenecek.</p></div>'
    # Pano Çalışmaları
    ar=f'dilimizin zenginlikleri {ay} pano '+tr(a['konu']+' '+' '.join(adlar)+' '+a['ara'].replace('|',' '))
    bolum+=f'<div class="alt-baslik">DİLİMİZİN ZENGİNLİKLERİ · {a["BUYUK"]} · {a["KONU"]} <a href="{fn}" style="font-size:12px;font-weight:600;margin-left:8px;color:inherit;text-decoration:underline;white-space:nowrap">Panoyu aç →</a></div>\n<div class="cards tema-pn">\n'+kart(f'Tüm Set · {Ay} Dilimizin Zenginlikleri Panosu',f'{top} Sayfa · {"iki panonun" if iki else "panonun"} bütün parçaları tek dosyada',tum,ar+' tum set')+'</div>\n'
    for i,n in enumerate(L):
        q=kk(n);p=PN[n];s=f'{K}pano-dz-{ay}-{q}'
        bolum+=f'<div class="pg-ornek"><b>Örnek {i+1} · {p["ad"]}</b><span>Bitmiş hâli ve bu panoyu oluşturan parçalar</span></div>\n<div class="cards tema-pn pg-grup">\n'+kart(f'Bitmiş Pano · Örnek {i+1} · {p["ad"]}','1 Sayfa · '+p['parca'],s+'-bitmis-pano',ar+' bitmis pano ornegi','pg-ana ')+kart(f'{p["ad"]} · Set',f'{len(J[n])} Sayfa · {p["parca"]}',s+'-seti')+'</div>\n'
    bolum+='<div class="pg-tum">Bütün parçalar · istediğinizi tek tek indirin</div>\n<div class="cards tema-pn">\n'+(''.join(kart(f'{PN[n]["ad"]} · Set',f'{len(J[n])} Sayfa · {PN[n]["parca"]}',f'{K}pano-dz-{ay}-{kk(n)}-seti',ar) for n in L) if iki else '')+f'<a class="card do-genel" data-ara="{ar} sayfa sec" data-onizleme="{tum}.pdf" href="{fn}"><div class="card-icon">{OK}</div><div class="card-body"><h3>{Ay} Panosu · Sayfa Seç</h3><p>{top} sayfa · {"iki pano" if iki else "bir pano"} · istediğin sayfayı yazdır, PDF ve Word</p></div></a>\n</div>\n'
t=T;i=t.index('id="page-dz"');p=t.index('<p class="dz-sirada',i);e=t.index('</div>\n</div>\n<div class="page-section do-genel" id="page-atolyeler">',p)
assert t[p-6:p]=='</div>';kal=t[e:e+6]
t=t[:p-6]+pencere+'</div>'+t[e+6:]
z='<div class="alt-baslik">DİLİMİZİN ZENGİNLİKLERİ · ARALIK · EŞ ANLAMLI';assert t.count(z)==1;t=t.replace(z,bolum+z)
assert T.count('<div')-T.count('</div>')==t.count('<div')-t.count('</div>');open(W+'/index.html','w').write(t)
a=get('arama-dizini.js');i=a.rindex('];');a=a[:i]+''.join(',\n'+json.dumps(x,ensure_ascii=False) for x in ARA)+a[i:];open(W+'/arama-dizini.js','w').write(a)
s=get('sitemap.xml')
for x in ARA: assert '.org/'+x[2] not in s;s=s.replace('</urlset>',f'  <url>\n    <loc>https://dijitalogretmen.org/{x[2]}</loc>\n    <lastmod>2026-12-31</lastmod>\n  </url>\n</urlset>')
open(W+'/sitemap.xml','w').write(s);print(os.listdir(W))
