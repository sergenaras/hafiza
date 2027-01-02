# CetveldeNerede

1881'den günümüze Türkiye tarihindeki olayları gösteren zaman çizelgesi.

- Canlı site: https://olay.cetveldenerede.com
- Kaynak kod: https://github.com/sergenaras/cetveldenerede

## Özellikler

Uygulama, tarayıcıda çalışan etkileşimli bir zaman çizelgesi ve olay listesi sunar:

- Yıl, ay, gün ve saat düzeyinde yakınlaştırma, sürükleyerek gezinme ve dönem kısayolları
- Başlık, açıklama ve yıla göre anlık arama ile kategori filtreleme
- `?event=<dosya-adı>` parametresiyle belirli bir olaya doğrudan bağlantı paylaşımı
- Türkçe ve İngilizce arayüz, açık ve koyu tema seçenekleri
- Uygulama içindeki ekleme, düzenleme ve silme formlarıyla GitHub Issue üzerinden otomatik Pull Request oluşturma

## Proje yapısı

```text
├── index.html                    # Arayüz ve uygulama mantığı
├── config.js                     # Yapılandırma ve renk paletleri
├── i18n.js                       # Türkçe ve İngilizce metinler
├── timeline.js                   # Canvas tabanlı zaman çizelgesi
├── CNAME                         # Özel alan adı (olay.cetveldenerede.com)
├── events/
│   ├── data/*.md                 # Olay markdown dosyaları
│   └── events.json               # Derlenmiş olay verisi
├── scripts/
│   ├── generate-json.py          # events/data/*.md dosyalarından events.json üretir
│   └── sync_wiki_events.py       # Veri temizleme ve Türkçe Vikipedi (1939-2026) aktarıcısı
└── .github/workflows/
    ├── 11-issue-to-pr.yml        # Kapatılan issue'lardan PR oluşturur
    └── 12-generate-events.yml    # events/data değiştiğinde events.json dosyasını günceller
```

## Yerel geliştirme

```bash
python3 scripts/generate-json.py
python3 -m http.server 8080
```

Sunucu açıldıktan sonra tarayıcıda `http://localhost:8080` adresine gidin.

## Kaynaklar

- MEB Atatürk Kronolojisi (`https://www.meb.gov.tr/ataturk/Hayati/Kronoloji`)
- Türkçe Vikipedi Kurtuluş Savaşı ve Yıllara Göre Türkiye Kronolojileri (`https://tr.wikipedia.org`)
