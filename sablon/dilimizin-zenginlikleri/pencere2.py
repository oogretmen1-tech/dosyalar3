# Dilimizin Zenginlikleri penceresi: ana sayfa kartı + telefonda ay sekmesi (31 Aralık 2026)
import re,sys
t=open('/tmp/i.html').read()
def bir(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]);t=t.replace(a,b)
ik=re.search(r'id="page-dz">.*?(<svg.*?</svg>)',t,re.S).group(1)
bir('<a class="app-card do-genel" href="kapi-susleme.html"',f'''<a class="app-card do-genel" href="?page=dz" onclick="showPage('dz');return false;" data-ara="dilimizin zenginlikleri turkce dede korkut es anlamli deyim atasozu siir aylik set pano" style="--acc:#C0453F">
<span class="app-icon">{ik}</span>
<h3>Dilimizin Zenginlikleri</h3>
<p>Ekim'den Haziran'a her ayın konusu; sınıf panoları ve 1-4. sınıf setleri, baskıya hazır.</p>
<div class="app-bottom"><span class="app-tag">TÜRKÇE · AYLIK</span><span class="app-git">Aç →</span></div>
</a>
<a class="app-card do-genel" href="kapi-susleme.html"''')
# ÇEDES ile Dilimizin Zenginlikleri yan yana dursun: Pano kartı ikisinin arkasına
i=t.index('<a class="app-card do-genel" href="#" onclick="showPage(\'pano\')');j=t.index('</a>\n',i)+5
pk=t[i:j];assert 'Pano Çalışmaları' in pk and pk.count('<h3>')==1;t=t[:i]+t[j:]
bir('<a class="app-card do-genel" href="kapi-susleme.html"',pk+'<a class="app-card do-genel" href="kapi-susleme.html"')
# ay düğmeleri: genişte kaydırır, telefonda yalnız o ayı gösterir
t,n=re.subn(r'''onclick="document\.getElementById\('dz-(\w+)'\)\.scrollIntoView\(\{behavior:'smooth'\}\);return false;"''',r'''onclick="dzAy('\1',1);return false;"''',t);assert n==9
t=t.replace('class="simdi" onclick="dzAy','class="" onclick="dzAy')
bir("#page-dz .dz-tarih{display:block;margin:2px 0 0}}</style>","""#page-dz .dz-tarih{display:block;margin:2px 0 0}#page-dz .cat-hero{padding:18px 16px;gap:14px;margin-bottom:16px}#page-dz .cat-hero h2{font-size:1.3rem;line-height:1.25}#page-dz .cat-hero p{font-size:.84rem;line-height:1.45}#page-dz .dz-ay{margin:0 0 14px}#page-dz .dz-ay a{padding:12px 4px;font-size:.95rem}#page-dz.dz-sekme .cedes-card:not(.dz-acik),#page-dz.dz-sekme .dz-sirada{display:none}#page-dz.dz-sekme .cedes-links,#page-dz.dz-sekme .cedes-link-row{gap:8px}#page-dz .cedes-oz-alt{gap:4px;font-size:.74rem}#page-dz .cedes-oz-alt,#page-dz .cedes-oz-alt b{white-space:nowrap}#page-dz .cedes-oz-alt b{padding:5px 9px;font-size:.72rem}#page-dz .cedes-links a{flex:1 1 100%;text-align:center;box-sizing:border-box}}#page-dz .cat-hero-icon{flex:0 0 52px}</style>""")
i=t.index('id="page-dz"');j=t.index('Sıradaki aylar',i);k=t.rindex('<p class="',i,j);t=t[:k]+'<p class="dz-sirada '+t[k+10:]
bir("function showPage(id, anchor){\n","""/* Dilimizin Zenginlikleri: telefonda seçilen ay, geniş ekranda bütün aylar */
function dzAy(ay, tik){
  var s = document.getElementById('page-dz'), k = document.getElementById('dz-' + ay); if (!s || !k) return;
  var tel = window.matchMedia('(max-width:700px)').matches;
  s.classList.toggle('dz-sekme', tel);
  s.dataset.ay = ay;
  s.querySelectorAll('.cedes-card').forEach(function(c){ c.classList.toggle('dz-acik', c === k); });
  s.querySelectorAll('.dz-ay a').forEach(function(a){ a.classList.toggle('simdi', a.getAttribute('href') === '#dz-' + ay); });
  if (!tik) return;
  if (!tel) { k.scrollIntoView({ behavior:'smooth' }); return; }
  /* Sabit üst çubuğun altında ay düğmeleri ve ayın başı birlikte görünsün */
  var ust = 0;
  document.querySelectorAll('body > *, header').forEach(function(e){ var p = getComputedStyle(e).position; if ((p === 'sticky' || p === 'fixed') && e.offsetHeight && e.offsetHeight < 220) { var b = (parseFloat(getComputedStyle(e).top) || 0); if (b < 220 && b >= 0 && e.offsetWidth > innerWidth * .8) ust = Math.max(ust, b + e.offsetHeight); } });
  window.scrollTo({ top: s.querySelector('.dz-ay').getBoundingClientRect().top + window.scrollY - ust - 10, behavior:'smooth' });
}
(function(){
  /* Ayın son haftasında sıradaki ay açılır */
  var d = new Date(); d.setDate(d.getDate() + 7);
  var ay = ['ocak','subat','mart','nisan','mayis','haziran','ekim','ekim','ekim','ekim','kasim','aralik'][d.getMonth()];
  dzAy(ay);
  window.addEventListener('resize', function(){ dzAy(document.getElementById('page-dz').dataset.ay || ay); });
})();

function showPage(id, anchor){
""")
# aramada ÇEDES diye görünmesin
bir("var baslik = 'ÇEDES · ' + (ay","var dz = !!c.closest('#page-dz'), bolum = dz ? 'Dilimizin Zenginlikleri' : 'ÇEDES';\n    var baslik = bolum + ' · ' + (ay")
bir("aciklama:'Değerler eğitimi etkinliği', yer:'ÇEDES',","aciklama: dz ? 'Aylık sınıf setleri ve panolar' : 'Değerler eğitimi etkinliği', yer: bolum,")
bir("trKucuk(baslik + ' cedes degerler egitimi '","trKucuk(baslik + (dz ? ' turkce atolyesi ' : ' cedes degerler egitimi ')")
open('/home/claude/dz/web/index.html','w').write(t)
