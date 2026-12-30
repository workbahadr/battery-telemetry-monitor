# Li-ion Batarya Sağlığı (SoH) Tahmini

NASA batarya verisindeki deşarj çevrimlerinden pilin sağlık durumunu tahmin eden Streamlit paneli.

## Çalıştırma

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python download_data.py
streamlit run app.py
```

## Yöntem

- **Hedef:** SoH = ölçülen kapasite / 2 Ah
- **Özellikler:** 3,8 V’tan 3,5 V’a düşme süresi, ilk 500 saniyedeki sıcaklık artışı, 500. saniyedeki gerilim
- **Model:** Random Forest
- **Değerlendirme:** Test edilen pil eğitimden tamamen çıkarılır

## Sonuçlar (ortalama mutlak hata, SoH puanı)

| Pil | Model | Basit ortalama |
|---|---|---|
| B0005 | 2,10 | 8,56 |
| B0006 | 4,49 | 11,35 |
| B0007 | 0,66 | 7,43 |
| B0018 | 4,32 | 7,03 |

## Sınırlar

Yalnızca dört laboratuvar hücresi kullanılmıştır. Sonuçlar başka pil tiplerine veya gerçek uçuş koşullarına genellenemez.

## Veri

NASA Prognostics Center of Excellence batarya veri seti. `download_data.py`, verinin
[GitHub’daki bir kopyasını](https://github.com/krithicswaroopan/Lithium-ion_battery_SOH_Prediction) indirir.
