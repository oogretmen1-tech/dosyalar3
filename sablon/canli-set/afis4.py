import base64,math
from afis import cek,C,glif,sc,yol
from shapely.affinity import translate,rotate
from shapely.geometry import Point
from shapely.ops import unary_union
u=lambda n:'data:image/jpeg;base64,'+base64.b64encode(open('im/'+n,'rb').read()).decode()
R=['#ff2450','#ff8a00','#ffc400','#1fae4b','#1583ff','#9433ee']
def dizi(t,cx,y,s,ls):
    L=[];x=0
    for h in t:
        if h==' ':x+=s*.27;continue
        g,w,U=glif(h);L.append((sc(g,s/U,-s/U,origin=(0,0)),x));x+=w*s+ls
    o=cx-(x-ls)/2;return [translate(g,o+q,y+(4 if i%2 else -4)) for i,(g,q) in enumerate(L)]
def petal(r):
    e=sc(Point(0,0).buffer(1,32),r*.27,r*.38);return [rotate(translate(e,0,-r*.62),i*45,origin=(0,0)) for i in range(8)]
PR=['#ff2450','#ff8a00','#ffc400','#1fae4b','#17b6e8','#2f62f0','#9433ee','#ff4fa3']
FA='''<filter id="ham" color-interpolation-filters="sRGB" x="-8%" y="-8%" width="116%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="7" result="d"/><feDisplacementMap in="SourceGraphic" in2="d" scale="9" xChannelSelector="R" yChannelSelector="G" result="s"/><feColorMatrix in="s" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0" result="sa"/><feGaussianBlur in="sa" stdDeviation="9" result="b1"/><feTurbulence type="fractalNoise" baseFrequency=".05 .09" numOctaves="3" seed="3" result="t"/><feColorMatrix in="t" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .22 0 0 0 0" result="ta"/><feComposite in="b1" in2="ta" operator="arithmetic" k1="0" k2="1" k3="1" k4="0" result="hh"/><feDiffuseLighting in="hh" surfaceScale="11" diffuseConstant="1.12" lighting-color="#fff" result="df"><feDistantLight azimuth="235" elevation="56"/></feDiffuseLighting><feBlend in="s" in2="df" mode="multiply" result="m"/><feComposite in="m" in2="sa" operator="in" result="mm"/><feSpecularLighting in="hh" surfaceScale="8" specularConstant=".42" specularExponent="22" lighting-color="#fff" result="sp"><feDistantLight azimuth="235" elevation="50"/></feSpecularLighting><feComposite in="sp" in2="sa" operator="in" result="ss"/><feGaussianBlur in="sa" stdDeviation="6" result="g0"/><feOffset in="g0" dx="3" dy="10" result="g1"/><feColorMatrix in="g1" type="matrix" values="0 0 0 0 .35 0 0 0 0 .15 0 0 0 0 0 0 0 0 .55 0" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="mm"/><feMergeNode in="ss"/></feMerge></filter>'''
PT='''<pattern id="nk" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="7" cy="7" r="4.6" fill="#fff" fill-opacity=".8"/><circle cx="20" cy="20" r="4.6" fill="#fff" fill-opacity=".8"/></pattern><pattern id="cz" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="22" fill="#fff" fill-opacity=".4"/></pattern><pattern id="dl" width="36" height="18" patternUnits="userSpaceOnUse"><path d="M0 9Q9 -2 18 9T36 9" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="4"/></pattern><pattern id="yl" width="34" height="34" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><path d="M17 6l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" fill="#fff" fill-opacity=".8"/></pattern>'''
FB='''<filter id="kg" color-interpolation-filters="sRGB" x="-8%" y="-8%" width="116%" height="122%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="5" result="n"/><feDiffuseLighting in="n" surfaceScale=".9" diffuseConstant="1.15" lighting-color="#fff" result="l"><feDistantLight azimuth="235" elevation="60"/></feDiffuseLighting><feBlend in="SourceGraphic" in2="l" mode="multiply" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in" result="mm"/><feDropShadow in="SourceAlpha" dx="2" dy="6" stdDeviation="4" flood-color="#001c3a" flood-opacity=".6" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="mm"/></feMerge></filter>'''
def sayfa(bg,df,ust,pg,pill,alt,cta='PDF isteyen yorumlara PDF yazsın',im='@snfn_ogretmeni · dijitalogretmen.org'):
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>{C}*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;{bg}}}svg{{position:absolute;inset:0}}.p{{position:absolute;left:0;right:0;top:392px;text-align:center}}.p span{{display:inline-block;background:{pill};color:#fff;font-size:35px;font-weight:700;border-radius:40px;padding:8px 40px;box-shadow:0 6px 12px #0005}}
.g{{position:absolute;left:42px;right:42px;top:482px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px 20px}}.g img{{width:100%;height:332px;object-fit:cover;display:block;border-radius:10px;border:5px solid #fff;box-shadow:0 7px 14px #0006}}
.a{{position:absolute;left:0;right:0;bottom:0;height:136px;background:{alt};color:#fff;text-align:center;padding-top:14px}}.a b{{display:block;font-size:41px;font-weight:700;color:#ffe14a;line-height:1.3}}.a i{{font-style:normal;font-size:29px;font-weight:600}}</style><body><svg viewBox="0 0 1080 1350" width="1080" height="1350"><defs>{df}</defs>{ust}</svg><div class="p"><span>1. Sınıf · Türkçe ve Matematik · 25 Sayfa</span></div><div class="g">{"".join(f'<img src="{p}">' for p in pg)}</div><div class="a"><b>{cta}</b><i>{im}</i></div></body>'''
def hamur(b1,b2,pg):
    o=''
    for cx in(112,968):
        o+=f'<g transform="translate({cx} 128) rotate({-8 if cx<500 else 8})">'+''.join(f'<path d="{yol(p)}" fill="{PR[i]}" filter="url(#ham)"/>' for i,p in enumerate(petal(112)))+f'<circle r="33" fill="#ffd000" filter="url(#ham)"/></g>'
    for k,(t,y,s) in enumerate(((b1,178,184),(b2,355,152))):
        for i,a in enumerate(dizi(t,540,y,s,13)):o+=f'<path d="{yol(a.buffer(s*.035))}" fill="{R[(i+k*3)%6]}" filter="url(#ham)"/>'
    return sayfa('background:repeating-conic-gradient(from 0deg at 50% 15%,#ffe272 0 9deg,#ffd43b 9deg 18deg)',FA,o,pg,'#c2185b','#12305c')
def kagit(b1,b2,pg):
    o='<rect width="1080" height="1350" fill="#22b8f5"/>'
    for i,(y,c) in enumerate(((250,'#0c9be6'),(350,'#0a86dc'),(620,'#0a72cf'),(900,'#0b5fbd'))):
        d=f'M-20 {y}'+''.join(f'Q{x+45} {y-46 if (x//90+i)%2==0 else y+46} {x+90} {y}' for x in range(-20,1100,90))+'V1400H-20Z';o+=f'<path d="{d}" fill="{c}" filter="url(#kg)"/>'
    for cx in(112,968):
        o+=f'<g transform="translate({cx} 122) rotate({-8 if cx<500 else 8}) scale(.86)">'+f'<path d="{yol(unary_union(petal(116)).buffer(9))}" fill="#fff" filter="url(#kg)"/>'
        for i,p in enumerate(petal(116)):o+=f'<path d="{yol(p)}" fill="{PR[i]}" filter="url(#kg)"/>'
        for i,p in enumerate(petal(72)):o+=f'<path d="{yol(rotate(p,22,origin=(0,0)))}" fill="{PR[(i+4)%8]}" filter="url(#kg)"/>'
        o+='<circle r="24" fill="#ffd000" filter="url(#kg)"/></g>'
    ds=['nk','cz','dl','yl']
    for k,(t,y,s) in enumerate(((b1,178,184),(b2,355,152))):
        A=dizi(t,540,y,s,13)
        for i,a in enumerate(A):o+=f'<path d="{yol(a.buffer(s*.1))}" fill="#fff" filter="url(#kg)"/>'
        for i,a in enumerate(A):
            c=R[(i+k*3)%6];o+=f'<path d="{yol(a.buffer(s*.045))}" fill="{c}" filter="url(#kg)"/><path d="{yol(a.buffer(s*.045))}" fill="#000" fill-opacity=".28"/><g filter="url(#kg)"><path d="{yol(a.buffer(s*.006))}" fill="{c}" fill-rule="evenodd"/><path d="{yol(a.buffer(s*.006))}" fill="url(#{ds[(i+k)%4]})" fill-rule="evenodd"/></g>'
    return sayfa('background:#0b5fbd',FB+PT,o,pg,'#ff2f6e','#c2185b')
if __name__=='__main__':
    pg=[u(f'm_c-fasikul-{n:02d}.jpg') for n in(1,2,7,9,13,15,21,23)]
    cek(kagit('Ç Sesi','Fasikülü',pg),'afis-kagit.jpg')
