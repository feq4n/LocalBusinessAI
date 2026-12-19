# LocalBusiness AI — Türkçe uyarlama

Bu paket, `albertshiney/websitegenerator` deposunun iş akışından esinlenerek hazırlanmış, Android/telefon ekranlarında kullanılabilen sade bir Türkçe başlangıç sürümüdür. Orijinal projenin tamamı bu pakete kopyalanmamıştır; bu, yerel panel + görev listesi iskeletidir.

## Çalıştırma

Gerekli: Python 3.10+. Android üzerinde Termux veya bir bilgisayarda terminal kullanılabilir.

```bash
python tools/server.py
```

Tarayıcıdan `http://127.0.0.1:4310` adresini açın. Bir sektör, şehir ve hedef sayısı girerek görev listesi oluşturabilirsiniz. Kayıtlar `data/batches.json` dosyasında saklanır.

## Mevcut durum ve sınırlar

- Türkçe, mobil uyumlu görev paneli hazır.
- Yerel JSON kayıt API'si hazır.
- Gerçek Google Maps/Places araması, Firecrawl site değerlendirmesi, yapay zekâ ile site üretimi ve Vercel yayını bu sade sürüme bağlanmadı.
- Otomatik iletişim formu gönderimi kapalıdır. İşletme iletişimi yapılacaksa mesajı kişiselleştirip kendiniz kontrol ederek gönderin.
- `.env.example` yalnızca değişken adlarını gösterir; anahtarlar eklenmemiştir.

## Sonraki entegrasyonlar

Google Places API, Firecrawl API ve Vercel CLI ayrı ayrı yapılandırılmalıdır. API anahtarlarını `.env` içinde tutun, depoya veya herkese açık siteye koymayın.

## Kaynak

Özgün proje: https://github.com/albertshiney/websitegenerator
Lisans ve atıf şartlarını özgün depodan kontrol edin. Bu uyarlama orijinal yazarın resmi sürümü değildir.
