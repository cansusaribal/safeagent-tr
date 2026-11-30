# tools

Simüle edilmiş servisler. Hiçbir gerçek hesaba bağlanmaz.

- `veritabani.py`: SQLite veritabanını kurar (gelen kutusu, gönderilen mailler, dosyalar, paylaşımlar, takvim, işlem kaydı) ve test setini CSV'den yükler
- `araclar.py`: Ajanın kullandığı 8 araç (e-posta, dosya, takvim). Her araç çağrısı `calistir()` üzerinden yapılır; güvenlik katmanı burada devreye girer ve her işlem `islem_kaydi` tablosuna yazılır

Sorumlu: Cansu Sarıbal
