from PIL import Image
import subprocess,base64
from playwright.sync_api import sync_playwright
im=Image.open('/mnt/user-data/uploads/ccb770b9-image.jpg').convert('RGB');W,H=im.size
c=Image.new('RGB',(W,1222));c.paste(im.crop((0,0,W,200)).resize((W,270),3),(0,0));c.paste(im.crop((0,200,W,H)),(0,270));c.save('a2.png')
subprocess.run('convert a2.png -modulate 100,122 -sigmoidal-contrast 2.5x60% -filter Lanczos -resize 250% -unsharp 0x1.4+0.6 -quality 93 kapak2.jpg',shell=True,check=True)
css=open('dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
u='data:image/jpeg;base64,'+base64.b64encode(open('kapak2.jpg','rb').read()).decode()
def yz(t,y,b,f):
    o=f'x="105" y="{y}" text-anchor="middle" font-size="{b}" font-weight="800" stroke-linejoin="round" letter-spacing="1"'
    return [f'<text {o} fill="#fff" stroke="#fff" stroke-width="6">{t}</text>',f'<text {o} fill="#12305c" stroke="#12305c" stroke-width="3.4">{t}</text>',f'<text {o} fill="{f}" stroke="{f}" stroke-width=".5">{t}</text>']
A=yz('Harf',34,27,'#ffd21f');B=yz('Tekerlemelerim',61,18.8,'#ff4b2e')
et=[('1. Sınıf','#6a35b0'),('29 Harf','#d9381e'),('29 Tekerleme','#1c7a3c'),('Yarıyıl Tatili','#b85400')]
h=f'''<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>*{{box-sizing:border-box;margin:0;padding:0}}@page{{size:A4;margin:0}}
.a4{{width:210mm;height:297mm;position:relative;overflow:hidden}}.a4>img,.a4>svg{{position:absolute;left:0;top:0;width:210mm;height:297mm}}
.e{{position:absolute;left:0;right:0;top:75mm;display:flex;justify-content:center;gap:2.5mm}}.e b{{color:#fff;font-size:22px;font-weight:700;border-radius:4mm;border:.8mm solid #fff;padding:1.4mm 3.6mm;white-space:nowrap}}
.i{{position:absolute;left:0;right:0;bottom:11mm;text-align:center}}.i span{{background:#12305c;color:#fff;border-radius:4mm;padding:1.6mm 6mm;font-size:15px;font-weight:600}}</style><body><section class="a4"><img src="{u}"><svg viewBox="0 0 210 297">{''.join(a+b for a,b in zip(A,B))}</svg><div class="e">{''.join(f'<b style="background:{r}">{t}</b>' for t,r in et)}</div><div class="i"><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span></div></section></body></html>'''
open('kapak2.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/k/kapak2.html' if __import__('os').path.exists('/root/k') else 'file:///home/claude/k/kapak2.html');g.wait_for_timeout(1200)
    g.locator('.a4').screenshot(path='kapak-harf-tekerlemelerim.png')
