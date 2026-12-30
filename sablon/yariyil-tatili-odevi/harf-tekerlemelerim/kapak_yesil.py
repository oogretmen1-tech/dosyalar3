import re,base64
from stil import ff
from playwright.sync_api import sync_playwright
h=open('kapak2.html').read(); a=h.index('<svg viewBox="0 0 210 297">'); b=h.index('</svg>',a)+6
D='titan-one'
js='''()=>{const NS='http://www.w3.org/2000/svg',s=document.getElementById('s'),cx=document.createElement('canvas').getContext('2d');
let FF='titan-one';const W=(t,fs)=>[...t].map(c=>{cx.font=(FF=='baloo-2'?'800 ':'')+"100px '"+FF+"'";return cx.measureText(c).width/100*fs});
const satir=(t,y,fs,R,sp)=>{const w=W(t,fs);let x=-(w.reduce((p,q)=>p+q)+sp*(t.length-1))/2;return [...t].map((c,i)=>{const m=x+w[i]/2;x+=w[i]+sp;const an=m/R;return [c,105+R*Math.sin(an),y+R*(1-Math.cos(an)),an*180/Math.PI,fs]})};
const ciz=(L,st,sw,fi,dy)=>{const g=document.createElementNS(NS,'g');g.setAttribute('transform',`translate(0,${dy})`);L.forEach(([c,x,y,r,fs])=>{const T=document.createElementNS(NS,'text');T.textContent=c;T.setAttribute('transform',`translate(${x},${y}) rotate(${r})`);T.setAttribute('font-size',fs);T.setAttribute('text-anchor','middle');T.setAttribute('fill',fi);if(sw){T.setAttribute('stroke',st);T.setAttribute('stroke-width',sw);T.setAttribute('stroke-linejoin','round')}T.style.setProperty('font-family',"'"+FF+"'",'important');g.append(T)});s.append(g)};
const R=330,H=satir('Harf',54.5,30,R,1.2),T=satir('Tekerlemeleri',78.5,21.2,R,.8);
const all=[...H,...T];
ciz(all,'#fff',9,'#fff',1.6);
for(let k=8;k>0;k--)ciz(all,'#3d1590',4.4,'#3d1590',k*.42);
ciz(all,'#6a2bd9',4.4,'#6a2bd9',0);
ciz(H,'','','url(#p)',0);ciz(T,'','','#fff',0);
const yy=(X,y)=>y+R*(1-Math.cos(Math.asin((X-105)/R)));
const yol=(d,f,w)=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',d);p.setAttribute('fill',f);p.setAttribute('stroke','#ffffff');p.setAttribute('stroke-width',w||1);p.setAttribute('stroke-linejoin','round');s.append(p);return p};
const X0=55,T0=10.2,T1=24.4,K=6.2;
for(const q of[-1,1]){const x=v=>105+q*v;
 // arkada kalan kuyruk
 let u=[],d=[];for(let v=X0-10;v<=X0+17.01;v+=1.5){u.push(`${x(v)},${yy(x(v),T0+K)}`);d.unshift(`${x(v)},${yy(x(v),T1+K)}`)}
 const m=yy(x(X0+17),(T0+T1)/2+K);
 yol(`M${u.join(' L')} L${x(X0+9.5)},${m-.6} L${d.join(' L')} Z`,'url(#lk)');
 // katlanan üçgen
 yol(`M${x(X0)},${yy(x(X0),T1)} L${x(X0-10)},${yy(x(X0-10),T1)} L${x(X0-10)},${yy(x(X0-10),T1+K)} Z`,'#0a5c28')}
let U=[],Dn=[];for(let v=-X0;v<=X0+.01;v+=1.25){U.push(`${105+v},${yy(105+v,T0)}`);Dn.unshift(`${105+v},${yy(105+v,T1)}`)}
yol(`M${U.join(' L')} L${Dn.join(' L')} Z`,'url(#lm)');
const pr=document.createElementNS(NS,'path');pr.setAttribute('d','M'+U.slice(2,-2).map(z=>{const[a,b]=z.split(',');return a+','+(+b+1.7)}).join(' L'));pr.setAttribute('fill','none');pr.setAttribute('stroke','#fff');pr.setAttribute('stroke-width',.9);pr.setAttribute('stroke-linecap','round');pr.setAttribute('opacity',.8);s.append(pr);
FF='baloo-2';const S=satir("Hasan Öğretmen'den",20.8,9.9,R,.2);ciz(S,'','','#ffffff',0);const r=s.getBBox();return [r.x,210-r.x-r.width,r.y,r.y+r.height]}'''
t=h[:a]+'<svg id="s" viewBox="0 0 210 297"><defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset=".1" stop-color="#ffe95c"/><stop offset=".9" stop-color="#ffc400"/></linearGradient><linearGradient id="lm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fd66f"/><stop offset="1" stop-color="#17a34a"/></linearGradient><linearGradient id="lk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17a34a"/><stop offset="1" stop-color="#0f8a3c"/></linearGradient></defs></svg>'+h[b:]
t=t.replace('<style>*','<style>'+ff(D)+ff('baloo-2')+'*',1).replace('top:75mm','top:89.5mm').replace('font-size:22px;font-weight:700','font-size:20px;font-weight:700')
t=re.sub(r'<b style="[^"]*">29 Harf</b>','',t)
open('ks.html','w').write(t)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/k/ks.html');g.evaluate("Promise.all([document.fonts.load(\"40px 'titan-one'\",'Hasan'),document.fonts.load(\"40px 'titan-one'\",'ğ'),document.fonts.load(\"40px 'baloo-2'\",'Hasan'),document.fonts.load(\"40px 'baloo-2'\",'ğ')])");g.wait_for_timeout(800);print(g.evaluate(js));g.wait_for_timeout(300)
    g.locator('.a4').screenshot(path='yum-1.png')
