import json,subprocess
from set import *
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
z=Image.open('im/zemin.png').convert('RGB');w,h=z.size
H=round(w*574/800);ek=H-h;t=z.crop((0,0,w,400)).resize((w,400+ek),1);y=Image.new('RGB',(w,H));y.paste(t,(0,0));y.paste(z.crop((0,400,w,h)),(0,400+ek));y.save('im/zemin2.jpg',quality=92)
for i in range(8):
    c,r=i%4,i//4;y.crop((c*w//4,r*H//2,(c+1)*w//4,(r+1)*H//2)).save(f'im/z{i+1}.jpg',quality=92)
for n in('kirmizi','turkuaz','turuncu','mor'):
    im=Image.open(f'im/s_{n}.png');im.thumbnail((2200,2200));im.save(f'im/w_s_{n}.webp',quality=92)
im=Image.open('im/pn_kopuz.png');im=im.crop((0,0,im.width,im.height));im.thumbnail((3400,3400));im.save('im/w_kop.webp',quality=92)
a=im.crop((0,0,im.width//2,im.height)).save('im/w_kop1.webp',quality=92);im.crop((im.width//2,0,im.width,im.height)).save('im/w_kop2.webp',quality=92);KH=574*im.height/im.width
M=[('kopuz','Ozanların çaldığı telli saz'),('kaftan','Uzun, süslü üst giysisi'),('kazan','Büyük, derin yemek kabı'),('otağ','Büyük ve süslü çadır'),('oba','Göçebelerin çadır kurduğu yer'),('post','Tüylü hayvan derisi'),('sürü','Birlikte otlayan hayvanlar'),('yiğit','Cesur, güçlü ve mert kimse')]
R=[('ozan','Saz çalıp şiir söyleyen halk şairi'),('destan','Kahramanlıkları anlatan uzun şiir'),('alkış','İyi dilek, dua'),('yom','Uğur, mutluluk'),('toy','Yemekli büyük eğlence, şölen'),('han','Eskiden ülkeyi yöneten kimse'),('soy','Aynı atadan gelenler'),('mert','Sözünün eri, güvenilir'),('bilge','Çok bilen, doğru yolu gösteren'),('akçe','Eskiden kullanılan gümüş para'),('bozkır','Ağacı az, otlarla kaplı düzlük'),('kervan','Birlikte yol alan yolcular ve yükler')]
RN=['kirmizi','turkuaz','turuncu','mor']
med=lambda k=None:f'<div class="med"><img src="{u("w_m.webp")}">'+(f'<div><b>{k[0]}</b><span>{k[1]}</span></div>' if k else '')+'</div>'
ser=lambda i,k=None:f'<div class="ser"><img src="{u("w_s_"+RN[i%4]+".webp")}">'+(f'<div><b>{k[0]}</b><span>{k[1]}</span></div>' if k else '')+'</div>'
bas=lambda t,c:f'<div class="bas" style="background:{c}"><span>{t}</span></div>'
def soz(t,p,c): return f'<div class="soz" style="--c:{c}">{kil(c,8)}<h2>{t}</h2><div>{p}</div>{kil(c,8)}</div>'
S1=soz('Dede Korkut Kimdir?','Oğuzların bilge ozanıdır. Kopuz çalar, hikâye anlatır, iyi işler yapan gençlere ad verir. Hikâyeleri yüzyıllardır dilden dile dolaşır.','#c8283c')
S2=soz('Dede Korkut’tan Dilekler','Yüce dağların yıkılmasın.<br>Gölgeli ağacın kesilmesin.<br>Coşkun akan suyun kurumasın.','#0a7f94')
S3=soz('Her Hafta Bir Kelime','Dede Korkut’un dilinden kalan kelimelerden birini seç. Anlamını öğren, bir cümlede kullan.','#d96400')
fig=lambda k,h:f'<img style="height:{h}mm" src="{u("w_p_"+k+".webp")}">'
css=fnt+'''*{box-sizing:border-box;margin:0;padding:0}body{color:#18233f;-webkit-print-color-adjust:exact}img{display:block}@page p{size:210mm 297mm;margin:0}@page l{size:297mm 210mm;margin:0}
.s{position:relative;overflow:hidden;break-after:page;background:#fff}.P{page:p;width:210mm;height:297mm}.L{page:l;width:297mm;height:210mm}.o{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding:5mm 5mm 12mm}.o.r{flex-direction:row}
.i{position:absolute;bottom:6mm;left:0;right:0;text-align:center;font-size:9pt;color:#5a6580}
.med{position:relative;width:138mm;height:135mm}.med img{width:100%;height:100%}.med div{position:absolute;inset:21%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.med b{font-size:42pt;line-height:1.36;font-weight:800;color:#c8283c}.med span{font-size:18.5pt;line-height:1.22;font-weight:600}
.ser{position:relative;width:283mm;height:60mm}.ser img{width:100%;height:100%}.ser div{position:absolute;left:23%;right:23%;top:15%;height:64%;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-1.6deg)}.ser b{font-size:43pt;line-height:1.3;font-weight:800}.ser span{font-size:17.5pt;line-height:1.1;font-weight:600;white-space:nowrap}
.bas{width:277mm;height:88mm;border-radius:9mm;display:grid;place-items:center;padding:3.5mm;color:#fff}.bas span{width:100%;height:100%;border:1.2mm solid #fff;border-radius:6.5mm;display:grid;place-items:center;font-size:74pt;font-weight:900;white-space:nowrap}
.soz{width:277mm;height:188mm;border:3mm solid var(--c);border-radius:8mm;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;background:#fff;text-align:center}.soz h2{font-size:50pt;margin-top:4mm;color:var(--c);font-weight:800;padding:0 6mm}.soz div{font-size:36pt;line-height:1.36;font-weight:500;padding:0 9mm 5mm}
.bp{position:relative;transform-origin:0 0}.bp>*{position:absolute}.bp .g{transform-origin:0 0}
.no{flex:none}.reh{display:grid;grid-template-columns:repeat(4,1fr);width:200mm;height:143mm;position:relative}.reh img{position:absolute;inset:0;width:100%;height:100%}.reh b{position:relative;border:.5mm dashed #fff;display:grid;place-items:center;font-size:40pt;color:#fff;-webkit-text-stroke:2mm #16264f;paint-order:stroke fill}'''
g=lambda x,y,w0,w,ic:f'<div class="g" style="left:{x}mm;top:{y}mm;transform:scale({w/w0})">{ic}</div>'
def bp1():
    o=f'<div class="bp" style="width:1500mm;height:750mm;background:#7a1f2b">'
    o+=g(456,28,277,277,bas('DEDE KORKUT’UN','#0a7f94'))+g(767,28,277,277,bas('OTAĞI','#d96400'))
    o+=f'<img src="{u("zemin2.jpg")}" style="left:350mm;top:145mm;width:800mm;height:574mm">'
    for x,k,b,hh in((678,'dede',680,200),(362,'tepegoz',708,190),(497,'dumrul',708,190),(577,'banu',708,175),(862,'bogac',708,170),(960,'boga',708,170)):
        o+=f'<img src="{u("w_p_"+k+".webp")}" style="left:{x}mm;top:{b-hh}mm;height:{hh}mm">'
    for i,k in enumerate(M):
        s,q=divmod(i,4);o+=g((34 if s==0 else 1184)+(q%2)*146,145+(q//2)*193,138,138,med(k))
    o+=g(36,531,277,277,S1)+g(1187,531,277,277,S2)
    return o+'</div>'
def bp2():
    o=f'<div class="bp" style="width:1340mm;height:840mm;background:#17306b">'
    o+=g(381,28,277,277,bas('KOPUZDAN','#c8283c'))+g(682,28,277,277,bas('SÖZLER','#0a7f94'))
    o+=f'<img src="{u("w_kop.webp")}" style="left:383mm;top:146mm;width:574mm">'
    for i,k in enumerate(R): 
        s,q=divmod(i,6);o+=g(42 if s==0 else 1015,146+q*120.5,283,283,ser(q+s*2,k))
    o+=g(531.5,400,277,277,S3)
    o+=f'<img src="{u("w_p_dede.webp")}" style="left:372mm;top:394mm;height:200mm"><img src="{u("w_p_banu.webp")}" style="left:852mm;top:394mm;height:200mm">'
    o+=g(531.5,619,277,277,soz2)
    return o+'</div>'
soz2=S2
def bit(t,ic,n): 
    bw,bh=(1500,750) if n==1 else (1340,840);k=min(265/bw,150/bh)
    return f'<div style="position:absolute;inset:0;padding:9mm 16mm"><h1 style="text-align:center;font-size:25pt;color:#c8283c;font-weight:800">{t}</h1><p style="text-align:center;font-size:12pt;font-weight:600;margin-bottom:3mm">Bitmiş pano örneği · Dilimizin Zenginlikleri · Ocak</p><div style="width:{bw*k}mm;height:{bh*k}mm;margin:auto;box-shadow:0 0 0 1.6mm #b98a4e">{ic.replace("class=\"bp\" style=\"",f"class=\"bp\" style=\"transform:scale({k});",1)}</div></div>'
A='Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org'
def pg(o,id,ad,ic,cls='',imza=1): return (id,ad,o,f'<section class="s {o}"><div class="o {cls}">{ic}</div>'+(f'<div class="i">{A}</div>' if imza else '')+'</section>')
def pgx(id,ad,ic): return (id,ad,'L',f'<section class="s L">{ic}<div class="i">{A}</div></section>')
P1=[pgx('otag-bitmis','Bitmiş pano · Dede Korkut’un Otağı',bit('Dede Korkut’un Otağı',bp1(),1)),
 pg('P','otag-rehber','Zemin birleştirme rehberi','<h1 style="font-size:27pt;color:#c8283c;font-weight:800">Otağ Zemini · 80 × 57 cm</h1><div class="reh"><img src="'+u('zemin2.jpg')+'">'+''.join(f'<b>{i}</b>' for i in range(1,9))+'</div><div style="font-size:15pt;line-height:1.7;width:180mm"><p>1. Sekiz sayfayı “Gerçek boyut” seçerek yazdırın.</p><p>2. Her sayfanın çevresindeki beyaz payı kesin. Pay dört yanda da eşittir.</p><p>3. Üst sıraya 1, 2, 3, 4, alt sıraya 5, 6, 7, 8 numaralı parçaları yan yana yapıştırın.</p><p>4. Kahramanları çimenin üstüne, Dede Korkut’u otağın kapısına yerleştirin.</p></div>')]
P1+=[(f'otag-zemin-{i}',f'Zemin parçası {i}','P',f'<section class="s P"><img src="{u(f"z{i}.jpg")}" style="position:absolute;left:5mm;top:5mm;width:200mm;height:287mm"><span style="position:absolute;right:8mm;bottom:.6mm;font-size:8pt;color:#5a6580">Parça {i}</span></section>') for i in range(1,9)]
P1+=[pg('L','otag-baslik','Başlık yazıları',bas('DEDE KORKUT’UN','#0a7f94')+bas('OTAĞI','#d96400'))]
P1+=[pg('P',f'otag-kelime-{i//2+1}',f'Kelimeler · {M[i][0]}, {M[i+1][0]}',med(M[i])+med(M[i+1])) for i in range(0,8,2)]
P1+=[pg('P','otag-bos-kelime','Boş kelime yuvarlakları',med()+med())]
P1+=[pg('L','otag-kahraman-1','Kahramanlar · Dede Korkut, Tepegöz',fig('dede',186)+fig('tepegoz',184),'r'),pg('L','otag-kahraman-2','Kahramanlar · Deli Dumrul, Banu Çiçek',fig('dumrul',186)+fig('banu',186),'r'),pg('L','otag-kahraman-3','Kahramanlar · Boğaç Han, boğa',fig('bogac',165)+fig('boga',165),'r'),pg('L','otag-soz-1','Söz kartı · Dede Korkut Kimdir?',S1),pg('L','otag-soz-2','Söz kartı · Dede Korkut’tan Dilekler',S2)]
P2=[pgx('kopuz-bitmis','Bitmiş pano · Kopuzdan Sözler',bit('Kopuzdan Sözler',bp2(),2)),pg('L','kopuz-baslik','Başlık yazıları',bas('KOPUZDAN','#c8283c')+bas('SÖZLER','#0a7f94')),
 (f'kopuz-1','Kopuz · sol parça','L',f'<section class="s L"><img src="{u("w_kop1.webp")}" style="position:absolute;right:5mm;top:{(200-KH)/2}mm;width:287mm"><div class="i">{A}</div></section>'),(f'kopuz-2','Kopuz · sağ parça','L',f'<section class="s L"><img src="{u("w_kop2.webp")}" style="position:absolute;left:5mm;top:{(200-KH)/2}mm;width:287mm"><div class="i">{A}</div></section>')]
P2+=[pg('L',f'kopuz-serit-{j+1}','Şeritler · '+', '.join(k[0] for k in R[j*3:j*3+3]),''.join(ser(j*3+i,R[j*3+i]) for i in range(3))) for j in range(4)]
P2+=[pg('L','kopuz-bos-serit-1','Boş şeritler · kırmızı, turkuaz',ser(0)+ser(1)),pg('L','kopuz-bos-serit-2','Boş şeritler · turuncu, mor',ser(2)+ser(3)),pg('L','kopuz-kahraman','Kahramanlar · Dede Korkut, Banu Çiçek',fig('dede',186)+fig('banu',186),'r'),pg('L','kopuz-soz-1','Söz kartı · Her Hafta Bir Kelime',S3),pg('L','kopuz-soz-2','Söz kartı · Dede Korkut’tan Dilekler',S2)]
if __name__=='__main__':
    with sync_playwright() as p:
        br=p.chromium.launch()
        for n,f in((1,bp1),(2,bp2)):
            bw,bh=(1500,750) if n==1 else (1340,840);W2=1800;q=br.new_page(viewport={'width':W2,'height':round(W2*bh/bw)},device_scale_factor=1.4);k=W2/(bw*96/25.4)
            q.set_content(f'<style>{css}body{{overflow:hidden}}</style>'+f().replace('class="bp" style="',f'class="bp" style="transform:scale({k});',1));q.wait_for_timeout(1500);q.screenshot(path=f'bitmis{n}.png');Image.open(f'bitmis{n}.png').convert('RGB').save(f'im/bitmis{n}.jpg',quality=92);q.close()
        for n,L,t in(('p1',P1,'Dede Korkut’un Otağı'),('p2',P2,'Kopuzdan Sözler')):
            L[0]=pgx(L[0][0],L[0][1],f'<div style="position:absolute;inset:0;padding:10mm 14mm 14mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between"><h1 style="font-size:27pt;color:#c8283c;font-weight:800">{t}</h1><p style="font-size:13pt;font-weight:600">Bitmiş pano örneği · Dilimizin Zenginlikleri · Ocak</p><img src="{u("bitmis"+n[1]+".jpg")}" style="max-width:262mm;max-height:152mm;border:1.8mm solid #b98a4e;border-radius:2mm"></div>')
            open(n+'.html','w').write(f'<!doctype html><html lang="tr"><meta charset="utf-8"><style>{css}</style><body>{"".join(x[3] for x in L)}</body></html>')
            q=br.new_page();q.goto(f'file:///home/claude/dz/{n}.html');q.wait_for_timeout(1500)
            print(n,len(L),q.evaluate("[...document.querySelectorAll('.s')].map((s,i)=>{const k=s.getBoundingClientRect();return [i+1,...[...s.querySelectorAll('.med b,.med span,.ser span,.soz div,.soz h2,.bas span,.o>img')].map(e=>{const r=e.getBoundingClientRect(),p=e.parentElement.getBoundingClientRect();return Math.round(Math.max(e.scrollWidth-e.clientWidth*(e.clientWidth>0),r.right-p.right,r.bottom-p.bottom))}).filter(x=>x>2)]}).filter(x=>x.length>1)"))
            q.pdf(path=n+'.pdf',prefer_css_page_size=True,print_background=True);json.dump([x[:3] for x in L],open(n+'.json','w'),ensure_ascii=False);q.close()
