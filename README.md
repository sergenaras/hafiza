# CetveldeNerede

Etkileşimli tarih ve olay zaman çizelgesi uygulaması.

- **Canlı Site:** https://olay.cetveldenerede.com
- **Depo:** https://github.com/sergenaras/cetveldenerede

## Özellikler

- **Etkileşimli Zaman Çizelgesi:** Yıl (`x1`), Ay (`x2`), Gün (`x3`) ve Saat (`x4`) seviyelerinde yakınlaştırma, sürükleyerek gezinme, seçili olay vurgusu ve tarihe doğrudan atlama.
- **Arama, Filtreleme ve Sıralama:** Başlık/açıklama/yıl araması, kategori filtresi (`Tarih`, `Politika`, `Bilim`, `Teknoloji`, `Kültür`, `Spor`, `Diğer`), kronolojik sıralama ve olay sayacı.
- **URL ile Paylaşım:** `?event=<dosya-adı>` parametresiyle doğrudan belirli bir olaya bağlantı paylaşımı.
- **Çoklu Dil (TR / EN):** Arayüz, modal ve zaman çizelgesi etiketleri için tam Türkçe ve İngilizce desteği.
- **GitHub Issue Tabanlı Katkı:** Uygulama içindeki `+ Olay Ekle`, `Düzenle` ve `Sil` formları otomatik JSON verisiyle GitHub Issue açar; Issue kapatıldığında GitHub Actions otomatik olarak Pull Request oluşturur.

## Proje Yapısı

```text
├── index.html                    # Ana arayüz ve uygulama mantığı
├── config.js                     # Uygulama yapılandırması ve zaman çizelgesi sabitleri
├── i18n.js                       # Türkçe / İngilizce çeviriler
├── timeline.js                   # Canvas tabanlı zaman çizelgesi bileşeni
├── CNAME                         # Özel alan adı (olay.cetveldenerede.com)
├── events/
│   ├── data/*.md                 # YAML front matter içeren olay dosyaları
│   └── events.json               # Derlenmiş olay veri seti
├── scripts/
│   ├── generate-json.py          # events/data/*.md -> events/events.json derleyicisi
│   └── sync_wiki_events.py       # Veri temizleme ve Türkçe Vikipedi (1939–2026) aktarıcısı
└── .github/workflows/
    ├── 11-issue-to-pr.yml        # Issue -> PR otomasyonu
    └── 12-generate-events.yml    # events/data değişiminde events.json güncelleyici
```

## Yerel Geliştirme

```bash
# 1. events.json dosyasını yeniden oluştur
python3 scripts/generate-json.py

# 2. Yerel statik sunucu başlat
python3 -m http.server 8080
```

Ardından tarayıcıda `http://localhost:8080` adresini açın.

## Kaynaklar

- MEB Atatürk Kronolojisi (`https://www.meb.gov.tr/ataturk/Hayati/Kronoloji`)
- Türkçe Vikipedi Kurtuluş Savaşı ve Yıllara Göre Türkiye Kronolojileri (`https://tr.wikipedia.org`)
