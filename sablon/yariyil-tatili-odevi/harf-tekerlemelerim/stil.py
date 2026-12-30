import glob,re,os,base64
from playwright.sync_api import sync_playwright
S=[('titan-one',0,'#ffffff','#ffffff','#6a2bd9','#3d1590','#ff3d9a'),
('bangers',1,'#fff23a','#ffb300','#12305c','#0b1d3a','#6a2bd9'),
('dynapuff',0,'#ff7ac0','#f0127f','#ffffff','#a3005a','#6a2bd9'),
('lobster',0,'#ffffff','#e6f7ff','#0b3a9c','#06245f','#ff8a00'),
('sigmar-one',1,'#c58bff','#7a22e6','#ffffff','#3d1590','#ff3d9a'),
('cherry-bomb-one',0,'#ffb347','#ff6a00','#ffffff','#a83a00','#0b3a9c')]
def ff(d):
    fs=glob.glob(f'/root/k/font/node_modules/@fontsource/{d}/files/*-normal.woff2'); w=max(int(re.search(r'-(\d+)-normal',f)[1]) for f in fs); o=''
    for s,r in(('latin-ext','U+0100-02FF'),('latin','U+0000-00FF')):
        p=f'/root/k/font/node_modules/@fontsource/{d}/files/{d}-{s}-{w}-normal.woff2'
        if os.path.exists(p): o+=f"@font-face{{font-family:'{d}';src:url(data:font/woff2;base64,{base64.b64encode(open(p,'rb').read()).decode()});unicode-range:{r}}}"
    return o
def blok(i,s):
    d,cap,c1,c2,ol,ex,rb=s
    t1,t2=("HARF","TEKERLEMELERİ") if cap else ("Harf","Tekerlemeleri")
    def katman(sty,dy=0,x=''): return f'<g transform="translate(0,{dy})" {sty}><text class="a" x="105" y="54" {x}>{t1}</text><text class="b" x="105" y="82" {x}>{t2}</text></g>'
    e=''.join(katman(f'fill="{ex}" stroke="{ex}" stroke-width="3.4"',k*.45) for k in range(9,0,-1))
    return f'''<svg id="s{i}" viewBox="0 0 210 92" style="font-family:'{d}'"><defs><linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1"><stop offset=".15" stop-color="{c1}"/><stop offset=".85" stop-color="{c2}"/></linearGradient></defs>
<path d="M44,8 H166 L160,15.5 L166,23 H44 L50,15.5 Z" fill="{rb}" stroke="#fff" stroke-width="1.1" stroke-linejoin="round"/><text class="r" x="105" y="19" font-size="10" fill="#fff" text-anchor="middle">Hasan Öğretmen'den</text>
{e}{katman(f'fill="{ol}" stroke="{ol}" stroke-width="3.4"')}{katman(f'fill="url(#g{i})"')}</svg>'''
def kur(g,idx,h):
    pass
if __name__=='__main__':
    u='data:image/jpeg;base64,'+base64.b64encode(open('/root/k/kapak2.jpg','rb').read()).decode()
    b=''.join(f'<div class="k"><img src="{u}"><b>{i}</b>{blok(i,s)}</div>' for i,s in enumerate(S,1))
    open('/root/k/stil.html','w').write('<!DOCTYPE html><meta charset="utf-8"><style>'+''.join(ff(s[0]) for s in S)+'''*{margin:0;box-sizing:border-box}body{width:1200px;display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px;background:#fff}.k{position:relative;height:500px;overflow:hidden;border-radius:16px}.k img{position:absolute;left:0;top:-45px;width:100%}.k svg{position:absolute;left:0;top:12px;width:100%}.k>b{position:absolute;right:12px;bottom:12px;width:60px;height:60px;border-radius:50%;background:#fff;color:#12305c;font:bold 38px Arial;display:flex;align-items:center;justify-content:center;z-index:2}text{text-anchor:middle;stroke-linejoin:round}</style>'''+b)
    with sync_playwright() as p:
        x=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=x.new_page(viewport={'width':1200,'height':1000},device_scale_factor=1.5);g.goto('file:///root/k/stil.html');g.wait_for_timeout(1000)
        print(g.evaluate('''()=>[...document.querySelectorAll('.k svg')].map(s=>{const f=(c,W,H)=>{const t=[...s.querySelectorAll('.'+c)];t.forEach(e=>e.setAttribute('font-size',20));const w=t[0].getComputedTextLength();const z=Math.min(20*W/w,H);t.forEach(e=>e.setAttribute('font-size',z));return +z.toFixed(1)};return [f('a',90,29),f('b',182,32),f('r',96,10.6)]})'''))
        g.screenshot(path='/root/k/stil.png',full_page=True)
