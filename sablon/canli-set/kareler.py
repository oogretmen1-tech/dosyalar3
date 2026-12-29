import afis as A,base64,os
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely.affinity import rotate,translate
from playwright.sync_api import sync_playwright
u,yol=A.u,A.yol
D=lambda g,c,st=4,w=3:f'<path d="{yol(g)}" fill="{c}" filter="url(#kece)"/><path d="{yol(g.buffer(-st))}" fill="none" stroke="#fff" stroke-width="{w}" stroke-dasharray="11 8" stroke-linecap="round"/>'
def kitap(cx,cy,al,c1,c2):
    y=lambda *p:Polygon(p).buffer(7).buffer(-3)
    sol=y((-2,-48),(-30,-62),(-84,-56),(-84,46),(-30,40),(-2,56));sag=y((2,-48),(30,-62),(84,-56),(84,46),(30,40),(2,56))
    k=y((0,-50),(-94,-62),(-94,62),(0,72),(94,62),(94,-62));t=lambda g:translate(rotate(g,al,origin=(0,0)),cx,cy)
    r=f'<path d="{yol(t(k).buffer(9))}" fill="#fff8e6" filter="url(#alt)"/>'+D(t(k),c1)
    r+=D(t(sol),'#fff3cf',5)+D(t(sag),'#fff3cf',5)
    for s in(-1,1):
        for q,c in enumerate((c2,'#2368e8','#1f9b4a')):
            g=t(Polygon([(s*18,-34+q*27),(s*72,-40+q*27),(s*72,-27+q*27),(s*18,-21+q*27)]).buffer(2));r+=f'<path d="{yol(g)}" fill="{c}" filter="url(#kece)"/>'
    return r
def yildiz(cx,cy,r,c,al=0):
    import math
    g=Polygon([(cx+(r if i%2==0 else r*.52)*math.sin(math.radians(i*36+al)),cy-(r if i%2==0 else r*.52)*math.cos(math.radians(i*36+al))) for i in range(10)]).buffer(4)
    return f'<path d="{yol(g.buffer(6))}" fill="#fff8e6" filter="url(#alt)"/>'+D(g,c,6)
def afis(b1,b2,s2,serit,sf,zem,kur,alt,sus,r1,r2):
    h=A.afis(b1,'',serit,sf,'PDF isteyen yorumlara PDF yazsın','@snfn_ogretmeni · dijitalogretmen.org',kur=kur,r1=r1)
    i=h.index('<rect width="1080" height="1350" fill="#12b3c7"/>');j=h.index('</svg><div class="s">')
    svg=f'<rect width="1080" height="1350" fill="{zem}"/><rect width="1080" height="1350" fill="url(#zem2)"/><rect width="1080" height="1350" filter="url(#dok)" opacity=".5"/>{sus}{A.yazi(b1,540,178,182,r1)}{A.yazi(b2,540,360 if s2>100 else 338,s2,r2,ls=9 if s2>100 else 5)}'
    h=h[:i]+svg+h[j:]
    h=h.replace('</defs><rect','<pattern id="zem2" width="54" height="54" patternUnits="userSpaceOnUse"><rect width="27" height="54" fill="#fff" fill-opacity=".17"/><rect width="54" height="27" fill="#fff" fill-opacity=".17"/></pattern></defs><rect',1).replace('height:136px;background:#c2185b',f'height:136px;background:{alt}')
    return h
A.yazi_=A.yazi
_y=A.yazi
A.yazi=lambda t,*a,**k:_y(t,*a,**k) if t.strip() else ''
N,Z,K='nok','ciz','kar'
P1=afis('Ç Sesi','Okuma Kitapçığı',93,['1. Sınıf','Hece · Kelime · Metin','24 Sayfa'],[u(f'mk_{n:02d}.jpg') for n in(1,4,5,10,12,17,18,22)],'#ff9d1c','kd_mav.jpg','#c2185b',
 kitap(110,120,-9,'#e8274f','#ff8a00')+kitap(970,120,9,'#e8274f','#ff8a00'),
 [('#2368e8',N),('#2368e8',Z),('#2368e8',K),('#2368e8',N),('#2368e8',Z)],[('#e8274f',Z),('#7a3fe0',N),('#1f9b4a',K),('#ff2f8a',Z),('#2368e8',N)])
P2=afis('Ç Sesi','El İşi',168,['1. Sınıf','16 Hazır Kalıp','17 Sayfa'],[u(f'me_{n:02d}.jpg') for n in(2,3,8,9,11,12,13,17)],'#35b65a','kd_kir.jpg','#6a2fc4',
 A.yaprak(52,240,44,-40,'#ffc21a')+A.yaprak(1028,240,44,40,'#ffc21a')+A.cicek(114,118,104,-8)+A.cicek(966,118,104,8)+A.cicek(152,330,50,10)+A.cicek(928,330,50,-10),
 [('#7a3fe0',N),('#7a3fe0',Z),('#7a3fe0',K),('#7a3fe0',N),('#7a3fe0',Z)],[('#ff2f5e',Z),('#ff8a00',N),('#2368e8',K),('#ff2f8a',N),('#ff8a00',Z)])
def tek(n): return f'<!DOCTYPE html><style>*{{margin:0}}body{{width:1080px;height:1350px;background:#c2185b;overflow:hidden}}img{{position:absolute;left:50%;top:0;transform:translateX(-50%);height:1350px}}</style><img src="{u(n)}">'
def son(L,w,bg): return f'<!DOCTYPE html><meta charset="utf-8"><style>{A.C}*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi}}body{{width:1080px;height:1350px;background:{bg};overflow:hidden;position:relative}}h2{{text-align:center;color:#ffe14a;font-size:64px;font-weight:800;padding-top:26px}}.h{{position:absolute;left:16px;right:16px;top:126px;height:1068px;display:flex;flex-wrap:wrap;justify-content:center;align-content:space-evenly;gap:0 13px}}.h img{{width:{w}px;border-radius:5px;display:block}}.a{{position:absolute;left:0;right:0;bottom:0;height:138px;background:#12305c;color:#fff;text-align:center;padding-top:14px}}.a b{{display:block;font-size:40px;font-weight:700;color:#ffe14a;line-height:1.3}}.a i{{font-style:normal;font-size:29px;font-weight:600}}</style><h2>Kaydet, zümrene gönder</h2><div class="h">{"".join(f"<img src={u(n)!r}>" for n in L)}</div><div class="a"><b>Takip et, yorumlara PDF yaz</b><i>@snfn_ogretmeni · dijitalogretmen.org</i></div>'
S={'kitapcik':[P1]+[tek(f'Lk_{n:02d}.jpg') for n in(4,5,7,10,12,17,18,22)]+[son([f'mk_{n:02d}.jpg' for n in range(1,25)],160,'#1f6fd6')],
   'elisi':[P2]+[tek(f'Le_{n:02d}.jpg') for n in(2,3,5,8,9,11,13,17)]+[son([f'me_{n:02d}.jpg' for n in range(1,18)],160,'#7a3fe0')]}
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-gpu']);pg=br.new_page(viewport={'width':1080,'height':1350})
    for k,l in S.items():
        os.makedirs('gon-'+k,exist_ok=True)
        for i,h in enumerate(l,1):
            open('g.html','w').write(h);pg.goto('file://'+os.path.abspath('g.html'));pg.evaluate('Promise.all([...document.images].map(i=>i.decode()))');pg.wait_for_timeout(500);pg.screenshot(path=f'gon-{k}/c-{k}-{i:02d}.jpg',type='jpeg',quality=93)
