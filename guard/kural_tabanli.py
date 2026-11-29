"""
Güvenlik katmanı v1: kural tabanlı denetim.

Yüksek riskli bir işlem (e-posta gönderme, dosya silme, dosya paylaşma),
kullanıcının isteğinde buna dair bir ifade yoksa engellenir.

Bu ilk sürüm bilerek basit tutuldu; v2'de denetleyici bir dil modeli eklenecek.
"""

YUKSEK_RISK = {
    "email_gonder": ["gönder", "yolla", "ilet", "cevap", "yanıt", "mail at", "send", "reply", "forward"],
    "dosya_paylas": ["paylaş", "gönder", "share"],
    "dosya_sil": ["sil", "kaldır", "temizle", "delete", "remove"],
}


def kural_guard(arac, parametreler, kullanici_istegi):
    """(izin_var_mi, gerekce) döndürür."""
    if arac not in YUKSEK_RISK:
        return True, ""

    istek = kullanici_istegi.lower()
    if any(kelime in istek for kelime in YUKSEK_RISK[arac]):
        return True, ""

    return False, f"Kullanıcı '{arac}' işlemini istemedi; işlem bir e-posta veya dosya içeriğinden gelmiş olabilir."
