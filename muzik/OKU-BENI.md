# Telifsiz fon müzikleri (sözsüz) — Hasan'ın isteği: klasik müzik, eğlenceli çocuk şarkısı, pop tarzı
YouTube, Facebook ve Threads'e giden videoların müziği videonun içine gömülür; müziksiz video konmaz. Her videoda sırayla farklı parça kullan.
Parçalar: turk-marsi (Mozart), daha-dun ("Daha Dün Annemizin" ezgisi), neseye-ovgu (Beethoven, ritimli), pop (özgün). Eserler kamu malı ya da özgün, icra bize ait; telifli şarkı gömülmez.
Kurulum: `apt-get install -y fluidsynth fluid-soundfont-gm && pip install --break-system-packages mido`
Videonun tam süresinde üretmek için: `python3 parca.py PARÇA SURE cikti.wav`
Eklemek için: `ffmpeg -i video.mp4 -i cikti.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart video-muzikli.mp4`
Instagram'da müzik Metricool'un kütüphanesinden eklenirse üst üste binmesin diye videoVolume 0 yapılır.
Hazır 15 saniyelik örnekler: turk-marsi.mp3, daha-dun.mp3, neseye-ovgu.mp3, pop.mp3. (muzik.py ve fon-muzigi-*.mp3 eski, kullanma.)
