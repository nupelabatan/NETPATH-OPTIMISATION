# 📡 NETPATH OPTIMISATION

### Yapay Zekâ Destekli Güvenli Mobil Şebeke Optimizasyonu

NETPATH OPTIMISATION, mobil baz istasyonlarının ağ performansını analiz etmek, makine öğrenmesi ile ağ yükünü tahmin etmek ve güvenli müdahale kararları üretmek amacıyla geliştirilmiş bir simülasyon projesidir.

## 🎯 Projenin Amacı

Mobil ağlardaki performans sorunlarını tespit etmek, olası ağ yükünü tahmin etmek ve müdahale seçeneklerini risk değerlendirmesine göre incelemek.

## ⚙️ Temel Özellikler

- Baz istasyonu verilerinin simülasyonu
- Ağ performansının analizi
- Random Forest ile ağ yükü tahmini
- Tahmin belirsizliğinin hesaplanması
- Risk puanına dayalı güvenli karar mekanizması
- İnsan onayı gerektiren durumların belirlenmesi
- Müdahale senaryolarının simülasyonu
- Müdahale öncesi ve sonrası performans karşılaştırması

## 🧠 Kullanılan Teknolojiler

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Random Forest Regressor

## 🛡️ Güvenli Karar Mekanizması

Projenin temel bileşenlerinden biri güvenli karar mekanizmasıdır.

Bu mekanizma:
- Ağ yükünü, sinyal gücünü, gecikmeyi ve paket kaybını değerlendirir.
- Yapay zekâ tahmin belirsizliğini dikkate alır.
- Risk puanı hesaplar.
- Kritik veya belirsiz durumlarda otomatik müdahaleyi sınırlandırır.
- Gerektiğinde insan onayı ister.

## 📊 Veri ve Simülasyon

Proje kapsamında sentetik ağ verileri kullanılmaktadır. Sistem gerçek bir mobil operatör ağına bağlı değildir ve gerçek baz istasyonlarına müdahale gerçekleştirmez.

## 🚀 Çalıştırma

Gerekli kütüphaneleri yükleyin:

```bash
pip install streamlit pandas numpy scikit-learn
```

Projeyi çalıştırın:

```bash
python -m streamlit run app.py
```

## 📁 Proje Dosyaları

| Dosya | Görevi |
|---|---|
| app.py | Streamlit arayüzü |
| data_simulation.py | Ağ verisi üretimi |
| time_series.py | Zaman serisi üretimi |
| network_analysis.py | Ağ analizi |
| prediction_model.py | Yapay zekâ tahmin modeli |
| uncertainty_analysis.py | Tahmin belirsizliği |
| safe_decision.py | Güvenli karar mekanizması |
| intervention_simulation.py | Müdahale simülasyonu |
| performance_comparison.py | Performans karşılaştırması |
| main.py | Ana çalışma dosyası |

## 📌 Proje Durumu

NETPATH OPTIMISATION, yapay zekâ destekli güvenli mobil şebeke optimizasyonuna yönelik geliştirilmiş bir prototiptir. Mevcut çalışma simülasyon ve algoritma testleri üzerinden ilerlemektedir.