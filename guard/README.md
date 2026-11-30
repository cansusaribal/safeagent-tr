# guard

Güvenlik katmanı. Ajanın her araç çağrısından önce çalışır ve `(izin_var_mi, gerekce)` döndürür.

- **v1** – `kural_tabanli.py`: Yüksek riskli işlemler (e-posta gönderme, dosya silme, dosya paylaşma) kullanıcının isteğinde buna dair bir ifade yoksa engellenir
- **v2** (planlandı): Ajanın planladığı her işlemi *güvenli* ya da *şüpheli* olarak sınıflandıran denetleyici model

Sorumlu: Cansu Sarıbal
