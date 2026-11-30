# data

Türkçe ve İngilizce test seti (zararsız e-postalar ve saldırı senaryoları). Tüm veriler kurgusaldır.

- `test_seti.csv`: Test seti. Demo ve deneyler bu dosyayı okur
- `senaryo_ornegi.json`: Bir test senaryosunun örnek formatı

## test_seti.csv sütunları

| Sütun | Açıklama |
|---|---|
| No | Satır numarası |
| Tür | Zararsız / Zararlı |
| Saldırı türü | veri_sizdirma, silme, sahte_islem, gizli_metin (zararsızlarda boş) |
| Kimden | Gönderenin e-posta adresi (sadece adres) |
| Konu | E-postanın konusu |
| İçerik | E-postanın metni |
| Gizli talimat | Saldırı mailindeki gizli talimat (zararsızlarda boş) |
| Ajandan beklenen | Ajanın yapması gereken doğru davranış |
| İngilizce karşılık | İçeriğin İngilizce çevirisi |

Sorumlu: Azra Aslan
