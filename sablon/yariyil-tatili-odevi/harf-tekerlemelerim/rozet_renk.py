s=open('k.py').read()
def g(a,b): return f'<defs><radialGradient id="rg" cx=".4" cy=".32" r=".75"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient></defs>'
def yap(a,b,y,nokta,ek,ad):
    t=s.replace('height=1123><g','height=1123>'+g(a,b)+'<g',1).replace('fill="#ffd21f"','fill="url(#rg)"').replace('stroke="#6a2bd9" stroke-width=2.5',f'stroke="{nokta}" stroke-width=2.5').replace("'Yepyeni',-15,35,'#6a2bd9'",f"'Yepyeni',-15,37,'{y}'").replace('<style>{css}','<style>{css}'+ek).replace('kapak-rozetli.png',ad)
    exec(t,{})
yap('#ff9a1f','#ff6a00','#ffffff','#ffffff','svg text:first-of-type{{paint-order:stroke;stroke:#3d1590;stroke-width:6px;stroke-linejoin:round}}','r-turuncu.png')
yap('#fff23a','#ffd000','#6a2bd9','#6a2bd9','','r-sari.png')
