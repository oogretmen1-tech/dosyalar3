import os,re,base64,io,math,sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
from shapely.affinity import translate
from playwright.sync_api import sync_playwright
C=open('im/meb-okul-yazisi.css').read()
fonts={}
for m in re.finditer(r'@font-face\s*{(.*?)}',C,re.S):
    w=re.search(r'font-weight:\s*(\d+)',m[1])[1];b=re.search(r'base64,([^)\'"]+)',m[1])[1];fonts.setdefault(w,[]).append(TTFont(io.BytesIO(base64.b64decode(b))))
def glif(h,w='800'):
    for f in fonts[w]:
        n=f.getBestCmap().get(ord(h))
        if n:
            gs=f.getGlyphSet();p=DecomposingRecordingPen(gs);gs[n].draw(p);U=f['head'].unitsPerEm
            cs=[];c=[]
            for op,a in p.value:
                if op=='moveTo':c=[a[0]]
                elif op=='lineTo':c.append(a[0])
                elif op in('curveTo','qCurveTo'):
                    if op=='qCurveTo':
                        P=[c[-1]]+list(a);segs=[];s=P[0]
                        off=P[1:-1];e=P[-1]
                        for i,o in enumerate(off):
                            en=e if i==len(off)-1 else ((o[0]+off[i+1][0])/2,(o[1]+off[i+1][1])/2)
                            segs.append((s,o,en));s=en
                        for s0,o,en in segs:
                            c+=[((1-t)**2*s0[0]+2*t*(1-t)*o[0]+t*t*en[0],(1-t)**2*s0[1]+2*t*(1-t)*o[1]+t*t*en[1]) for t in [k/10 for k in range(1,11)]]
                    else:
                        s0=c[-1];a1,a2,en=a
                        c+=[tuple((1-t)**3*s0[i]+3*t*(1-t)**2*a1[i]+3*t*t*(1-t)*a2[i]+t**3*en[i] for i in(0,1)) for t in [k/12 for k in range(1,13)]]
                elif op in('closePath','endPath'):
                    if len(c)>2:cs.append(Polygon(c).buffer(0))
            g=None
            for q in sorted(cs,key=lambda q:-q.area): g=q if g is None else (g.difference(q) if g.contains(q.representative_point()) else g.union(q))
            return g,gs[n].width/U,U
    raise KeyError(h)
from shapely.affinity import scale as sc
def yol(g):
    r=''
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        for k in [q.exterior]+list(q.interiors): r+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in k.coords)+'Z'
    return r
def yazi(t,cx,y,s,renk,ls=12):
    L=[];x=0
    for h in t:
        if h==' ':x+=s*.26;continue
        g,w,U=glif(h);g=sc(g,s/U,-s/U,origin=(0,0));L.append([h,g.buffer(s*.012),x]);x+=w*s+ls
    W=x-ls;o=cx-W/2;out=['','','']
    A=[translate(g,o+x,y+(-5 if i%2 else 5)) for i,(h,g,x) in enumerate(L)]
    krem=unary_union([a.buffer(s*.095) for a in A])
    out=f'<path d="{yol(krem)}" fill="#fff8e6" filter="url(#alt)"/><path d="{yol(krem.buffer(-s*.03))}" fill="none" stroke="#e7b96a" stroke-width="3" stroke-dasharray="13 9" stroke-linecap="round"/>'
    for i,a in enumerate(A):
        c,d=renk[i%len(renk)]
        out+=f'<g filter="url(#kece)"><path d="{yol(a)}" fill="{c}" fill-rule="evenodd"/><path d="{yol(a)}" fill="url(#{d})" fill-rule="evenodd"/></g><path d="{yol(a.buffer(-s*.036))}" fill="none" stroke="#fff" stroke-width="3.6" stroke-dasharray="13 9" stroke-linecap="round"/>'
    return out
def cicek(cx,cy,r,al=0):
    R=['#ff3b5c','#ff8a1f','#ffd21f','#35c46a','#27b4ee','#3a6df0','#a14df0','#ff5fae'];o='';kr=[]
    from shapely.geometry import Point
    from shapely.affinity import rotate
    P=[]
    for i in range(8):
        e=sc(Point(0,0).buffer(1,32),r*.27,r*.37);e=translate(e,0,-r*.6);P.append(translate(rotate(e,i*45+al,origin=(0,0)),cx,cy))
    m=Point(cx,cy).buffer(r*.27)
    k=unary_union(P+[m]).buffer(r*.07)
    o+=f'<path d="{yol(k)}" fill="#fff8e6" filter="url(#alt)"/>'
    for i,q in enumerate(P):o+=f'<path d="{yol(q)}" fill="{R[i]}" filter="url(#kece)"/><path d="{yol(q.buffer(-r*.055))}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 8" stroke-linecap="round"/>'
    return o+f'<path d="{yol(m)}" fill="#ffc21a" filter="url(#kece)"/><path d="{yol(m.buffer(-r*.05))}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="9 7" stroke-linecap="round"/>'
def yaprak(cx,cy,r,al,c='#2fb457'):
    d=f'M0 {-r}C{r*.75} {-r*.5} {r*.6} {r*.5} 0 {r}C{-r*.6} {r*.5} {-r*.75} {-r*.5} 0 {-r}Z'
    return f'<g transform="translate({cx} {cy}) rotate({al})"><path d="{d}" fill="#fff8e6" stroke="#fff8e6" stroke-width="13" filter="url(#alt)"/><path d="{d}" fill="{c}" filter="url(#kece)"/><path d="M0 {-r*.7}V{r*.7}" stroke="#fff" stroke-width="3.4" stroke-dasharray="10 8" stroke-linecap="round"/></g>'
DEF='''<defs><filter id="kece" color-interpolation-filters="sRGB" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="4" seed="4" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .12  0 0 0 0 .06  0 0 0 0 .1  1.3 0 0 0 -.56" result="k"/><feComposite in="k" in2="SourceAlpha" operator="in" result="kk"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 1.1 0 0 -.6" result="b"/><feComposite in="b" in2="SourceAlpha" operator="in" result="bb"/><feGaussianBlur in="SourceAlpha" stdDeviation="5" result="bl"/><feSpecularLighting in="bl" surfaceScale="5" specularConstant=".34" specularExponent="26" lighting-color="#fff" result="sp"><feDistantLight azimuth="235" elevation="48"/></feSpecularLighting><feComposite in="sp" in2="SourceAlpha" operator="in" result="ss"/><feDropShadow in="SourceGraphic" dx="0" dy="3" stdDeviation="2.5" flood-color="#3a1a00" flood-opacity=".5" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="kk"/><feMergeNode in="bb"/><feMergeNode in="ss"/></feMerge></filter>
<filter id="alt" color-interpolation-filters="sRGB" x="-10%" y="-10%" width="120%" height="125%"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="3" seed="9" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .55  0 0 0 0 .4  0 0 0 0 .2  .9 0 0 0 -.38" result="k"/><feComposite in="k" in2="SourceAlpha" operator="in" result="kk"/><feDropShadow in="SourceGraphic" dx="0" dy="9" stdDeviation="8" flood-color="#00304a" flood-opacity=".55" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="kk"/></feMerge></filter>
<filter id="dok"><feTurbulence type="fractalNoise" baseFrequency=".35 .9" numOctaves="3" seed="2"/><feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 .2  0 0 0 0 .35  .8 0 0 0 -.3"/></filter>
<pattern id="nok" width="30" height="30" patternUnits="userSpaceOnUse" patternTransform="rotate(20)"><circle cx="8" cy="8" r="5" fill="#fff" fill-opacity=".85"/><circle cx="23" cy="23" r="5" fill="#fff" fill-opacity=".85"/></pattern>
<pattern id="ciz" width="24" height="24" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="24" fill="#fff" fill-opacity=".42"/></pattern>
<pattern id="kar" width="34" height="34" patternUnits="userSpaceOnUse"><rect width="17" height="34" fill="#fff" fill-opacity=".28"/><rect width="34" height="17" fill="#fff" fill-opacity=".28"/></pattern>
<pattern id="duz2" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="none"/></pattern>
<pattern id="zem" width="54" height="54" patternUnits="userSpaceOnUse"><rect width="54" height="54" fill="#12b3c7"/><rect width="27" height="54" fill="#fff" fill-opacity=".13"/><rect width="54" height="27" fill="#fff" fill-opacity=".13"/></pattern></defs>'''
u=lambda n:'data:image/'+('png' if n.endswith('png') else 'jpeg')+';base64,'+base64.b64encode(open('im/'+n,'rb').read()).decode()
def afis(b1,b2,serit,sayfa,al1,al2,zem='#12b3c7',r1=None,r2=None,kur='kd_mor.jpg'):
    r1=r1 or [('#ff2f5e','nok'),('#ff2f5e','ciz'),('#ff2f5e','kar'),('#ff2f5e','nok'),('#ff2f5e','ciz')]
    r2=r2 or [('#ff8a00','ciz'),('#7a3fe0','nok'),('#ffb300','kar'),('#1f9b4a','ciz'),('#ff2f8a','nok'),('#2368e8','kar'),('#ff5a1f','ciz'),('#7a3fe0','nok')]
    s2=164 if len(b2)<=8 else 138
    tp=['#ffd21f','#ff5fae','#7ddc4a','#ff8a1f']
    kart=''.join(f'<div style="transform:rotate({(-1.6,1.3,-1.1,1.7)[i%4]*(1 if i<4 else -1)}deg)"><i style="background:{tp[(i+i//4)%4]}"></i><img src="{p}"></div>' for i,p in enumerate(sayfa))
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>{C}*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi}}body{{width:1080px;height:1350px;overflow:hidden;position:relative}}svg.z{{position:absolute;inset:0}}.s{{position:absolute;left:0;right:0;top:414px;height:78px;background:url({u(kur)}) center/100% 100%;color:#fff;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:space-around;padding:0 46px;box-shadow:0 7px 12px #00304a88;text-shadow:0 2px 4px #0008}}
.g{{position:absolute;left:40px;right:40px;top:520px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px 20px}}.g div{{position:relative;box-shadow:0 7px 13px #00263a99}}.g img{{width:100%;height:320px;display:block;object-fit:cover;border:5px solid #fff}}.g i{{position:absolute;left:50%;top:-13px;width:78px;height:26px;margin-left:-39px;opacity:.93;z-index:2;background-image:repeating-linear-gradient(45deg,#fff6 0 7px,#fff0 7px 14px)!important;box-shadow:0 2px 3px #0004}}
.a{{position:absolute;left:0;right:0;bottom:0;height:136px;background:#c2185b;color:#fff;text-align:center;padding-top:15px;box-shadow:0 -5px 12px #00304a77}}.a:before{{content:"";position:absolute;left:0;right:0;top:7px;border-top:3px dashed #fff9}}.a b{{display:block;font-size:40px;font-weight:700;color:#ffe14a;line-height:1.3}}.a span{{font-size:29px;font-weight:600}}</style><body><svg class="z" viewBox="0 0 1080 1350" width="1080" height="1350">{DEF}<rect width="1080" height="1350" fill="{zem}"/><rect width="1080" height="1350" fill="url(#zem)" style="mix-blend-mode:{'normal' if zem=='#12b3c7' else 'soft-light'}"/><rect width="1080" height="1350" filter="url(#dok)" opacity=".55"/>
{yaprak(50,240,44,-40)}{yaprak(1030,240,44,40)}{cicek(112,118,104,-8)}{cicek(968,118,104,8)}{yazi(b1,540,178,182,r1)}{yazi(b2,540,362,s2,r2)}</svg><div class="s">{''.join(f'<span>{x}</span>' for x in serit)}</div><div class="g">{kart}</div><div class="a"><b>{al1}</b><span>{al2}</span></div></body>'''
def cek(h,o):
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-gpu','--disable-partial-raster','--force-gpu-mem-available-mb=2000']);pg=br.new_page(viewport={'width':1080,'height':1350});open('g.html','w').write(h);pg.goto('file://'+os.path.abspath('g.html'));pg.evaluate('Promise.all([...document.images].map(i=>i.decode()))');pg.wait_for_timeout(600);pg.screenshot(path='/tmp/isit.png');pg.wait_for_timeout(1500);pg.screenshot(path=o,type='jpeg',quality=94)
if __name__=='__main__':
    cek(afis('Ç Sesi','Fasikülü',['1. Sınıf','Türkçe + Matematik','25 Sayfa'],[u(f'm_c-fasikul-{n:02d}.jpg') for n in(1,2,7,9,13,15,21,23)],'PDF isteyen yorumlara PDF yazsın','@snfn_ogretmeni · dijitalogretmen.org'),'afis.jpg')
