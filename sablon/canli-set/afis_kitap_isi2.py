from afis_cicek import *
def duz(t,cx,y,s,ic,dis,ls,k=.075,golge='g1'):
    L=[];x=0
    for h in t:
        if h==' ':x+=s*.28;continue
        g,w,U=glif(h);L.append((sc(g,s/U,-s/U,origin=(0,0)).buffer(s*.006),x));x+=w*s+ls
    o=cx-(x-ls)/2;T=unary_union([translate(g,o+q,y) for g,q in L])
    return f'<path d="{yol(T.buffer(s*k))}" fill="{dis}" filter="url(#{golge})"/><path d="{yol(T)}" fill="{ic}" fill-rule="evenodd"/>'
GO='<filter id="g1" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="8" stdDeviation="6" flood-color="#000" flood-opacity=".45"/></filter>'
AH=re.search(r"AH='''(.*?)'''",open('afis_kitapcik_el_isi.py').read(),re.S)[1]
def sar(css,svg,ic,alt,zem):
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>{C}*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{zem}}}svg.z{{position:absolute;inset:0}}img{{position:absolute;display:block}}
.i{{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:16px}}.i span{{font-weight:700;font-size:31px;padding:6px 26px;border-radius:40px}}
.a{{position:absolute;left:0;right:0;bottom:0;height:104px;background:{alt};color:#fff;text-align:center;padding-top:9px}}.a b{{display:block;font-size:37px;font-weight:700;color:#ffe14a;line-height:1.25}}.a span{{font-size:26px;font-weight:600}}{css}</style><body><svg class="z" viewBox="0 0 1080 1350" width="1080" height="1350"><defs>{AH}{GO}</defs>{svg}</svg>{ic}<div class="a"><b>PDF isteyen yorumlara PDF yazsın</b><span>@snfn_ogretmeni · dijitalogretmen.org</span></div></body>'''
def im(p,x,alt,h,ek=''): return f'<img src="{u(p)}" style="height:{h}px;left:{x-h*.353:.0f}px;top:{alt-h}px;{ek}">'
def kitapcik(bas1,bas2,bilgi,kapak,yan):
    s=''.join(f'<rect x="{x}" y="-10" width="176" height="1270" fill="#8a4f24" filter="url(#ah)"/>' for x in range(-6,1090,181))
    s+=duz(bas1,540,170,172,'#ffd21f','#3a1c08',10)+duz(bas2,540,304,98,'#ffffff','#3a1c08',5)
    s+='<rect x="20" y="1180" width="1040" height="40" rx="7" fill="#e6a55c" filter="url(#ah)"/>'
    p=''.join(im(q,x,1180,h) for q,x,h in yan)+im(kapak,540,1180,730)
    return sar('img{border-radius:3px 9px 9px 3px;box-shadow:0 0 0 3px #fff,0 6px 20px #000b}.i{top:372px}.i span{background:#fff3d8;color:#4a2408}',s,f'<div class="i">{"".join(f"<span>{b}</span>" for b in bilgi)}</div>{p}','#4a2408','#5a3014')
def elisi(b1,b2,bilgi,maske,yan,alt):
    s=''.join(f'<path d="M0 {y}Q90 {y-46} 180 {y}T360 {y}T540 {y}T720 {y}T900 {y}T1080 {y}V1350H0Z" fill="{c}" filter="url(#g1)"/>' for y,c in((250,'#7733cf'),(560,'#6826bd'),(880,'#591ca8')))
    s+=duz(b1,540,164,176,'#ffffff','#2c0a63',12)+duz(b2,540,340,172,'#ffd21f','#2c0a63',12)
    p=''.join(f'<img class="s" src="{u(q)}" style="height:390px;left:{x-138}px;top:486px;transform:rotate({a}deg)">' for q,x,a in yan)
    p+=f'<img src="{u(maske)}" style="left:290px;top:470px;width:500px;height:440px;object-fit:contain;filter:drop-shadow(0 9px 10px #1c0445aa)">'
    p+=''.join(f'<img class="s" src="{u(q)}" style="height:310px;left:{40+i*(219+41.3):.0f}px;top:918px">' for i,q in enumerate(alt))
    return sar('.s{border-radius:10px;box-shadow:0 0 0 3px #fff,0 7px 16px #1c0445cc}.i{top:404px}.i span{background:#fff;color:#4a1496}',s,f'<div class="i">{"".join(f"<span>{b}</span>" for b in bilgi)}</div>{p}','#2c0a63','#8a45e6')
if __name__=='__main__':
    cek(kitapcik('Ç Sesi','Okuma Kitapçığı',['1. Sınıf','Hece, Kelime, Metin','24 Sayfa'],'hk_01.jpg',[('hk_04.jpg',192,500),('hk_18.jpg',888,500),('hk_10.jpg',300,615),('hk_17.jpg',780,615)]),'/home/claude/k/c-okuma-kitapcigi-kapak.jpg')
    cek(elisi('Ç Sesi','El İşi',['1. Sınıf','16 Hazır Kalıp','17 Sayfa'],'maske_t.png',[('me_03.jpg',172,-6),('me_09.jpg',908,6)],['me_08.jpg','me_11.jpg','me_13.jpg','me_17.jpg']),'/home/claude/k/c-el-isi-kapak.jpg')
