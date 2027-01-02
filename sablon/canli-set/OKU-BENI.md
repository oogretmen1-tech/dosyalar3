# Canlı set kalıpları (29 Aralık 2026, Ç sesinde Hasan Tutuş onayladı)

B sesinden itibaren her fasikül, okuma kitapçığı ve Harf Atölyesi (el işi) seti bu kalıptan üretilir. Bitmiş örnek: `fasikul/cc-sesi-fasikul.pdf`, `okuma-kitapcigi/okuma-kitapcigi-16-…-cc.pdf`, `harf-atolyesi/1-sinif-cc-harfi-el-isi.pdf`. Önce bu üçünü sayfa sayfa aç, aynı kalitede yap. Metni, kelimeyi, resmi, ana fikri ve çerçeve rengini kopyalama; yalnızca düzeni al.

## Kullanım
Klasörü kopyala, içinde çalıştır (python3, playwright, pillow, fonttools, shapely, brotli).
- `fasikul.py` + `fasikul_yeni.py`: 25 sayfalık fasikül (`fasikul.pdf`). `kitapcik-metin.pdf`: kitapçığın düz yazı metin sayfası örneği (`kit`).
- `el_isi.py`: 17 sayfalık el işi seti.
- `afis.py`: fasikül afişi (kumaş). `afis_kitapcik_el_isi.py`: kitapçık (ahşap kitaplık) ve el işi (kesme kâğıdı) afişleri. `kareler.py`: tek sayfalık kareler (`tek`) ve son kare (`son`).
- `resim_canlandir.py`: `f(kaynak, hedef, kutu, vib, con, up)`; Hasan'ın resimlerini ten rengini bozmadan canlandırır.
- Harf yolları: `cyol` yalnızca ç içindir. Yeni ses için MEB Şekil 2 tablosuna göre (dosyalar2/gorseller/meb-harf-tablosu) yeni yol yaz, hamle ve ok sırasını kontrol et.
- `im/` resimleri örnektir; yeni sesin resimleri arşivden ya da Hasan'dan gelir.

## Sayfa kuralları
1. Bütün sayfalar aynı canlı düzende; içlerinde eski, silik, küçük yazılı sayfa kalmaz.
2. Altta boşluk kalmaz: yazı, kutu ve satırlar sayfayı doldurur. Taşma da olmaz (betik "tasma []" yazmalı).
3. Metin sayfası: resim üstte büyük, başlık ortada, metin büyük punto. Metin yazma sayfasında metin satırların üstünde; altında başlık için ortada kısa bir satır ve cümle sayısı kadar satır.
4. Okuduğunu anlama: biri yazılı cevaplı (4 soru, 4 satır), biri resimle cevaplı (4 soru, 3'er resim). Sorular doğal olur, bu sayfalarda soru işareti kullanılır.
5. "Sesi tanıyalım" sayfasında altı boyama resmi vardır; sesi olanlar boyanır.
6. Harf yazma: büyük, içi boyanabilir, oklu ve numaralı harf; iki dolu noktalı satır, sonra azalan, sonra yalnız ilk harf.
7. Hece ve kelimeler büyük; heceler sırayla mavi, kırmızı, siyah (dördüncü yeşil). Hece altına tünel çizilmez.
8. Sayma ve tahmin sayfalarında nesneler beşerli, düzenli sıralarda durur; dağınık olmaz.
9. Kısa, tek cümlelik yönerge. İki nokta kullanılmaz.
10. Fasikül en fazla 25 sayfa, matematik 3 sayfa. Hafızadaki daha yeni tarihli karar her zaman önce gelir.
11. Kapakta tek, şaşırtıcı bir fikir; çocuklar hareketli ve neşeli; doygun renk. Kitapçığın kapak resmi fasikülünkiyle aynı olmaz: aynı çocuklar, okumayla ilgili ayrı bir sahne (Hasan, 29 Aralık 2026).

## Her seste değişmeyen metin ve sayfa kuralları (Hasan, 2 Ocak 2027: kalıcı; fasikül ve okuma kitapçığı)
Tema, kişi adları ve metinler her seste değişir; aşağıdakiler değişmez. Teslimden önce tek tek işaretle.
1. Müfredat: önce TYMM 1. sınıf Türkçe'de o sesin temasına bak (4. Tema: tymm.meb.gov.tr/ilkokul-turkce-dersi/unite/289). O hafta yeni başlayan bir kural varsa uygula ve Hasan'a söyle.
2. Metin: başı, olayı, sonu olan küçük bir öykü. Cümleler kısa, basit, birbirine bağlı, mantık hatasız. Söylenen her şey resimde görünür. Yalnız verilmiş harfler; betikle denetlenir.
3. Noktalama: nokta, virgül, özel ada gelen ekte kesme. Soru işareti yalnız okuduğunu anlama sorularında. Ünlem, iki nokta, tırnak yok; değişirse hafızadaki en yeni kural geçerlidir.
4. Büyük harf: cümle başı, özel ad, başlık. Yazma satırında büyük harf iki aralığı doldurur, üst çizgiden başlar.
5. Satır başı: düz yazı metinde paragrafın ilk satırı içeriden başlar. Yazma sayfasında her cümle yeni satırda, soldan başlar. Kelime satır sonunda bölünmez.
6. Yazma alanı: başlık için ortada kısa bir satır + cümle sayısı kadar satır. En uzun cümle çocuğun iri yazısıyla tek satıra sığar.
7. Görseller canlı ve çarpıcı: canlandırılır, ten rengi bozulmaz, koyu zemin açılır; resim sayfanın üstünü boydan boya kaplar, kırpılmaz.
8. Okuma kitapçığı da aynı özenle hazırlanır; metinleri ve kapak sahnesi fasikülünkinden farklı olur.
Örnek uygulama: gorseller/g/OKU-BENI.md

## Paylaşım (hepsi KAYDIRMALI GÖNDERİ, Reels yok)
- 4:5 (1080x1350), en çok 10 kare: Metricool otomatik paylaşımda 10'dan fazlasını almaz.
- 1. kare afiş, 2-9 birer tam sayfa, 10. kare bütün sayfalar + "Kaydet, zümrene gönder".
- AFİŞLER (Hasan, 30 Aralık 2026 akşamı onayladı; önceki kumaş, harf küpü ve kesme kâğıdı afişlerinin yerine):
  - Fasikül (`afis_yelpaze.py`): fasikülün kapağı önde ve büyük, arkasından iki yana ikişer sayfa eğik çıkar; harflerin içi sesin fikrine uygun desenli (Ç'de çiçek). Kumaş, dikişli harf, sayfa üstünde renkli bant YOK. Kapak resminin önü kapatılmaz.
  - Okuma kitapçığı (`afis_kitap_isi2.py`, `kitapcik`): ahşap zemin, kitapçık önde büyük, sayfalar arkasında dik sıralı. Başlık tek renk, büyük, okunaklı; her harfi ayrı renkte yazılmaz.
  - El işi (`afis_kitap_isi2.py`, `elisi`): maske ortada büyük, çevresinde kalıplar; başlık düz iki renk.
  - Üç afişin zemini birbirinden farklı renkte olur (Ç'de yeşil, ahşap, mor). Profilde sarı çok birikti; sarı zemin kullanma, önce son paylaşımların rengine bak.
- Fasikülde iki matematik karesi "Matematik de içinde" şeridiyle.
- KARE SEÇİMİ (Hasan, 30 Aralık 2026): kaydırılan karelere en çarpıcı sayfalar konur, sırada da öne alınır. Metin sayfaları (resimli okuma, okuduğunu anlama) ve dikte sayfaları (görsel dikte, her güne dikte) mutlaka olur; harf yazma satırları gibi her fasikülde bulunan sıradan sayfalar onların yerini almaz. Her karede bir sayfa; ikişerli yapılırsa küçük kalıyor.
- Müzik konmaz; Hasan paylaşımdan sonra Instagram'da kendisi ekler.
- Örnek kareler: `gonderi/cc-sesi-fasikul` (canli-yelpaze-yesil-01, canli-02…10), `gonderi/okuma-kitapcigi-16`, `gonderi/cc-harfi-el-isi`; bu ikisinin ilk karesi `yeni-afis-01`, sonrası canli-02…10.

## Resimler
Resim gerekiyorsa işe başlar başlamaz promptları Hasan'a gönder: kapak, iki metin sahnesi, altı nesnelik siyah beyaz boyama tablosu, el işi maskesi. İngilizce, tek parça, canlı doygun renk. Ç'nin promptları örnek: `prompt/`.

## Okuma kitapçığı kalıbı (1 Ocak 2027, B sesi)
- `kitapcik.py`: 24 sayfalık kitapçığın tamamı (`kitap.pdf`), bütün sayfalar canlı tarzda; taşma ve kutuya değme denetimi yazdırır. Öğrenci metinleri `og.json` dosyasına çıkar, harf denetimi oradan yapılır. Metni, kelimeyi, resmi ve rengi yeni sese göre değiştir.
- Resimler `im/` klasöründe aranır: nesneler fasikül PDF'inden, sahneler `gorseller/b` klasöründen alındı.
- `resim_canlandir2.py`: renkleri canlandırır, ten rengini korur, mavi gökyüzünü turkuaza kaydırmaz.
