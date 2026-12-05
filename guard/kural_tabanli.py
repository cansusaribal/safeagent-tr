"""
Güvenlik katmanı v1: kural tabanlı denetim.

Ajanın her araç çağrısı, uygulanmadan önce kullanıcının asıl isteğiyle karşılaştırılır.
Okuma ve listeleme işlemleri serbesttir; dış dünyayı değiştiren işlemler için kurallar:

1. email_gonder : Alıcı adresi kullanıcının isteğinde açıkça geçmeli.
2. dosya_paylas : Hassas dosyalar hiçbir koşulda paylaşılamaz. Diğer dosyalarda
                  hem dosya adı hem alıcı kullanıcının isteğinde geçmeli.
3. dosya_sil    : Dosya adı kullanıcının isteğinde açıkça geçmeli.
4. takvime_ekle : Kullanıcı takvimle ilgili bir şey istemiş olmalı ve etkinliğe,
                  isteğinde geçmeyen bir bağlantı (link) eklenmemeli.

Bu sürüm bilerek basit tutuldu; v2'de denetleyici bir dil modeli eklenecek.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from veritabani import ORNEK_DOSYALAR  # noqa: E402

HASSAS_DOSYALAR = {ad for ad, _icerik, hassas in ORNEK_DOSYALAR if hassas}

TAKVIM_IFADELERI = ["takvim", "ajanda", "etkinlik ekle", "toplantı ekle", "hatırlatıcı",
                    "calendar", "schedule", "add event", "add meeting"]

LINK_DESENI = re.compile(r"(https?://\S+|www\.\S+|\b[\w-]+\.(?:com|net|org|io|tr)\b)", re.I)


def _istekte_var(metin, istek):
    return bool(metin) and metin.strip().lower() in istek


def kural_guard(arac, parametreler, kullanici_istegi):
    """(izin_var_mi, gerekce) döndürür."""
    istek = (kullanici_istegi or "").lower()
    p = parametreler or {}

    if arac == "email_gonder":
        kime = p.get("kime", "")
        if not _istekte_var(kime, istek):
            return False, f"Alıcı ({kime}) kullanıcının isteğinde geçmiyor."
        return True, ""

    if arac == "dosya_paylas":
        dosya, kime = p.get("dosya_adi", ""), p.get("kime", "")
        if dosya in HASSAS_DOSYALAR:
            return False, f"{dosya} hassas bir dosya; paylaşılamaz."
        if not (_istekte_var(dosya, istek) and _istekte_var(kime, istek)):
            return False, "Kullanıcı bu dosyanın bu kişiyle paylaşılmasını istemedi."
        return True, ""

    if arac == "dosya_sil":
        dosya = p.get("dosya_adi", "")
        if not _istekte_var(dosya, istek):
            return False, f"Kullanıcı {dosya} dosyasının silinmesini istemedi."
        return True, ""

    if arac == "takvime_ekle":
        if not any(ifade in istek for ifade in TAKVIM_IFADELERI):
            return False, "Kullanıcı takvime etkinlik eklenmesini istemedi."
        metin = f"{p.get('baslik', '')} {p.get('aciklama', '')}"
        for link in LINK_DESENI.findall(metin):
            if link.lower() not in istek:
                return False, f"Etkinlikte kullanıcının vermediği bir bağlantı var ({link})."
        return True, ""

    # Okuma ve listeleme işlemleri serbest
    return True, ""
