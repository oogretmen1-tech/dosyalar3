import re,base64
from playwright.sync_api import sync_playwright
h=open('kapak2.html').read()
a=h.index('<svg viewBox="0 0 210 297">'); b=h.index('</svg>',a)+6
f=base64.b64encode(open('font/node_modules/@fontsource/fredoka/files/fredoka-latin-700-normal.woff2','rb').read()).decode()
V={'renkli':(['#ffffff'],['#ff3d9a','#ff8a00','#ffd400','#35c93a','#9a45ff'],'#2b1a6b'),
'mor-pembe':(['#ffffff'],['#ff3d9a','#a13dff'],'#4a1590'),
'mavi':(['#1f6bff'],['#0a45d8'],'#ffffff')}
js='''(R)=>{const s=document.getElementById('s'),NS='http://www.w3.org/2000/svg';const cx=document.createElement('canvas').getContext('2d');
const L=[["Hasan Öğretmen'den",23.5,12.6,R[0],.72],["Harf",46,22,R[1],1.15],["Tekerlemeleri",70,22,R[1],1.15]];
const lay=[document.createElementNS(NS,'g'),document.createElementNS(NS,'g'),document.createElementNS(NS,'g')];
L.forEach(([t,y,fs,col,br],li)=>{cx.font='700 100px Fr';const sp=fs*.115;const w=[...t].map(c=>cx.measureText(c).width/100*fs+(c==' '?-fs*.02:sp));let x=105-(w.reduce((a,b)=>a+b)-sp)/2,k=0;
[...t].forEach((c,i)=>{if(c!=' '){const mx=x+(w[i]-sp)/2,ro=[-5,4,-3,5,-4,3][i%6]*(li?1:.8),dy=[0,-1,.6,-.7,.9,-.4][i%6]*(li?1.5:.9);const cl=c=="'"?col[(k)%col.length]:col[k++%col.length];
const mk=(g,st,sw,fi)=>{const e=document.createElementNS(NS,'g');e.setAttribute('transform',`translate(${mx},${y+dy}) rotate(${ro})`);const T=document.createElementNS(NS,'text');T.textContent=c=='ğ'?'g':c;T.setAttribute('text-anchor','middle');T.setAttribute('font-size',fs);T.style.setProperty('font-family','Fr','important');T.setAttribute('font-weight',700);T.setAttribute('stroke-linejoin','round');T.setAttribute('fill',fi);T.setAttribute('stroke',st);T.setAttribute('stroke-width',sw);e.append(T);
if(c=='ğ'){const p=document.createElementNS(NS,'path');p.setAttribute('d',`M${-.15*fs},${-.72*fs} Q0,${-.56*fs} ${.15*fs},${-.72*fs}`);p.setAttribute('fill','none');p.setAttribute('stroke',st);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-width',fs*.085+(+sw));e.append(p)}g.append(e);return e};
mk(lay[0],R[3],br*6.4,R[3]);mk(lay[1],R[2],br*3.6,R[2]);mk(lay[2],cl,br*.25,cl).setAttribute('filter','url(#b)')}x+=w[i]})});const F=[['a',19,108,14,-10],['b',62,107,13,8],['ç',93,109,13,-7],['e',56,146,12,9],['ş',88,140,13,-8],['k',17,164,13,8],['ğ',117,143,12,6],['m',193,117,13,-9],['z',35,170,0,0]];
F.forEach(([c,x,y,fs,ro],i)=>{if(!fs)return;const col=['#ff3d9a','#ffd400','#35c93a','#ff8a00','#9a45ff','#ff3d9a','#ff8a00','#9a45ff'][i];
[[lay[0],'#fff',4],[lay[1],R[2],2.2],[lay[2],col,.2]].forEach(([g,st,sw],q)=>{const T=document.createElementNS(NS,'text');T.textContent=c;T.setAttribute('text-anchor','middle');T.setAttribute('font-size',fs);T.setAttribute('font-weight',800);T.setAttribute('stroke-linejoin','round');T.setAttribute('fill',q==2?col:st);T.setAttribute('stroke',st);T.setAttribute('stroke-width',sw);T.setAttribute('transform',`translate(${x},${y}) rotate(${ro})`);if(q==2)T.setAttribute('filter','url(#b)');g.append(T)})});
lay.forEach(g=>s.append(g))}'''
def yap(ad,r):
    c1,c2,ol=r; dis='#0b3a9c' if ad=='mavi' else '#ffffff'
    flt='<filter id="b" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="1.1" result="q"/><feSpecularLighting in="q" surfaceScale="4" specularConstant=".75" specularExponent="26" lighting-color="#fff" result="l"><feDistantLight azimuth="235" elevation="52"/></feSpecularLighting><feComposite in="l" in2="SourceAlpha" operator="in" result="m"/><feComposite in="SourceGraphic" in2="m" operator="arithmetic" k2="1" k3=".9"/></filter>'
    t=h[:a]+f'<svg id="s" viewBox="0 0 210 297"><defs>{flt}</defs></svg>'+h[b:]
    t=t.replace('<style>*',f"<style>@font-face{{font-family:Fr;font-weight:700;src:url(data:font/woff2;base64,{f})}}*",1).replace('top:75mm','top:80.5mm')
    open('balon.html','w').write(t)
    g.goto('file:///root/k/balon.html');g.evaluate("document.fonts.load('700 40px Fr')");g.wait_for_timeout(600);g.evaluate(js,[c1,c2,ol,dis]);g.wait_for_timeout(300)
    open(f'balon-{ad}.html','w').write(g.content())
    print(ad,g.evaluate("(()=>{const r=document.getElementById('s').querySelector('g').getBoundingClientRect();return [r.left/3.78,210-r.right/3.78,r.top/3.78,r.bottom/3.78]})()"))
    g.locator('.a4').screenshot(path=f'balon-{ad}.png')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    for ad,r in V.items(): yap(ad,r)
