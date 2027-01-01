import math
from playwright.sync_api import sync_playwright
css=open('okul.css').read()
def star(R,r,n): return ' '.join(f"{(R if i%2==0 else r)*math.sin(math.pi*i/n):.1f},{-(R if i%2==0 else r)*math.cos(math.pi*i/n):.1f}" for i in range(2*n))
def b(t,y,s,f): return f'<text text-anchor="middle" y="{y}" font-size="{s}" font-weight="700" fill="{f}">{t}</text>'
h=f'''<meta charset=utf-8><style>{css}*{{margin:0}}text{{font-family:OkulYazisi!important}}</style><div id=a style="width:794px;height:1123px;position:relative"><img src="temiz.png" style="width:794px;height:1123px;display:block">
<svg style="position:absolute;inset:0" width=794 height=1123><g transform="translate(128,494) rotate(-8) scale(.88)">
<polygon points="{star(113,99,18)}" fill="#3d1590" transform="translate(0,5)" stroke="#3d1590" stroke-width=7 stroke-linejoin=round />
<polygon points="{star(113,99,18)}" fill="#ffd21f" stroke="#fff" stroke-width=6 stroke-linejoin=round />
<circle r=92 fill=none stroke="#6a2bd9" stroke-width=2.5 stroke-dasharray="1 7" stroke-linecap=round />
{b('Yepyeni',-15,35,'#6a2bd9')}{b('Hiç duyulmamış',17,18.5,'#2b1060')}{b('tekerlemeler',42,18.5,'#2b1060')}</g></svg></div>'''
open('k.html','w').write(h)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///home/claude/cikti/k.html');g.evaluate("document.fonts.ready");g.wait_for_timeout(600);g.locator('#a').screenshot(path='kapak-rozetli.png')
