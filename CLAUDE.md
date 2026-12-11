# Drum Lab (eski adı Davul Pratik): çalışma notları

Alper'in (Amsterdam'da davul öğretmeni) öğrencileri için davul pratik uygulaması. Arayüz Türkçe, Hollandaca ve İngilizce. Alper Türkçe yazar, ona Türkçe cevap ver.

- Uygulamanın adı **Drum Lab** (10 Aralık 2026'da Alper seçti; üç dilde de aynı). Repo 11 Aralık 2026'da `davul-pratik` → `drum-lab` olarak yeniden adlandırıldı; eski site adresi (…/davul-pratik/) artık çalışmaz.
- Canlı site: https://aydoganalpeer.github.io/drum-lab/ (GitHub Pages, bu repo: aydoganalpeer/drum-lab). Paylaşım linkleri `APP_URL`'den üretilir.
- Claude artifact kopyası: slug 0a845aa6-41df-43a9-9895-dfd31b05b301. Her yayında repo ile birlikte o da güncellenir.

## Kurallar (Alper'in istekleri)
- Mesaj ya da e-posta göndermeden önce mutlaka Alper'e sor.
- El renkleri: sağ el turuncu, sol el pembe. Notadaki el sırası (`.stk.R` / `.stk.L`) da bu renklerde, kalın; sayımda vuruş numaraları koyu yuvarlak etiket (`.cnt.b`), e/&/a gri (11 Aralık, Alper istedi). Davul renkleri (`COL`) ile çakışan renk kullanma.
- YouTube senkronunun varsayılanı **0** (`YT_OFF`). −0.10 s sadece ilk şarkıda tutmuştu, genel değil. Senkronu ofsetle değil, ölçü haritasını (`yt.map`) sese göre doğru kurarak sağla; olmazsa Alper uygulamadan kendisi ayarlar.
- Şarkılarda klip değil, **resmi audio / albüm sesi** kullan.
- 21 Guns notasyonunun alındığı videodaki kişinin adı asla geçmeyecek.
- Şarkı sözü yazma. Kitaplardan alıştırma kopyalama (site herkese açık); sadece yöntemi al, alıştırmaları kendin üret.
- Değişiklikleri Playwright ile ekran görüntüsü alıp test et. Sonra commit, push ve artifact'i yayınla.

## Yapı
- `index.html`: tek sayfalık uygulama (VexFlow 4.2.5 ile nota, WebAudio ile ses, YouTube ile şarkıyla çalma).
- `exercises.json`: tüm egzersizler, konular ve yollar. Python betikleriyle üretiliyor (çoğu betik bu repoda değil; gerekirse JSON doğrudan düzenlenebilir). Okuma bölümü `scripts/reading_levels.py` ile yazılır.
- `theory.json`: teori dersleri.
- `sw.js`, `manifest.webmanifest`, `icons/`: telefona kurulabilir uygulama (PWA). `sounds/`: davul sesleri.

## Modlar
- **Minikler** (`#minik`): Alper'in kullandığı çocuk play-along videoları gibi resimli dizek (`drawMini`, `miniIcon`): her davulun bir çizgisi, solunda davulun renkli resmi, davulun renginde büyük nota başları (zillerde ×; çalan nota büyür), siyah saplar, ortak sap, sekizliklerde bağlayıcı çizgi. 4 seviye: eller (tomlar ve trampet) → hi-hat → ayak → tomlu ritimler. El satırında `B` iki eli birlikte gösterir.
- **Çocuklar** (`#cocuk`): duraklar ve şarkı seviyeleri. Çocuk şarkıları (`kidSong`) kısa döngüler; `yt.id` (resmi albüm sesi) ile "Şarkıyla çal" açılır ve döngü şarkı boyunca tekrar eder (`loopSong`). Haritaları yok: Alper uygulamada "Dokunarak senkronla" ile ayarlayıp "Senkron değerlerini kopyala" ile gönderecek, değerler `yt.map`'e girecek.
- **Genç ve yetişkin** (ana sayfa): Yollar ve kütüphane.

## Çalma kontrolü
- Çal düğmesi ekrandan çıkınca altta yüzen panel (`updFab`, `.fab`): çal/durdur ve tempo −/+ (şarkıyla çalarken sadece çal/durdur). Kullanıcı ekranı kaydırınca otomatik takip 6 saniye bekler (`UT`).
- CSS sınıf adları çakışmasın: Minikler'de zil nota başı `.mnx` (`.nx` "Sonraki" kartının sınıfı), yol haritası şeridi `.rmap` (`.road` çocuk yolu).

- Şarkıyla çalarken durdurup tekrar başlatınca şarkı kaldığı yerden devam eder (`Y.resume`: aynı bölüm, aynı döngü aralığı, video yerinde duruyorsa; bölüm ya da aralık değişince bölüm başından). Şarkı bitince baştan.
- Şarkıyla çalma: sayfanın üstünde "♪ Şarkıyla / Sadece davul" düğmesi (`modeBar`). Ölçü haritası olan şarkılar varsayılan olarak şarkıyla açılır (`songMode` cihazda hatırlanır); haritası olmayanlar (çocuk şarkıları) sadece davulla açılır. Senkron araçları videonun altında "Senkron ayarı" içinde kapalı durur (harita yoksa açık).

## Yollar (`paths.pro`)
- Sıfırdan başlayanlar (14 adım), Okumayı geliştir (10 adım), Groove'u geliştir (11 adım; 8. adım Senkoplu beat'ler).
- İlerleme adım numarasıyla saklanır: araya adım eklersen `index.html`'deki `pver` taşımasını güncelle.
- Her adım karışık: biraz okuma, teknik, groove ve şarkı.
- İçerik türleri: `e:` egzersiz, `d:` konu, `t:` teori dersi.
- İlerleme cihazda saklanır (`dp.pdone`).

## Kütüphane
- Bölümler: Teori, Nota okuma (16 seviye, karışık okuma), Ritmik solfej, Teknik ve rudimentler (26 NARD dahil), Groove ve koordinasyon, Stiller, Ataklar, Şarkılar.
- Türkçe metinlerde "triole" değil **"triplet"** yaz (11 Aralık, Alper istedi; ekler ünsüze göre: triplette, tripletin, triplete). Hollandacada "triool/triolen" kalır.
- Teori: "Yapı taşları" dersinin adı 11 Aralık'ta **"Building blocks: understanding drum beats" / "Yapı taşları: davul ritimlerini anlamak"** oldu; parçalar Parça 8 (sadece eller) → hi-hat + 1'de kick → Parça 1 → 2 → 3 sırasıyla. "Sekizlik sus" örneği `x.x.x.x.` + `sustain` ile sekizlik nota + sekizlik sus yazılır (normal notasyon vuruşu dörtlüğe tamamlar).
- Groove ve koordinasyon içindeki konular: temel beat'ler → off-beat hi-hat (`offbeat`, Alper'in el yazısı notalarından) → 2/4 parçalarla groove kurucu → 16'lık hi-hat (Moeller ve sırayla) → 16'lık kick → bilinen beat'ler (`bilinen`, "Common beats") → aksak ölçüler (`aksak`, "Odd time signatures").
- Bilinen beat'ler (11 Aralık): Alper'in gönderdiği beat'ler, kolaydan zora: 12/8, shuffle, 16'lık kick'ler (`bb-16-1..3`), senkoplu beat'ler (`senkop-1..4`; "Dört beat art arda" `senkop-cumle` 11 Aralık'ta silindi; eski "Senkoplu beat'ler" konusu kaldırıldı, id'ler aynı), ghost notalı funk (`bb-16-4..8`; `bb-16-7` "Ghost notalar ve onaltılık kick'ler" 11 Aralık'ta silindi). Californication = `senkop-4`, Scar Tissue = `senkop-3` (RHCP). Scar Tissue'nun asıl kıta partisi (Alper'in notası) ayrıca `senkop-3-orig` "Advanced Original Version": 2 ölçü, kick 1 ve 1a ve 3&, trampet 2, 2a, 4, 4&'da açık hi-hat, 2. ölçüde 1e'de ghost, kıta başında crash; aynı kıta kesiti (`clip: 16`). Temel versiyon (`senkop-3`) duruyor. Alper diğerlerine şarkıları sonra bulacak; o zaman egzersiz adları şarkı adı olabilir. Kaynak videoların adı/numarası sitede geçmesin.
- Aksak ölçüler (`aksak-*`): 5/8, 7/8, 9/8, kolaydan zora. `grp` alanı sekizlik grupları ([2,2,3] gibi): bağlama gruplarını ve sayımı belirler (her grup 1'den), 9/8'i bileşik değil gruplu sayar. Tempo sekizlik nota başına (simge ♪).
- `clip` egzersizleri kategori listesinde "Diğer egzersizler"de görünmez.
- **Beat'in çalındığı şarkılar** (11 Aralık): egzersize `songsNote` (metin: beat'in önemi, örnek şarkılar) ve `songs` (şarkı kesiti egzersizlerinin id'leri, `clip` olanlar) eklenebilir; egzersiz sayfasında öğretmen notunun altında "Bu beat'in çalındığı şarkılar" olarak görünür. İlki `beat-a` (kick 1 ve 3): metin + The Reason kıta kesiti. Alper Billie Jean'i istedi: resmi albüm sesi bulunup sesten harita çıkarılınca kesit olarak eklenecek (bilgisayardaki Claude uygulaması açıkken).
- "Müzikte kullanımı" (`use`) bölümleri 11 Aralık'ta bütün konulardan kaldırıldı (Alper istedi). Onlar için yazılmış `u-para-groove`, `u-marsch`, `u-flam-atak`, `u-rata-atak` egzersizleri de silindi. Yerine: her ritim egzersizinin altına, o ritmin çalındığı şarkılardan kısa bir kesit gelecek, sadece o egzersizde. Biçimini Alper söyleyecek.
- 16'lık hi-hat Moeller (`hh16-1`, `hh16-2`): aksan her sekizlikte (1 ve an) = shank, aradaki e ve a = tip (Alper'in notu).
- **Stiller ve Ataklar bölümleri tamamen değişecek**: Alper notaları tek tek gönderecek; gelene kadar bu bölümlere yeni içerik ekleme.
- **Stiller** (11 Aralık, ilk notalar): `stiller` konusu: disko, Motown, dörtlük hi-hat'li senkoplu beat, soca/reggaeton, iki elle 16'lık hi-hat (`hh16-3`, bağlantı), half-time shuffle (`stil-*`, kategori `stil`). Eski stil groove'ları (`kick-rock`, `kick-pop`, `kick-hiphop`) 16'lık kick konusuna taşındı (`kick-funk` 11 Aralık'ta silindi). Alper bölümü geliştirecek. Off-beat hi-hat (`offbeat-1`) Alper'in notasına göre aksansız.
- **Atak çalışması** (`atak-calisma`, `builder: "fills"`, 11 Aralık): Alper'in el yazısı atakları (`fills`: tek 4/4 ölçü, 16'lık ızgarada `sn` ve el sırası `st`; tekrar eden iki ölçü bir kez kondu). Atağın suslu yerlerinde ritim devam eder: atak ölçüsünde ilk atak notasının vuruşundan sonrası temizlenir (1'de başlarsa 1'deki kick de silinir, Alper istedi). Öğrenci ritmi seçer (`grooves`: egzersiz id'leri, `bars` ile çok ölçülü ritim; Vultures `bars: [1, 2]` çünkü 0. ölçü giriş trampeti; alanın adı `beats` OLMASIN, `prep` onu ezer), atağın kaç ölçüde bir geleceğini (2/4/8) ve yeni cümlenin crash'le başlayıp başlamayacağını. Alper ileride stil ritimlerini gönderince `grooves`'a eklenir; atakların ne olduğunu (orkestrasyon vb.) sonra anlatacak. **İlk atağın** (`first-fill`, `builder: "form1"`, 11 Aralık): sadece 3 & 4 &'te dört sekizlik atak, 2 ya da 4 ölçüde bir, hi-hat dörtlük ya da sekizlik (cihazda `form1` = `{len, hh}`); yollarda (Sıfırdan başlayanlar 7. adım, çocuk yolu) atak merdiveninin yerine bu var. Atak merdiveni `form-builder` 11 Aralık'ta **"8'lik ve 16'lık atak kombinasyonları" / "Eighth- and sixteenth-note fill combinations"** oldu (önce "İlk atağın, basit bir formla" idi): 10 adım; `where` atağın başladığı vuruş, atak ölçü sonuna kadar sürer (1. adım 3 & 4 & dört sekizlik, sonra 2'den altı, 1'den sekiz sekizlik, 4'ten iki; sonra onaltılıklar, en son tomlar). Kaç ölçüde bir: 2 ya da 4 (adımdan bağımsız, cihazda `form3`). Ayrıca "Ritim kısmı: Yazılı / Boş: doğaçla" ve ritim seçimi (Temel beat ya da Atak çalışmasının `grooves` listesi; `makeForm16`, 16'lık ızgara, durum `form3.b` / `form3.imp`). Atak 1'de başlarsa 1'deki kick de silinir (Alper istedi). 11 Aralık: Alper'in 10. atağı (3 ve 4'te sekizlikler) en kolay olduğu için 1. sıraya alındı (cihazdaki eski seçimler `v:2` ile kaydırılır); varsayılan 2 ölçüde bir. Orkestrasyon seçimi (`orchFill`, `orch`): sadece trampet, her vuruş başka davul (trampetten yer tomuna yayılır), notalar trampetten tomlara, sağ el tomlarda / sol el trampette (el sırasına göre). Alper atakların orkestrasyonunu ayrıca anlatabilir. **Eller çaprazlanmaz** (`uncross`, 11 Aralık, Alper istedi): set soldan sağa trampet, tom 1, tom 2, yer tomu; sağ elden sonra gelen sol el daha sağdaki bir davula, sol elden sonra gelen sağ el daha soldaki bir davula geçmez, nota önceki davulda kalır. Yani sağa doğru yeni davula hep sağ el geçer (R L çiftleri aynı davulda). Atak merdiveninin tom adımında da aynı kural.

## Nota okuma (11 Aralık'ta baştan yazıldı)
- Alper eski rastgele 4 ölçülük parçaları "karışık ve saçma" buldu. Kitaplardaki etütlerin yöntemi alındı (alıştırmalar kopyalanmadı): 4 ölçülük cümleler, geri gelen motif, her cümle sonunda iniş, yeni figür sık, dinamikler.
- Parçaları tarayıcı üretir: `makeRead(gen, nb, seed)` (index.html). Aynı seed aynı parçayı verir; "↻ Yeni nota" yeni seed (cihazda `rs.<id>`), ölçü sayısı `rb.<id>`. Bütün okuma egzersizleri `builder: "read"`, `gen` içinde figürler (`cells`), `focus`, `boost`, `tie`, `dyn`, `half`, `rests`, `st`.
- Okuma yazımında `-` notayı tutar, `.` sustur (notayı keser), `t` bağlı nota (çizilir, çalınmaz; bağ yayı çizilir, satır sonunda da), `s` slash (doğaçla: çizilir, çalınmaz).
- 16 seviye (`okuma-1..16`, her biri Etüt 1, Etüt 2, Seviye sınavı: `oku-N-1/2/sinav`). 5 = Bağlı notalar (yeni), 7 = 3/4, 2/4, 5/4. Sonra `okuma-karisik` (Karışık 1–4, Büyük sınav 1–3).
- **Ritmik solfej** (Alper'in verdiği ad; ayrı bölüm, kategori `solfej`, konu `ritim-solfej`). Odak: çalmadan önce saymayı ve notayı anlamak; alkışla ve sayarak söyle (Nota okuma ayrı konu). 13 seviye kolaydan zora (`solfej-1..13`, 60 BPM, 4 ölçü; `preset` figürler, `fnew` yeni figürler her ölçüde gelir, `tie` bağlı notalar), sonra "Kendin seç" (`ritim-sec`, tam figür seçici; triole düz 8'lik/16'lıkla karışmaz). Hepsi `builder: "rhythm"`; seviyelerde kısa kontrol: figür listesi (yeni olanlar beyaz), 4/8 ölçü, ses (Alkış: gürültüden yapılmış `clapAt`, ya da Trampet), "↻ Yeni ritim". Durum `rhy2.<id>`.
- Seviyeleri değiştirmek için `scripts/reading_levels.py`'yi düzenleyip çalıştır (eski okuma egzersizlerini ve konularını silip yeniden yazar, yollardaki eski id'leri eşler). Atak çalışmasında "Ritim kısmı: Boş, doğaçla" seçeneği groove'u slash olarak gösterir, sadece atak yazılı.

## Şarkı kesitleri (`clip`)
- `clip: N` olan egzersiz: kısa bir groove (1–2 ölçü), şarkının bir bölümünde N ölçü boyunca çalınır; kesit bitince video kesitin başına (0,3 s önce) atlar ve tekrar eder (11 Aralık'tan beri döngü, Alper istedi). `yt.map` şarkının haritasından kesilir: 0. ölçü bölümün başı (`cmap`, betik `lessons_clips.py` mantığı). Şarkıya 2 saniye önceden girer.
- Şimdiki kesitler `blok-…` (The Reason 1+1, 21 Guns 1+2 ve 2+2, Radioactive 3+3|1+3, Livin' 3+1, Sunflower 3+8): "Yapı taşları" dersinin sonunda. Parça numaraları groove kurucudaki `G24` ile aynı.
- Teori derslerinde `{"t":"songs","items":[…]}` bloğu egzersiz kartları listeler.

## Yol haritası (Müzik işaretleri konusu, `isaretler`)
- Alper'in gösterdiği kitap videosundaki mantık (yöntem alındı, alıştırmalar bizim): volta, D.C. ve D.S. örneklerinde **aynı 10 ölçülük nota**, yalnızca işaretler değişir; her örnekte toplam çalınan ölçü sayısı yazar.
- `road: true` olan ve `song` olmayan egzersizlerde çalma sırası işaretlerden otomatik hesaplanır (`roadOf`): tekrar (`beg`/`end: "repeat"`), volta (`volta: [n, ...]`, her ölçüde numara olmalı), `rep`: segno, coda, fine, tocoda, dc/dcfine/dccoda, ds/dsfine/dscoda. D.C./D.S. sonrası tekrarlar yapılmaz, son volta çalınır. Şarkılar (`the-reason`, `sunflower`, `boulevard`) elle yazılmış `road` dizisini kullanmaya devam eder.
- Notanın altında "Yol haritası" şeridi (`roadRuns`, CSS `.rmap`): her tur bir renkli satır (mavi ilk tur, kırmızı geri dönüş, yeşil Coda), çalarken ölçü kutusu ve vurgu o turun renginde yanar. Ölçü numaraları notada gri yazar. `.road` sınıfı çocuk yolu için kullanılıyor, karıştırma.
- `sim: true` = % (önceki ölçü), `sim2: true` = 2 ölçülük tekrar (bu ve sonraki ölçü, önceki iki ölçüyü çalar; sonraki ölçü `{}` boş yazılır).
- Teori dersi `yol-haritasi` (theory.json): işaretlerin tanımları ve D.C. al Coda örneği; konu `theory` alanıyla buna bağlı.
- Konunun son adımı `isaret-sarki`: bütün işaretleri kullanan basit ritimli parça. Seviye sınavı `isaret-sinav`: yol haritası kapalı başlar, egzersizdeki `quiz` soruları (`q`, `o` seçenekler, `a` doğru sıra) doğru cevaplanınca açılır. "Müzikte kullanımı" bu konuda yok (Alper istemedi: şarkılarda yol haritası şeridi yok).
- İşaret yükseklikleri: sağdaki yazılar (To Coda, D.S./D.C.…) ve Coda −30, segno −12, volta −10; notalarla ve sayım satırıyla çakışmasın diye. Değiştirirsen ekran görüntüsüyle kontrol et.
- Yol notanın üstüne de çiziliyor (`roadBuild`/`roadAt`, SVG `.rdraw`): her tur kendi renginde porteden geçen yarı saydam çizgi, atlamalar kesik çizgili ok (geri dönüş sol kenardan, ileri atlama sağ kenardan). Dururken bütün yol, çalarken ölçü ölçü çizilir. "✎ Yolu notada çiz" düğmesi (`rdraw`, cihazda hatırlanır); sınavda sorular bitene kadar kapalı.

## Gösterim videoları
- Konulara, egzersizlere ve teori derslerine `demo: {yt: "VIDEO_ID", start?: saniye}` eklenebilir; video sayfanın içinde oynar.
- Oturuş, baget tutuşu ve bas davul tekniği dersleri henüz yazılmadı (`soon`); Alper'in kendi videoları bunlara gelecek.

## Şarkılar ve senkron
- **Şarkı kütüphanesine sadece tam şarkılar girer** (Alper'in tam notasını gönderdikleri). Beat egzersizleri (Seven Nation Army, Vultures, Scar Tissue, Californication…) kütüphanede değil, "Bilinen beat'ler"de; şarkıdan sadece o beat'in çalındığı kısım (örn. bir kıta) `clip` ile döngüde çalar.
- Sıfırdan başlayanlar 4. adım "İlk şarkı beat'leri" = Seven Nation Army, sonra Vultures (21 Guns 6. adımda).
- **Seven Nation Army** (`seven-nation-army`, kategori `temel`, Bilinen beat'lerin başında): sadece nakaratın beat'i (Alper istedi: beat'in kendisi, % işaretleri yok, sadece nakarat dönsün): 4 ölçü yazılı (A, A, 3. ölçüde dörtlük triplet, A), `sub: 3`, `clip: 8`: şarkının nakaratı (sesin 27.–34. ölçüleri, 52,06 s'den) döngüde. Albüm sesi D_QLxj8jCF0, ≈124 BPM. Notanın ölçü numaraları = sesin 0'dan sayılan ölçüleri (ilk haritada 1 ölçü kaymıştı; şarkı sözü zaman damgalarıyla doğrulandı: köprü 48,3 s, nakarat 52,1 s).
- `loop: true`: kısa groove şarkı boyunca döngüde çalar, çocuk şarkıları gibi (`loopSong`). `pre: N` = baştaki N ölçü bir kez çalınır, döngü sonrakileri tekrarlar (hem şarkıyla hem sadece davulda; tekrar işareti N. ölçüde başlar).
- **Vultures** (John Mayer, resmi albüm sesi 9WDkazi__Bw, 98 BPM): ilk ölçü (`pre: 1`) 4. vuruştaki tek trampet (şarkının girişi), sonra giriş groove'u 2 ölçü (1+1, sonra 1+2) döngüde. Steve Jordan groove'u yer yer değiştiriyor, onları çalmıyoruz (notta yazıyor). Harita sesten çıkarıldı. Atak çalışmasında da ritim olarak seçilebilir.
- **Scar Tissue** (`senkop-3`, albüm sesi tpYdGgzCW-M) ve **Californication** (`senkop-4`, A__cH65WRvE): `clip: 16`, ilk kıta döngüde (Alper istedi). Scar Tissue: 4 ölçü giriş, groove 10,82 s'de girer, kıta 16 ölçü (10,82–53,80). Californication: kıta 20,70–60,87 s (16 ölçü; davul 10,69 s'de giriyor, ilk 4 ölçü giriş riff'i). Bölüm sınırları lrclib.net'in zaman damgalı şarkı sözlerinden (sadece zamanlar kullanıldı, söz yazılmadı) ve haritadan bulundu. Tempo insan elinde kayıyor (Scar ≈89, Californication ≈96,5 BPM), harita ölçü ölçü.
- **Ses analizi (11 Aralık yöntemi)**: uygulama tarayıcısında (built-in browser) YouTube sayfasını aç, reklamı tab.click ile geç, `video`'yu `createMediaElementSource` → 3 bant (LP 120, 1,5–5 kHz, HP 7 kHz) → ScriptProcessor, çıkış gain 0 (sessiz). Kayıt 20 s'lik parçalarla: her parça seek + play, ilk sıfır olmayan örnek = parçanın başlangıç zamanı (kesin hizalama). Onset'ler sayfada çıkarılır, analiz de sayfada yapılır (veri büyük, dışarı taşıma): DP beat takibi (güçlü tempo önseli), ya da bilinen groove'la ölçü ölçü şablon eşleştirme; ölçünün 1'i 16'lık pozisyon histogramıyla (kick/trampet) doğrulanır. Sabit grid yetmez, tempo kayıyor. Sekme YouTube'da bitince başka videoya geçiyor; veriyi önce al.
- Şarkı ölçüleri ile ses arasındaki eşleşme `yt.map` (`[ölçü, saniye]`) ile tutulur; uygulama noktalar arasını ölçü numarasına göre doğrusal doldurur.
- 10 Aralık 2026: 21 Guns, The Reason, Radioactive ve Sunflower resmi albüm sesine ("Provided to YouTube") geçirildi, haritaları sesin kendisinden çıkarıldı. Yöntem: Alper'in bilgisayarındaki uygulama tarayıcısında videoyu sessizce çalıp WebAudio ile kaydet, kısa bir seek kesitiyle zamanı sabitle, 3 bantlı onset zarfı çıkar, notadaki vuruşları (kick/trampet/hi-hat) şablon olarak ölçü ölçü eşleştir, sonra belirgin yerleri onset listesiyle elle doğrula. Dikkat: rock groove'ları yarım ölçü (2 vuruş) ve sekizlik kaymaya açık; tüm şarkı boyunca uzun pencereyle faz kontrolü yap.
- Bulgular: 21 Guns kayıtta sabit tempolu değil (≈79 → 83 → 81 BPM), harita ölçü başına nokta içeriyor; girişte 7. ölçü 3 vuruş, 93. ölçü biraz uzun. The Reason 83,0, Radioactive 68,3, Sunflower 90,0 BPM sabit.

## Metot planı (11 Aralık, karar bekliyor)
- Alper'in sesli notları: kütüphane hem çok detaylı hem anlaşılır olsun, metot ayrı dursun; her öğrenci farklı; kütüphane büyüsün ama çöplüğe dönmesin (şarkının ritmini şarkıyı bilmeden bulabilmek).
- Taslak Claude dokümanında: https://claude.ai/artifact/KCRintXVLwZKryKwxiNxuW (10 seviyelik omurga, öğrenciye göre değişenler, ana sayfa, kütüphane için otomatik etiketler ve ritimle arama). Alper'in kararları gelmeden ana sayfayı ve yolları değiştirme.

## Yapılacaklar (senkron, Alper sonraya bıraktı)
- **Sesten ölçülecek kesitler (bilgisayardaki Claude uygulaması açıkken)**: Billie Jean (`beat-a`'nın `songs`'una kesit), Can't Stop (`cant-stop`, Alper'in notası: kick 1, 1&, 3&; trampet 2, 4; ghost 2a ve 3e; kıta döngüde dönecek). İkisinin de resmi albüm sesini bul, haritayı çıkar, kıtanın yerini bul (lrclib zaman damgaları + sesin bant enerjisi).
- **Boulevard of Broken Dreams**: video zaten resmi audio (hBvJyi3fbtA); haritası henüz sesle kontrol edilmedi.
- **Livin' on a Prayer**: 11 Aralık 2026'da resmi albüm sesine (YBdyc1WDlBQ) ve sesten çıkarılan ayrıntılı haritaya geçti; köprüden sonraki geçiş ölçüsü sesle uyumlu olarak 3/4 yerine 2/4 (dörtlük triole). Giriş Alper'in kulağıyla düzeltildi: müzik 14,57. saniyede başlıyor ve 4 ölçü sayıyor; nota 14,57'de başlar, `Sayım` 3 ölçü sus + 4. ölçünün sonunda atak, `Giriş` 10 ölçü (2 ölçülük cümleler, son ölçü break), kıta 14. ölçüde (0'dan). Harita eskisinin 3 ölçü geri kaydırılmışı (toplam 129 ölçü). 2/4'lük ölçü (107) civarındaki harita noktaları bu kaydırmayla tam oturmayabilir: Alper oradan bir şey derse o kısmı sese göre düzelt.
- **Radioactive**: notadaki giriş esi 16 ölçü, albümde 8 (yarım-zaman). İstenirse `mr` 16 → 8 yap ve haritayı 8 ölçü kaydır (`[[0,0.137],[52,182.856]]`).
- Öğrenciler "Dokunarak senkronla" ile kendi senkronlarını cihaza kaydedebilir (`ytmap.<id>.<videoId>`). "Senkron değerlerini kopyala" ile aldıkları değerler bu haritaya eklenebilir.
