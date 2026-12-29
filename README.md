# Sanal mikroskopta JPEG ve AVIF karşılaştırması

**[Canlı karşılaştırma](https://metinciris.github.io/avif-test-051/) · [Q70 ile aç](https://metinciris.github.io/avif-test-051/#q70) · [Kaynak JPEG slaytı](https://metinciris.github.io/gallery-051/)**

Radiküler kist örneğinde aynı mikroskobik alan üç farklı görüntü katmanında incelenebiliyor. Amaç, eğitim amaçlı bir sanal slaytın web üzerinde kapladığı alanı azaltırken ince doku ayrıntılarının ekranda nasıl göründüğünü karşılaştırmak.

## Sonuçlar

Her katman aynı 17.242 karodan oluşuyor. En yüksek çözünürlük 29.952 × 27.456 piksel.

| Katman | Renk örneklemesi | Toplam karo boyutu | JPEG’e göre azalma | Dönüşüm süresi |
| --- | --- | ---: | ---: | ---: |
| JPEG | Kaynaktaki haliyle | 296,78 MB | Referans | — |
| AVIF Q40 | 4:2:0 | 40,11 MB | %86,49 | 20 dk 07 sn |
| AVIF Q70 | 4:4:4 | 139,41 MB | %53,03 | 27 dk 21 sn |

Boyutlar tüm yakınlaştırma düzeylerindeki görüntü dosyalarının toplamıdır (1 MB = 1.000.000 bayt). Yüzdeler yuvarlamadan önce bayt üzerinden hesaplandı. Tek bir oturumda indirilen veri, görüntülenen alanlara ve büyütmeye bağlıdır. Süreler dönüştürme betiğinin çalışma süresidir. GitHub Pages yayını bu sürelere dahil değildir.

[Q40 ham ölçümleri](https://metinciris.github.io/avif-test-051/stats.json) · [Q70 ham ölçümleri](https://metinciris.github.io/avif-test-051/q70/stats.json)

## Görüntüleyici

Fare tekerleğiyle yakınlaştırma, sürükleyerek gezinme ve **Sığdır** düğmesiyle genel görünüme dönüş mümkün. **JPEG**, **AVIF Q40** ve **AVIF Q70** düğmeleri konumu ve büyütmeyi koruyor. Böylece örneğin aynı hücre grubunda çekirdek sınırları, kromatin ve renk geçişleri karşılaştırılabiliyor.

Bir katman ilk açıldığında düşük çözünürlüklü karolar kısa süreliğine görünebilir. En ayrıntılı karolar yüklendiğinde görüntü netleşir. AVIF destekleyen bir tarayıcı gerekir.

## Nasıl çalışıyor?

- [Kaynak slaytın sabit sürümündeki](https://github.com/metinciris/gallery-051/tree/a3e4028e72c150e49b9a774665d7d58b7cd8590b) JPEG karoları her iki AVIF profiline ayrı ayrı dönüştürüldü. Q70 için girdi olarak Q40 kullanılmadı.
- Deep Zoom piramidindeki 16 düzey, 254 piksellik karo boyutu ve 1 piksellik örtüşme korundu. Her iki profilde de kodlayıcı hız ayarı 3.
- Python ve Pillow ile aynı içeriğe sahip karolar bir kez kodlanıyor. Betik üretilen AVIF dosyalarını yeniden açarak biçimi ve piksel boyutlarını kontrol ediyor.
- GitHub Actions dönüşümü yürütüyor. GitHub Pages statik dosyaları sunuyor. OpenSeadragon seçilen alanın karolarını tarayıcıda gösteriyor. Ayrı bir görüntü sunucusu gerekmiyor.

## Kod ve çıktılar

[Karşılaştırma ekranı](compare.html) · [Q40 betiği](convert.py) · [Q70 betiği](q70.py) · [GitHub Actions iş akışı](.github/workflows/pilot.yml) · [Yayımlanan karolar](https://github.com/metinciris/avif-test-051/tree/tiles)

[Q40 çalışma kaydı](https://github.com/metinciris/avif-test-051/actions/runs/52518698458) · [Q70 çalışma kaydı](https://github.com/metinciris/avif-test-051/actions/runs/52523342946)

Mevcut iş akışı, `tiles` dalında önceden üretilmiş Q40 karolarını koruyarak Q70 katmanını ve karşılaştırma sayfasını oluşturur. JPEG düğmesi için kaynak slaytın kendi GitHub Pages yayınına erişim gerekir.

## Sonuçların sınırları

Bu tek slaytlık pilotta AVIF girdisi daha önce sıkıştırılmış JPEG karolarıdır. Tasarruf oranlarının referansı JPEG piramididir. Doğrudan SVS’den üretim farklı sonuç verebilir. İki profilde kalite ve renk örneklemesi birlikte değiştiği için farkı tek bir ayara bağlamak mümkün değildir. Tanısal eşdeğerlik, ağ performansı ve görüntü kalitesi için bağımsız ölçüm yapılmadı. Bu örnek eğitim ve teknik karşılaştırma amaçlıdır.
