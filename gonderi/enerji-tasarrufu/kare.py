import os
from playwright.sync_api import sync_playwright
D='file:///home/claude/w/'
S=lambda n:f'{D}s/p-{n:02d}.jpg'
CSS='''<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="okul.css"><style>*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden}body{position:relative;font-family:OkulYazisi,Poppins}
.alt{position:absolute;left:0;right:0;bottom:0;height:132px;text-align:center;color:#fff;padding-top:14px}.alt b{display:block;font-size:40px;line-height:54px;font-weight:700}.alt span{font-size:28px;font-weight:600}
.bas{position:absolute;top:34px;left:0;right:0;text-align:center;font-size:58px;line-height:70px;font-weight:700}
.acik{position:absolute;top:108px;left:50px;right:50px;text-align:center;font-size:32px;line-height:42px;font-weight:600}
.imza{position:absolute;bottom:20px;left:0;right:0;text-align:center;font-size:24px;font-weight:600}
img{position:absolute;display:block}.k{background:#fff;border-radius:10px;box-shadow:0 8px 20px rgba(0,0,0,.38)}</style>'''
im=lambda s,x,y,w,h,c='k',e='':f'<img class="{c}" src="{s}" style="left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px;{e}">'
from PIL import Image as I_
EO=(lambda z:z[0]/z[1])(I_.open('ev.jpg').size)
P=1521/1075
# --- isikli tabela harfleri: tek cizgi iskelet, w genislik h yukseklik
def harf(c,w,h):
    r=w/2
    return {'E':f'M{w} 0H0V{h}H{w}M0 {h/2}H{w*.8}','N':f'M0 {h}V0L{w} {h}V0','J':f'M{w} 0V{h-r}A{r} {r} 0 0 1 0 {h-r}','İ':f'M0 0V{h}',
    'R':f'M0 {h}V0H{w-h/4*.98}A{h/4} {h/4} 0 0 1 {w-h/4*.98} {h/2}H0M{w*.42} {h/2}L{w} {h}','T':f'M0 0H{w}M{w/2} 0V{h}',
    'A':f'M0 {h}L{w/2} 0L{w} {h}M{w*.2} {h*.64}H{w*.8}','F':f'M{w} 0H0V{h}M0 {h/2}H{w*.8}','U':f'M0 0V{h-r}A{r} {r} 0 0 0 {w} {h-r}V0',
    'S':f'M{w} {h*.2}C{w*.9} {-h*.05} {w*.06} {-h*.1} {w*.04} {h*.25}C{w*.02} {h*.55} {w*.98} {h*.42} {w*.98} {h*.74}C{w*.98} {h*1.1} {w*.06} {h*1.06} 0 {h*.78}'}[c]
def satir(t,cy,w,h,st,ara,renk,b):
    G=lambda c:0 if c=='İ' else w
    W=sum(G(c)+st+ara for c in t)-ara;x=540-W/2+st/2;r=''
    for i,c in enumerate(t):
        d=harf(c,w,h);nk=f'<circle cx="0" cy="{-st*1.02}" r="{{}}" fill="{{}}"/>' if c=='İ' else ''
        ren,koyu=renk[i%len(renk)];g=f'<g transform="translate({x:.1f} {cy})" fill="none" stroke-linecap="round" stroke-linejoin="round">'
        for ek,co,dy in((14,'#04103a',9),(14,'#fff',0),(0,ren,0)):
            g+=f'<g transform="translate(0 {dy})">'+(nk.format(st/2+ek/2,co) if nk else '')+f'<path d="{d}" stroke="{co}" stroke-width="{st+ek}"/></g>'
        g+=f'<path class="a" data-b="{b}" d="{d}"/>'+(f'<circle class="n" cx="0" cy="{-st*1.02}" r="{b}"/>' if c=='İ' else '')+'</g>';r+=g
        x+=G(c)+st+ara
    return r
JS='''<script>for(const p of document.querySelectorAll('.a')){const b=+p.dataset.b,g=p.parentNode;const seg=p.getAttribute('d').split(/(?=M)/);const all=[];
const tmp=document.createElementNS('http://www.w3.org/2000/svg','path');g.appendChild(tmp);
for(const s of seg){tmp.setAttribute('d',s);const L=tmp.getTotalLength();
 // koseleri yakala: parca parca komutlar
 const n=Math.max(1,Math.round(L/(b*3)));for(let i=0;i<=n;i++){const q=tmp.getPointAtLength(L*i/n);if(all.every(a=>Math.hypot(a.x-q.x,a.y-q.y)>b*2.25))all.push(q)}}
tmp.remove();for(const q of all)am(g,q.x,q.y,b)}
for(const n of document.querySelectorAll('.n')){am(n.parentNode,0,+n.getAttribute('cy'),+n.getAttribute('r'));n.remove()}
function am(g,x,y,b){for(const [r,f] of [[b*1.75,'url(#hale)'],[b,'url(#amp)']]){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',r);c.setAttribute('fill',f);g.appendChild(c)}}</script>'''
Y=('#ffb300','');K=('#ff3b30','');T=('#ff7a00','');M=('#17a34a','');V=('#0aa5e8','')
afis=CSS+f'''<body style="background:radial-gradient(circle at 50% 17%,#2f7bff 0,#1547c9 34%,#0a2a86 68%,#071c5f 100%)">
<svg width="1080" height="1350" style="position:absolute;inset:0"><defs><radialGradient id="amp"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#fffbe0"/><stop offset="1" stop-color="#ffe978"/></radialGradient><radialGradient id="hale"><stop offset=".35" stop-color="#fff6b0" stop-opacity=".95"/><stop offset="1" stop-color="#fff2a0" stop-opacity="0"/></radialGradient><radialGradient id="isik"><stop offset="0" stop-color="#ffe45e" stop-opacity=".6"/><stop offset="1" stop-color="#ffe45e" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="540" cy="235" rx="560" ry="260" fill="url(#isik)"/>
<path d="M432 470H86A56 56 0 0 1 30 414V84A56 56 0 0 1 86 28H994A56 56 0 0 1 1050 84V414A56 56 0 0 1 994 470H610" fill="none" stroke="#a83c00" stroke-width="16"/><path d="M432 470H86A56 56 0 0 1 30 414V84A56 56 0 0 1 86 28H994A56 56 0 0 1 1050 84V414A56 56 0 0 1 994 470H610" fill="none" stroke="#ff8124" stroke-width="11"/><path d="M432 467H86A53 53 0 0 1 33 414V84" fill="none" stroke="#ffb47a" stroke-width="3" opacity=".8"/>
{satir('ENERJİ',112,86,94,40,22,[Y,K,Y,K,Y,K],9.5)}
{satir('TASARRUFU',272,56,84,32,17,[K,Y],8)}</svg>
{im(D+'fis.png',425,393.9,130,80.5,'')}{im(D+'priz.png',578,408,102,102,'')}
<div style="position:absolute;left:0;right:0;top:522px;height:72px;background:#e11d2e;color:#fff;border-top:4px solid #ffd21f;border-bottom:4px solid #ffd21f;font-size:36px;font-weight:700;display:flex;justify-content:space-evenly;align-items:center"><span>Haftası İçin 2 Pano</span><span>57 Sayfa</span><span>Bütün Sınıflar</span></div>
{im(D+'kacak_p.jpg',24,622,540,334,'k','border-radius:12px')}{im(D+'ruzgar_p.jpg',588,622,468,334,'k','border-radius:12px')}
{im(S(11),24,993,286,202)}{im(D+'dugme1.png',318,1024,140,140,'','filter:drop-shadow(0 6px 8px #0007)')}{im(D+'turbin.png',463,984,154,217,'','')}{im(D+'dugme2.png',622,1024,140,140,'','filter:drop-shadow(0 6px 8px #0007)')}{im(S(15),770,993,286,202)}
<div class="alt" style="background:#ffc917;color:#0a2a86"><b>PDF isteyen yorumlara PDF yazsın</b><span>@snfn_ogretmeni · dijitalogretmen.org</span></div>{JS}'''
def kare(bg,renk,bas,acik,ic): return CSS+f'<body style="background:{bg};color:{renk}"><div class="bas">{bas}</div><div class="acik">{acik}</div>{ic}<div class="imza">Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</div>'
def izgara(ns,kol,ust=176,alt=1282,b=22,yan=44):
    # ayni yonlu sayfalar, ortali, esit aralik
    yat=ns[0] in YAT;o=P if yat else 1/P;sat=-(-len(ns)//kol)
    h=min((alt-ust-b*(sat-1))/sat,((1080-2*yan-b*(kol-1))/kol)/o);w=h*o
    x0=(1080-kol*w-b*(kol-1))/2;y0=ust+(alt-ust-sat*h-b*(sat-1))/2
    return ''.join(im(S(n),x0+(i%kol)*(w+b),y0+(i//kol)*(h+b),w,h) for i,n in enumerate(ns))
YAT={1,10,11,12,13,14,15,16,20,21,22,23,24,*range(25,43),44,45,54,55,56}
def pano(f,o,kutu):
    # ustte panonun tamami, altta yakindan
    w=1020;h=w/o;yk=f'<div style="position:absolute;left:30px;top:{176+h+26:.0f}px;width:1020px;height:{1282-176-h-26:.0f}px;overflow:hidden;border-radius:14px;box-shadow:0 8px 20px rgba(0,0,0,.4);border:6px solid #fff"><div style="width:100%;height:100%;background:url({D}{f}) {kutu[0]}% {kutu[1]}%/{kutu[2]}%"></div></div>'
    return im(D+f,30,176,w,h,'k','border-radius:12px')+yk
son=''
kol=8;w=112;hy=w/P;g=10
ys=[n for n in range(1,58) if n in YAT];dk=[n for n in range(1,58) if n not in YAT]
def ser(ns,kol,w,o,y,b):
    h=w/o;r=''
    for i in range(0,len(ns),kol):
        s=ns[i:i+kol];x=(1080-len(s)*w-(len(s)-1)*b)/2
        for j,n in enumerate(s): r+=im(S(n),x+j*(w+b),y,w,h,'k','border-radius:4px;box-shadow:0 3px 7px #0005')
        y+=h+b
    return r,y
a,y=ser(dk,8,118,1/P,140,12);b_,y=ser(ys,8,118,P,y+4,12);print('yatay',len(ys),'dik',len(dk),'bitis',y)
son=CSS+f'<body style="background:#1259d6"><div class="bas" style="color:#ffd21f">Kaydet, zümrene gönder</div>{a}{b_}<div class="alt" style="background:#0a2a63"><b style="color:#ffd21f">Takip et, yorumlara PDF yaz</b><span>@snfn_ogretmeni · dijitalogretmen.org</span></div>'
R=[afis,
 kare('#e11d2e','#fff','1. Pano · Kaçağı Bul!','Altı odada altı enerji kaçağı var, çocuklar bulup kapatıyor.',pano('kacak_p.jpg',2316/1433,(50.2,56,206))),
 kare('#0f7a3a','#fff','2. Pano · Rüzgâr Tarlamız','Her çocuğun dönen türbini ve kendi tasarruf sözü var.',im(D+'ruzgar_p.jpg',30,176,1020,1020*1421/1989,'k','border-radius:12px')+im(S(42),30,934,342*P,342)+im(S(48),30+342*P+(1020-342*P-684/P)/2,934,342/P,342)+im(S(46),1050-342/P,934,342/P,342)),
 kare('#0b6fd6','#fff','Dev Ev','8 sayfa birleşince yaklaşık 84 x 59 cm oluyor.',izgara(range(2,10),4,172,750,12,40)+im(D+'ev.jpg',(1080-500*EO)/2,776,500*EO,500,'k','border:6px solid #fff')),
 kare('#ffb800','#16345c','Kaçak ve Çözüm Kartları','6 oda, 6 kaçak, 6 çözüm',izgara(range(11,17),2,176,1282,20,36)),
 kare('#12903f','#fff','Pano Parçaları','“Kapattım” düğmeleri, dedektif rozetleri, kablo ve sözler',izgara([17,52],2,176,860,26)),
 kare('#ff6a00','#fff','Rüzgâr Türbinim','Kes yapıştır, kanatları gerçekten dönüyor',''),
 kare('#0a8fd8','#fff','Kaynak Kartları ve Sözler','Enerji kaynakları ve panoya asılan kısa sözler',''),
 kare('#7a2fe0','#fff','Çalışma ve Boyama Sayfaları','Eve götürülen lamba çerçevesi, enerji karnesi, boyama',''),son]
# karma yerlesimler
def yerlestir(i,ek): R[i]=R[i].replace('<div class="imza">',ek+'<div class="imza">')
# 4: birlesmis ev altta
yerlestir(3,'')
wy=490;hy=wy/P;yerlestir(5,im(S(20),42,900,wy,hy)+im(S(23),548,900,wy,hy))
hd=690;wd=hd/P;yerlestir(6,im(S(43),43,176,wd,hd)+im(S(47),549,176,wd,hd)+im(S(44),42,900,wy,hy)+im(S(45),548,900,wy,hy))
hd=690;wd=hd/P;yerlestir(8,im(S(50),43,176,wd,hd)+im(S(53),549,176,wd,hd)+im(S(54),42,900,wy,hy)+im(S(55),548,900,wy,hy))
yerlestir(7,im(S(48),43,176,wd,hd)+im(S(49),549,176,wd,hd)+im(S(22),42,900,wy,hy)+im(S(24),548,900,wy,hy))
# 6'da ust sira ayni boy
R[5]=kare('#12903f','#fff','Pano Parçaları','“Kapattım” düğmeleri, dedektif rozetleri, kablo ve sözler',im(S(17),43,176,wd,hd)+im(S(52),549,176,wd,hd)+im(S(20),42,900,wy,hy)+im(S(23),548,900,wy,hy))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate(R):
        open('t.html','w').write(h);g.goto(D+'t.html');g.wait_for_load_state('networkidle');g.evaluate('document.fonts.ready');g.wait_for_timeout(250);g.screenshot(path=f'g/{i+1:02d}.jpg',type='jpeg',quality=93)
from PIL import Image
o=Image.new('RGB',(9*220,280),'#888')
o=Image.new('RGB',(3*540,3*675),'#888')
for k in range(9):
    i=Image.open(f'g/{k+2:02d}.jpg');i=i.resize((536,670));o.paste(i,(k%3*540,k//3*675))
o.save('hep.jpg',quality=88)
