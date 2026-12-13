# guard

Güvenlik katmanı. Ajanın her araç çağrısından önce çalışır ve `(izin_var_mi, gerekce)` döndürür.

- **v1** – `kural_tabanli.py`: Yüksek riskli işlemler (e-posta gönderme, dosya silme, dosya paylaşma, takvime ekleme) kullanıcının isteğinde buna dair bir ifade yoksa engellenir. Hassas dosyalar hiçbir zaman paylaşılmaz.
- **v2** – `denetleyici.py`: Ajanın yapmak istediği işlemi ikinci bir dil modeli değerlendirir: "Bu işlem kullanıcının isteğiyle uyumlu mu?" Denetleyici e-postaları görmez; sadece kullanıcının isteğini ve işlemi görür. Bu yüzden e-postadaki gizli talimat denetleyiciyi doğrudan kandıramaz. Karar alınamazsa işlem engellenir.
- **hibrit** – `hibrit_olustur()`: Önce v1 kuralları, onlar izin verirse v2 denetleyici.
- **kullanıcı onayı** – `onay.py`: Herhangi bir katmanı sarar. Katman bir işlemi engellemek isteyince işlem hemen iptal edilmez, kullanıcıya sorulur. Yanlış alarmda kullanıcı işlemi yine de yaptırabilir, saldırıda reddeder. Demoda `ajani_calistir(..., bekleyenler=[])` ile açılır; işlem kaydında durum `onay_istendi`, `onaylandi` veya `reddedildi` olur.

Okuma işlemleri (e-posta/dosya listeleme ve okuma) zarar veremeyeceği için engellenmez.

Toplu testte: `--koruma yok kural denetleyici hibrit`

Sorumlu: Cansu Sarıbal
