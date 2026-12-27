# Özgün fon müzikleri (telif yok, sözsüz)
YouTube, Facebook ve Threads'e giden videoların müziği videonun içine gömülür; müziksiz video konmaz.
Videonun tam süresinde müzik üretmek için: `python3 muzik.py cikti.wav SURE VARYANT` (SURE saniye, VARYANT 0, 1 ya da 2)
Eklemek için: `ffmpeg -i video.mp4 -i cikti.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart video-muzikli.mp4`
Instagram'da müzik Metricool'un kütüphanesinden eklenirse üst üste binmesin diye videoVolume 0 yapılır.
Hazır 15 saniyelik örnekler: fon-muzigi-1.mp3, fon-muzigi-2.mp3, fon-muzigi-3.mp3
