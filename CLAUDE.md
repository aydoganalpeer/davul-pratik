# Davul Pratik: çalışma notları

Alper'in (Amsterdam'da davul öğretmeni) öğrencileri için davul pratik uygulaması. Arayüz Türkçe, Hollandaca ve İngilizce. Alper Türkçe yazar, ona Türkçe cevap ver.

- Canlı site: https://aydoganalpeer.github.io/davul-pratik/ (GitHub Pages, bu repo)
- Claude artifact kopyası: slug 0a845aa6-41df-43a9-9895-dfd31b05b301. Her yayında repo ile birlikte o da güncellenir.

## Kurallar (Alper'in istekleri)
- Mesaj ya da e-posta göndermeden önce mutlaka Alper'e sor.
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
- **Minikler** (`#minik`): her davul kendi renkli satırında. 4 seviye: eller (tomlar ve trampet) → hi-hat → ayak → tomlu ritimler. El satırında `B` iki eli birlikte gösterir.
- **Çocuklar** (`#cocuk`): duraklar ve şarkı seviyeleri.
- **Genç ve yetişkin** (ana sayfa): Yollar ve kütüphane.

## Yollar (`paths.pro`)
- Sıfırdan başlayanlar (14 adım), Okumayı geliştir (10 adım), Groove'u geliştir (10 adım).
- Her adım karışık: biraz okuma, teknik, groove ve şarkı.
- İçerik türleri: `e:` egzersiz, `d:` konu, `t:` teori dersi.
- İlerleme cihazda saklanır (`dp.pdone`).

## Kütüphane
- Bölümler: Teori, Nota okuma (15 seviye), Teknik ve rudimentler (26 NARD dahil), Groove ve koordinasyon, Stiller, Ataklar, Şarkılar.
- Groove ve koordinasyon içindeki konular: temel beat'ler → 2/4 parçalarla groove kurucu → 16'lık hi-hat (Moeller ve sırayla) → 16'lık kick.

## Gösterim videoları
- Konulara, egzersizlere ve teori derslerine `demo: {yt: "VIDEO_ID", start?: saniye}` eklenebilir; video sayfanın içinde oynar.
- Oturuş, baget tutuşu ve bas davul tekniği dersleri henüz yazılmadı (`soon`); Alper'in kendi videoları bunlara gelecek.

## Şarkılar ve senkron
- Şarkı ölçüleri ile ses arasındaki eşleşme `yt.map` (`[ölçü, saniye]`) ile tutulur, albüm şarkı sözü zamanlarından hesaplandı.
- Öğrenciler "Dokunarak senkronla" ile kendi senkronlarını cihaza kaydedebilir (`ytmap.<id>.<videoId>`). "Senkron değerlerini kopyala" ile aldıkları değerler bu haritaya eklenebilir.
