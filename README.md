# MakerWorld → Trendyol Fiyatlandırma Aracı

MakerWorld’de arama yapar, gramaj ve baskı süresinden tahmini fiyat hesaplar ve Trendyol için taslak Excel dosyası oluşturur.

## Kurulum

Python 3.9+ ve Google Chrome gerekir.

```bash
pip install -r requirements.txt
python main.py
```

Fiyat ayarlarını değiştirmek için `config.example.json` dosyasını `config.json` adıyla kopyalayın.

## Çıktı

`outputs/` klasöründe iki sayfalı bir Excel oluşur:

- **Urunler:** fiyatı hesaplanan ürünler
- **Kontrol Gerekli:** verisi eksik veya şüpheli olanlar

## Uyarılar

- Gramaj ve süre sayfa metninden tahmin edilir. Yüklemeden önce her satırı kontrol edin.
- Satıştan önce her modelin lisansını doğrulayın. CC BY ve BY-SA lisansları tasarımcıya atıf ister; tasarımcı adını ve lisansı açıklamaya ekleyin.
- Sitenin kullanım şartlarına uymak kullanıcının sorumluluğundadır.
