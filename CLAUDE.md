# Drum Lab (eski adı Davul Pratik): çalışma notları

Alper'in (Amsterdam'da davul öğretmeni) öğrencileri için davul pratik uygulaması. Arayüz Türkçe, Hollandaca ve İngilizce. Alper Türkçe yazar, ona Türkçe cevap ver.

- Uygulamanın adı **Drum Lab** (10 Aralık 2026'da Alper seçti; üç dilde de aynı). Repo `davul-pratik` → `drum-lab` olarak yeniden adlandırılacak (Alper GitHub ayarlarından yapacak; bu oturumun bağlantısı repo ayarlarını değiştiremiyor). Yeniden adlandırınca eski site adresi çalışmaz.
- Canlı site: https://aydoganalpeer.github.io/drum-lab/ (GitHub Pages, bu repo: aydoganalpeer/drum-lab). Paylaşım linkleri `APP_URL`'den üretilir.
- Claude artifact kopyası: slug 0a845aa6-41df-43a9-9895-dfd31b05b301. Her yayında repo ile birlikte o da güncellenir.

## Kurallar (Alper'in istekleri)
- Mesaj ya da e-posta göndermeden önce mutlaka Alper'e sor.
- El renkleri: sağ el turuncu, sol el pembe. Davul renkleri (`COL`) ile çakışan renk kullanma.
- YouTube senkronunun varsayılanı **0** (`YT_OFF`). −0.10 s sadece ilk şarkıda tutmuştu, genel değil. Senkronu ofsetle değil, ölçü haritasını (`yt.map`) sese göre doğru kurarak sağla; olmazsa Alper uygulamadan kendisi ayarlar.
- Şarkılarda klip değil, **resmi audio / albüm sesi** kullan.
- 21 Guns notasyonunun alındığı videodaki kişinin adı asla geçmeyecek.
- Şarkı sözü yazma. Kitaplardan alıştırma kopyalama (site herkese açık); sadece yöntemi al, alıştırmaları kendin üret.
- Değişiklikleri Playwright ile ekran görüntüsü alıp test et. Sonra commit, push ve artifact'i yayınla.

## Yapı
- `index.html`: tek sayfalık uygulama (VexFlow 4.2.5 ile nota, WebAudio ile ses, YouTube ile şarkıyla çalma).
- `exercises.json`: tüm egzersizler, konular ve yollar. Python betikleriyle üretiliyor (betikler şimdilik bu repoda değil; gerekirse JSON doğrudan düzenlenebilir).
- `theory.json`: teori dersleri.
- `sw.js`, `manifest.webmanifest`, `icons/`: telefona kurulabilir uygulama (PWA). `sounds/`: davul sesleri.

## Modlar
- **Minikler** (`#minik`): Alper'in kullandığı çocuk play-along videoları gibi resimli dizek (`drawMini`, `miniIcon`): her davulun bir çizgisi, solunda davulun renkli resmi, davulun renginde büyük nota başları (zillerde ×; çalan nota büyür), siyah saplar, ortak sap, sekizliklerde bağlayıcı çizgi. 4 seviye: eller (tomlar ve trampet) → hi-hat → ayak → tomlu ritimler. El satırında `B` iki eli birlikte gösterir.
- **Çocuklar** (`#cocuk`): duraklar ve şarkı seviyeleri. Çocuk şarkıları (`kidSong`) kısa döngüler; `yt.id` (resmi albüm sesi) ile "Şarkıyla çal" açılır ve döngü şarkı boyunca tekrar eder (`loopSong`). Haritaları yok: Alper uygulamada "Dokunarak senkronla" ile ayarlayıp "Senkron değerlerini kopyala" ile gönderecek, değerler `yt.map`'e girecek.
- **Genç ve yetişkin** (ana sayfa): Yollar ve kütüphane.

## Çalma kontrolü
- Çal düğmesi ekrandan çıkınca altta yüzen panel (`updFab`, `.fab`): çal/durdur ve tempo −/+ (şarkıyla çalarken sadece çal/durdur). Kullanıcı ekranı kaydırınca otomatik takip 6 saniye bekler (`UT`).
- CSS sınıf adları çakışmasın: Minikler'de zil nota başı `.mnx` (`.nx` "Sonraki" kartının sınıfı), yol haritası şeridi `.rmap` (`.road` çocuk yolu).

## Yollar (`paths.pro`)
- Sıfırdan başlayanlar (14 adım), Okumayı geliştir (10 adım), Groove'u geliştir (11 adım; 8. adım Senkoplu beat'ler).
- İlerleme adım numarasıyla saklanır: araya adım eklersen `index.html`'deki `pver` taşımasını güncelle.
- Her adım karışık: biraz okuma, teknik, groove ve şarkı.
- İçerik türleri: `e:` egzersiz, `d:` konu, `t:` teori dersi.
- İlerleme cihazda saklanır (`dp.pdone`).

## Kütüphane
- Bölümler: Teori, Nota okuma (15 seviye), Teknik ve rudimentler (26 NARD dahil), Groove ve koordinasyon, Stiller, Ataklar, Şarkılar.
- Groove ve koordinasyon içindeki konular: temel beat'ler → off-beat hi-hat (`offbeat`, Alper'in el yazısı notalarından) → 2/4 parçalarla groove kurucu → 16'lık hi-hat (Moeller ve sırayla) → 16'lık kick → senkoplu beat'ler (`senkop`).
- Konulardaki `use` listesi "Müzikte kullanımı" olarak görünür; Alper önemli beat'lere şarkı kesitleri ekleyecek.

## Yol haritası (Müzik işaretleri konusu, `isaretler`)
- Alper'in gösterdiği kitap videosundaki mantık (yöntem alındı, alıştırmalar bizim): volta, D.C. ve D.S. örneklerinde **aynı 10 ölçülük nota**, yalnızca işaretler değişir; her örnekte toplam çalınan ölçü sayısı yazar.
- `road: true` olan ve `song` olmayan egzersizlerde çalma sırası işaretlerden otomatik hesaplanır (`roadOf`): tekrar (`beg`/`end: "repeat"`), volta (`volta: [n, ...]`, her ölçüde numara olmalı), `rep`: segno, coda, fine, tocoda, dc/dcfine/dccoda, ds/dsfine/dscoda. D.C./D.S. sonrası tekrarlar yapılmaz, son volta çalınır. Şarkılar (`the-reason`, `sunflower`, `boulevard`) elle yazılmış `road` dizisini kullanmaya devam eder.
- Notanın altında "Yol haritası" şeridi (`roadRuns`, CSS `.rmap`): her tur bir renkli satır (mavi ilk tur, kırmızı geri dönüş, yeşil Coda), çalarken ölçü kutusu ve vurgu o turun renginde yanar. Ölçü numaraları notada gri yazar. `.road` sınıfı çocuk yolu için kullanılıyor, karıştırma.
- `sim: true` = % (önceki ölçü), `sim2: true` = 2 ölçülük tekrar (bu ve sonraki ölçü, önceki iki ölçüyü çalar; sonraki ölçü `{}` boş yazılır).
- Teori dersi `yol-haritasi` (theory.json): işaretlerin tanımları ve D.C. al Coda örneği; konu `theory` alanıyla buna bağlı.
- Konunun son adımı `isaret-sarki`: bütün işaretleri kullanan basit ritimli parça. Seviye sınavı `isaret-sinav`: yol haritası kapalı başlar, egzersizdeki `quiz` soruları (`q`, `o` seçenekler, `a` doğru sıra) doğru cevaplanınca açılır. "Müzikte kullanımı" bu konuda yok (Alper istemedi: şarkılarda yol haritası şeridi yok).
- İşaret yükseklikleri: sağdaki yazılar (To Coda, D.S./D.C.…) ve Coda −30, segno −12, volta −10; notalarla ve sayım satırıyla çakışmasın diye. Değiştirirsen ekran görüntüsüyle kontrol et.

## Gösterim videoları
- Konulara, egzersizlere ve teori derslerine `demo: {yt: "VIDEO_ID", start?: saniye}` eklenebilir; video sayfanın içinde oynar.
- Oturuş, baget tutuşu ve bas davul tekniği dersleri henüz yazılmadı (`soon`); Alper'in kendi videoları bunlara gelecek.

## Şarkılar ve senkron
- Şarkı ölçüleri ile ses arasındaki eşleşme `yt.map` (`[ölçü, saniye]`) ile tutulur; uygulama noktalar arasını ölçü numarasına göre doğrusal doldurur.
- 10 Aralık 2026: 21 Guns, The Reason, Radioactive ve Sunflower resmi albüm sesine ("Provided to YouTube") geçirildi, haritaları sesin kendisinden çıkarıldı. Yöntem: Alper'in bilgisayarındaki uygulama tarayıcısında videoyu sessizce çalıp WebAudio ile kaydet, kısa bir seek kesitiyle zamanı sabitle, 3 bantlı onset zarfı çıkar, notadaki vuruşları (kick/trampet/hi-hat) şablon olarak ölçü ölçü eşleştir, sonra belirgin yerleri onset listesiyle elle doğrula. Dikkat: rock groove'ları yarım ölçü (2 vuruş) ve sekizlik kaymaya açık; tüm şarkı boyunca uzun pencereyle faz kontrolü yap.
- Bulgular: 21 Guns kayıtta sabit tempolu değil (≈79 → 83 → 81 BPM), harita ölçü başına nokta içeriyor; girişte 7. ölçü 3 vuruş, 93. ölçü biraz uzun. The Reason 83,0, Radioactive 68,3, Sunflower 90,0 BPM sabit.

## Yapılacaklar (senkron, Alper sonraya bıraktı)
- **Boulevard of Broken Dreams**: video zaten resmi audio (hBvJyi3fbtA); haritası henüz sesle kontrol edilmedi.
- **Livin' on a Prayer**: video resmi olmayan yükleme (CuUefy9bT9U); resmi audio YBdyc1WDlBQ. Eski haritada 3/4'lük ölçü 107'de, notada 109'da (sonrası kayık). Sesle çıkarılan harita (YBdyc1WDlBQ için): `[[0,8.74],[3,14.57],[7,22.345],[16,40.109],[19,45.964],[20,47.943],[21,49.9],[24,55.824],[27,61.714],[29,65.677],[30,67.704],[32,71.599],[33,73.577],[34,75.531],[37,81.446],[38,83.405],[40,87.294],[41,89.328],[44,95.141],[47,100.977],[48,102.875],[51,108.712],[53,112.622],[56,118.509],[58,122.413],[61,128.286],[62,130.227],[63,132.192],[67,139.96],[68,141.936],[69,143.887],[71,147.816],[72,149.77],[75,155.726],[82,169.293],[85,175.093],[86,177.092],[87,179.045],[88,180.962],[89,182.927],[90,184.878],[91,186.865],[95,194.516],[97,198.468],[104,212.603],[105,214.553],[106,216.48],[109,222.2],[110,223.163],[111,225.1],[112,227.053],[113,228.963],[115,232.811],[116,234.72],[119,240.503],[120,242.422],[121,244.361],[122,246.256],[131,263.547]]`. Açık sorular: albümde davul 6. ölçüdeki atakla giriyor, groove 7. ölçüde (notada atak 3'te, groove 4'te: notada 3 ölçü fazla davul); 106–110 arası (3/4'lük ölçü) belirsiz, albümde 2 vuruş gibi duruyor. Alper'e sor, kulakla kontrol et.
- **Radioactive**: notadaki giriş esi 16 ölçü, albümde 8 (yarım-zaman). İstenirse `mr` 16 → 8 yap ve haritayı 8 ölçü kaydır (`[[0,0.137],[52,182.856]]`).
- Öğrenciler "Dokunarak senkronla" ile kendi senkronlarını cihaza kaydedebilir (`ytmap.<id>.<videoId>`). "Senkron değerlerini kopyala" ile aldıkları değerler bu haritaya eklenebilir.
