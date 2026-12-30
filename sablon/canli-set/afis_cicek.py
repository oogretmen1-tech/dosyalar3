import random,math
from afis import *
from shapely.geometry import Point
def papatya(x,y,r,al,ta,go):
    p=''.join(f'<ellipse cx="0" cy="{-r*.62:.1f}" rx="{r*.27:.1f}" ry="{r*.40:.1f}" transform="rotate({al+i*45})"/>' for i in range(8))
    return f'<g transform="translate({x:.1f} {y:.1f})"><g fill="{ta}">{p}</g><circle r="{r*.30:.1f}" fill="{go}"/></g>'
def harfler(t,cx,y,s,zemin,ton,ls,seed,k):
    random.seed(seed);L=[];x=0
    for h in t:
        if h==' ':x+=s*.26;continue
        g,w,U=glif(h);g=sc(g,s/U,-s/U,origin=(0,0));L.append((g.buffer(s*.006),x));x+=w*s+ls
    o=cx-(x-ls)/2;T=unary_union([translate(g,o+q,y) for g,q in L])
    a,b,c,d=T.bounds;F='';pts=[]
    for _ in range(9000):
        px,py=random.uniform(a,c),random.uniform(b,d);r=random.choice([21,18,15,12,9])*s/180
        if T.buffer(-r*.92).contains(Point(px,py)) and all(math.hypot(px-u_,py-v)>(r+q)*1.06 for u_,v,q in pts):
            pts.append((px,py,r));ta,go=random.choice(ton);F+=papatya(px,py,r,random.randint(0,44),ta,go)
    p=yol(T)
    return f'''<path d="{yol(T.buffer(s*.085))}" fill="#fff" filter="url(#g1)"/><clipPath id="{k}"><path d="{p}" clip-rule="evenodd"/></clipPath><path d="{p}" fill="{zemin}" fill-rule="evenodd"/><g clip-path="url(#{k})">{F}</g><path d="{p}" fill="none" stroke="{zemin}" stroke-width="1" stroke-linejoin="round"/>'''
def afis2(sahne,b1,b2,bilgi,sayfa,ust):
    k=''.join(f'<img src="{q}">' for q in sayfa)
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>{C}*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi}}body{{width:1080px;height:1350px;overflow:hidden;position:relative}}.b{{position:absolute;left:0;top:{ust}px;width:1080px}}svg{{position:absolute;inset:0}}
.i{{position:absolute;left:0;right:0;top:322px;display:flex;justify-content:center;gap:16px}}.i span{{background:#fff;color:#123a78;font-weight:700;font-size:28px;padding:5px 24px;border-radius:40px;box-shadow:0 4px 10px #00305a55}}
.k{{position:absolute;left:50px;right:50px;top:1006px;display:grid;grid-template-columns:repeat(5,1fr);gap:34px}}.k img{{width:100%;display:block;border-radius:10px;border:4px solid #fff;box-shadow:0 8px 18px #00263acc}}
.a{{position:absolute;left:0;right:0;bottom:0;height:98px;background:#123a78;color:#fff;text-align:center;padding-top:6px}}.a b{{display:block;font-size:37px;font-weight:700;color:#ffe14a;line-height:1.25}}.a span{{font-size:26px;font-weight:600}}</style><body><img class="b" src="{sahne}"><svg viewBox="0 0 1080 1350" width="1080" height="1350"><defs><filter id="g1" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="8" stdDeviation="7" flood-color="#00305a" flood-opacity=".5"/></filter></defs>{harfler(b1,540,142,150,'#e0123f',[('#fff','#ffc21a'),('#ffb3cf','#ffe14a'),('#ffd21f','#ff7a00')],14,3,'c1')}{harfler(b2,540,290,152,'#6a25c9',[('#fff','#ffc21a'),('#ffd21f','#ff7a00'),('#ff9fd0','#ffe14a')],14,21,'c2')}</svg><div class="i">{''.join(f'<span>{x}</span>' for x in bilgi)}</div><div class="k">{k}</div><div class="a"><b>PDF isteyen yorumlara PDF yazsın</b><span>@snfn_ogretmeni · dijitalogretmen.org</span></div></body>'''
if __name__=='__main__':
    cek(afis2(u('f1.jpg'),'Ç Sesi','Fasikülü',['1. Sınıf','Türkçe + Matematik','25 Sayfa'],[u(f'm_c-fasikul-{n:02d}.jpg') for n in(2,7,13,15,23)],-172),'/home/claude/k/c-fasikulu-kapak-cicekli.jpg')
