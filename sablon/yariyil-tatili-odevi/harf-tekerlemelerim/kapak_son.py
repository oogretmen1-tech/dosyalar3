import re,base64
from stil import ff
from playwright.sync_api import sync_playwright
h=open('kapak2.html').read(); a=h.index('<svg viewBox="0 0 210 297">'); b=h.index('</svg>',a)+6
D='titan-one'
js='''()=>{const NS='http://www.w3.org/2000/svg',s=document.getElementById('s'),cx=document.createElement('canvas').getContext('2d');
const W=(t,fs)=>[...t].map(c=>{cx.font="100px 'titan-one'";return cx.measureText(c).width/100*fs});
const satir=(t,y,fs,R,sp)=>{const w=W(t,fs);let x=-(w.reduce((p,q)=>p+q)+sp*(t.length-1))/2;return [...t].map((c,i)=>{const m=x+w[i]/2;x+=w[i]+sp;const an=m/R;return [c,105+R*Math.sin(an),y+R*(1-Math.cos(an)),an*180/Math.PI,fs]})};
const ciz=(L,st,sw,fi,dy)=>{const g=document.createElementNS(NS,'g');g.setAttribute('transform',`translate(0,${dy})`);L.forEach(([c,x,y,r,fs])=>{const T=document.createElementNS(NS,'text');T.textContent=c;T.setAttribute('transform',`translate(${x},${y}) rotate(${r})`);T.setAttribute('font-size',fs);T.setAttribute('text-anchor','middle');T.setAttribute('fill',fi);if(sw){T.setAttribute('stroke',st);T.setAttribute('stroke-width',sw);T.setAttribute('stroke-linejoin','round')}T.style.setProperty('font-family',"'titan-one'",'important');g.append(T)});s.append(g)};
const R=330,H=satir('Harf',52.5,31,R,1.2),T=satir('Tekerlemeleri',77,21.2,R,.8),S=satir("Hasan Öğretmen'den",20.4,8.3,R,.25);
const all=[...H,...T];
ciz(all,'#fff',9,'#fff',1.6);
for(let k=8;k>0;k--)ciz(all,'#3d1590',4.4,'#3d1590',k*.42);
ciz(all,'#6a2bd9',4.4,'#6a2bd9',0);
ciz(H,'','','url(#p)',0);ciz(T,'','','#fff',0);
const arc=(y0,y1,x)=>{const yy=(X,y)=>y+R*(1-Math.cos(Math.asin((X-105)/R)));let u=[],d=[];for(let X=105-x;X<=105+x+.1;X+=2){u.push(`${X},${yy(X,y0)}`);d.unshift(`${X},${yy(X,y1)}`)}const l=105-x,r=105+x,m=(y0+y1)/2;return `M${u.join(' L')} L${r-5},${yy(r,m)} L${d.join(' L')} L${l+5},${yy(l,m)} Z`};
const p=document.createElementNS(NS,'path');p.setAttribute('d',arc(11.2,24.2,59));p.setAttribute('fill','#ff7a00');p.setAttribute('stroke','#fff');p.setAttribute('stroke-width',1.3);p.setAttribute('stroke-linejoin','round');s.append(p);
ciz(S,'','','#fff',0);const r=s.getBBox();return [r.x,210-r.x-r.width,r.y,r.y+r.height]}'''
t=h[:a]+'<svg id="s" viewBox="0 0 210 297"><defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset=".1" stop-color="#ffe95c"/><stop offset=".9" stop-color="#ffc400"/></linearGradient></defs></svg>'+h[b:]
t=t.replace('<style>*','<style>'+ff(D)+'*',1).replace('top:75mm','top:88mm').replace('font-size:22px;font-weight:700','font-size:20px;font-weight:700')
t=re.sub(r'<b style="[^"]*">29 Harf</b>','',t)
open('ks.html','w').write(t)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/k/ks.html');g.evaluate("Promise.all([document.fonts.load(\"40px 'titan-one'\",'Hasan'),document.fonts.load(\"40px 'titan-one'\",'ğ')])");g.wait_for_timeout(800);print(g.evaluate(js));g.wait_for_timeout(300)
    g.locator('.a4').screenshot(path='kapak-secilen.png')
