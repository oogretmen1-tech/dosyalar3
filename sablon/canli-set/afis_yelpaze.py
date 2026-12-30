from afis_cicek import *
P=lambda n:'data:image/jpeg;base64,'+base64.b64encode(open(f'../../gorseller/sayfalar/cc-sesi-fasikul/s-{n:02d}.jpg','rb').read()).decode()
def yelpaze(b1,b2,bilgi,kapak,yan,zem='#0f9d58',tac='#2bb673',go='#0a8449'):
    # yan: (sayfa, merkez x, merkez y, yükseklik, açı) arkadan öne
    y=''.join(f'<img src="{P(n)}" style="height:{h}px;left:{x-h*.3535:.0f}px;top:{t-h/2:.0f}px;transform:rotate({a}deg)">' for n,x,t,h,a in yan+[(kapak,540,850,715,0)])
    random.seed(5);Z='';pt=[]
    for _ in range(3000):
        px,py=random.uniform(0,1080),random.uniform(0,1260);r=random.choice([30,42,54])
        if all(math.hypot(px-a,py-b)>r+q+62 for a,b,q in pt):pt.append((px,py,r));Z+=papatya(px,py,r,random.randint(0,44),tac,go)
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>{C}*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{zem}}}svg{{position:absolute;inset:0}}
.i{{position:absolute;left:0;right:0;top:396px;display:flex;justify-content:center;gap:16px}}.i span{{background:#123a78;color:#fff;font-weight:700;font-size:31px;padding:6px 26px;border-radius:40px}}
.y img{{position:absolute;display:block;border-radius:8px;box-shadow:0 8px 22px #00331caa}}
.a{{position:absolute;left:0;right:0;bottom:0;height:104px;background:#123a78;color:#fff;text-align:center;padding-top:9px}}.a b{{display:block;font-size:37px;font-weight:700;color:#ffe14a;line-height:1.25}}.a span{{font-size:26px;font-weight:600}}</style><body><svg viewBox="0 0 1080 1350" width="1080" height="1350"><defs><filter id="g1" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="7" stdDeviation="6" flood-color="#00331c" flood-opacity=".45"/></filter></defs>{Z}{harfler(b1,540,178,190,'#e0123f',[('#fff','#ffc21a'),('#ffb3cf','#ffe14a'),('#ffd21f','#ff7a00')],14,3,'c1')}{harfler(b2,540,354,184,'#6a25c9',[('#fff','#ffc21a'),('#ffd21f','#ff7a00'),('#ff9fd0','#ffe14a')],14,21,'c2')}</svg><div class="y">{y}</div><div class="i">{''.join(f'<span>{x}</span>' for x in bilgi)}</div><div class="a"><b>PDF isteyen yorumlara PDF yazsın</b><span>@snfn_ogretmeni · dijitalogretmen.org</span></div></body>'''
if __name__=='__main__':
    cek(yelpaze('Ç Sesi','Fasikülü',['1. Sınıf','Türkçe + Matematik','25 Sayfa'],1,[(23,266,875,535,-15),(9,814,875,535,15),(10,365,860,625,-8),(15,715,860,625,8)]),'/home/claude/k/c-fasikulu-kapak-yesil.jpg')
