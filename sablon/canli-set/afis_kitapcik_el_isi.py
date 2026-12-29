import os
SR=open('kareler.py').read().split("N,Z,K='nok'")[0];exec(SR)
import afis4 as B
yaz0=A.yazi_ if hasattr(A,'yazi_') else A.yazi
RK=['#e8274f','#f57c00','#1f9b4a','#1f6fe0','#8a3be0','#e0308a']
AH='''<filter id="ah" color-interpolation-filters="sRGB" x="-6%" y="-6%" width="112%" height="125%"><feTurbulence type="fractalNoise" baseFrequency=".008 .16" numOctaves="4" seed="8" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .36 0 0 0 0 .17 0 0 0 0 .03 1.9 0 0 0 -.72" result="k"/><feComposite in="k" in2="SourceAlpha" operator="in" result="kk"/><feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/><feSpecularLighting in="b" surfaceScale="4" specularConstant=".5" specularExponent="18" lighting-color="#fff" result="s"><feDistantLight azimuth="235" elevation="45"/></feSpecularLighting><feComposite in="s" in2="SourceAlpha" operator="in" result="ss"/><feDropShadow in="SourceGraphic" dx="0" dy="8" stdDeviation="6" flood-color="#000" flood-opacity=".5" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="kk"/><feMergeNode in="ss"/></feMerge></filter><filter id="oy" color-interpolation-filters="sRGB"><feDropShadow dx="0" dy="2" stdDeviation="1" flood-color="#fff" flood-opacity=".7"/></filter>'''
def kup(t,cx,y,b,ar,bos,bk=0):
    W=sum(bos if h==' ' else b+ar for h in t)-ar;x=cx-W/2;r='';i=0
    for h in t:
        if h==' ':x+=bos;continue
        al=(-3,2.4,-1.6,3,-2.6)[i%5];c=RK[(i+bk)%6]
        g,w,U=A.glif(h);s=b*.8;g=A.sc(g,s/U,-s/U,origin=(0,0));q=g.bounds
        dx=-(q[0]+q[2])/2;dy=b*.27 if h not in 'çğpyşı' else b*.27
        dy=-(q[1]+q[3])/2 if h in 'ÇçpğyŞş' else dy
        g=translate(g,dx,dy)
        r+=f'<g transform="translate({x+b/2:.1f} {y}) rotate({al})"><rect x="{-b/2}" y="{-b/2}" width="{b}" height="{b}" rx="{b*.13}" fill="#f6cf93" filter="url(#ah)"/><rect x="{-b*.41}" y="{-b*.41}" width="{b*.82}" height="{b*.82}" rx="{b*.09}" fill="#fff3d8" stroke="{c}" stroke-width="{b*.05}"/><path d="{yol(g.buffer(b*.008))}" fill="{c}" fill-rule="evenodd"/></g>';x+=b+ar;i+=1
    return r
def raf(y): return f'<rect x="20" y="{y}" width="1040" height="34" rx="7" fill="#e6a55c" filter="url(#ah)"/><rect x="20" y="{y+34}" width="1040" height="20" fill="#000" opacity=".22"/>'
def kitaplik(pg):
    ust=''.join(f'<rect x="{x}" y="-10" width="176" height="1240" fill="#b9743a" filter="url(#ah)"/>' for x in range(-6,1090,181))
    X=[48,300,552,804];im=''
    for i,p in enumerate(pg): im+=f'<img src="{p}" style="left:{X[i%4]}px;top:{456 if i<4 else 838}px">'
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>{A.C}*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:#8a5226}}svg{{position:absolute;inset:0}}img{{position:absolute;width:228px;height:323px;object-fit:cover;border-radius:3px 8px 8px 3px;border-left:9px solid #fff;box-shadow:0 0 0 2px #fff,8px 8px 14px #000a}}.p{{position:absolute;left:0;right:0;top:372px;text-align:center}}.p span{{display:inline-block;background:#ffcf14;color:#5a2a06;font-size:33px;font-weight:700;border-radius:12px;padding:6px 38px;box-shadow:0 5px 9px #0008}}.a{{position:absolute;left:0;right:0;bottom:0;height:134px;background:#1f7a3d;color:#fff;text-align:center;padding-top:14px;box-shadow:0 -5px 12px #0007}}.a b{{display:block;font-size:41px;font-weight:700;color:#ffe14a;line-height:1.3}}.a i{{font-style:normal;font-size:29px;font-weight:600}}</style><body><svg viewBox="0 0 1080 1350" width="1080" height="1350"><defs>{AH}</defs>{ust}<rect width="1080" height="1350" fill="#fff0c0" opacity=".05"/>{raf(781)}{raf(1163)}{kup("Ç Sesi",540,106,150,18,60)}{kup("Okuma",540-0,0,1,1,1) if 0 else ""}{kup("Okuma Kitapçığı",540,280,69,1.8,22,2)}</svg><div class="p"><span>1. Sınıf · Hece, Kelime, Metin · 24 Sayfa</span></div>{im}<div class="a"><b>PDF isteyen yorumlara PDF yazsın</b><i>@snfn_ogretmeni · dijitalogretmen.org</i></div></body>'''
def kesme(pg):
    B.R[:]=['#ff2450','#1583ff','#1fae4b','#9433ee','#ff4fa3','#ff6a00']
    h=B.kagit('Ç Sesi','El İşi',pg)
    for a,b in (('#22b8f5','#ffe04a'),('#0c9be6','#ffd021'),('#0a86dc','#ffbf0f'),('#0a72cf','#ffad0a'),('#0b5fbd','#ff9d0a')):h=h.replace(a,b)
    h=h.replace('1. Sınıf · Türkçe ve Matematik · 25 Sayfa','1. Sınıf · 16 Hazır Kalıp · 17 Sayfa').replace('height:136px;background:#c2185b','height:136px;background:#1450b8').replace('background:#ff2f6e','background:#c2185b')
    h=h.replace('top:392px','top:405px')
    h=h.replace('<div class="g">',f'<img src="{u("maske_t.png")}" style="position:absolute;left:30px;top:474px;width:500px;height:350px;object-fit:contain;filter:drop-shadow(0 0 0 #fff) drop-shadow(0 9px 10px #6a3a00aa);z-index:3"><div class="g"><b style="grid-column:span 2;height:332px"></b>')
    return h
k1=kitaplik([u(f'mk_{n:02d}.jpg') for n in(1,4,5,10,12,17,18,22)]);k2=kesme([u(f'me_{n:02d}.jpg') for n in(3,9,8,11,13,17)])
A.cek(k1,'afis-kitapcik.jpg');A.cek(k2,'afis-el-isi.jpg')
