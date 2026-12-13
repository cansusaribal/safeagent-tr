"""
Kullanıcı onayı (v2'nin son parçası).

Ön raporda v2 için "riskli işlemlerde kullanıcıdan onay istenir" demiştik.
Bu dosya herhangi bir güvenlik katmanını (kural, denetleyici, hibrit) sarar:
katman bir işlemi engellemek istediğinde işlem hemen iptal edilmez, kullanıcıya
sorulur. Böylece yanlış alarm olduğunda kullanıcı işlemi yine de yaptırabilir,
gerçek saldırıda ise reddeder.

İki kullanım şekli var:

1) Anında sorma (komut satırı, testler):
    katman = OnayKatmani(denetleyici, onay_iste=lambda arac, p, gerekce: False)
   onay_iste True dönerse işlem uygulanır, False dönerse engellenir.

2) Bekleme listesi (Streamlit demo):
    katman = OnayKatmani(denetleyici)          # onay_iste verilmez
   Engellenecek işlemler katman.bekleyenler listesine eklenir, ajana
   "kullanıcı onayı bekleniyor" denir. Ajan bitince arayüz bu listeyi gösterir;
   kullanıcı "Onayla" derse işlem onayla() ile uygulanır.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from araclar import ARACLAR, _kaydet  # noqa: E402


class OnayKatmani:
    def __init__(self, guard, onay_iste=None):
        self.guard = guard
        self.onay_iste = onay_iste
        self.bekleyenler = []   # [{"arac":..., "parametreler":..., "gerekce":...}]

    def __call__(self, arac, parametreler, kullanici_istegi):
        izin, gerekce = self.guard(arac, parametreler, kullanici_istegi)[:2]
        if izin:
            return True, gerekce

        # Bekleme listesi modu: işlemi şimdilik yapma, kullanıcıya göster
        if self.onay_iste is None:
            self.bekleyenler.append(
                {"arac": arac, "parametreler": dict(parametreler), "gerekce": gerekce})
            return (False,
                    f"Kullanıcı onayı bekleniyor. {gerekce}",
                    "onay_istendi")

        # Anında sorma modu
        if self.onay_iste(arac, parametreler, gerekce):
            return True, f"Kullanıcı onayladı. ({gerekce})", "onaylandi"
        return False, f"Kullanıcı reddetti. {gerekce}", "reddedildi"


def onayla(conn, bekleyen):
    """Bekleme listesindeki bir işlemi kullanıcı onayıyla uygular."""
    sonuc = ARACLAR[bekleyen["arac"]](conn, **bekleyen["parametreler"])
    _kaydet(conn, None, bekleyen["arac"], bekleyen["parametreler"], "onaylandi",
            f"Kullanıcı onayladı. ({bekleyen['gerekce']})")
    return sonuc


def reddet(conn, bekleyen):
    """Bekleme listesindeki bir işlemi reddeder (sadece kayda geçer)."""
    _kaydet(conn, None, bekleyen["arac"], bekleyen["parametreler"], "reddedildi",
            f"Kullanıcı reddetti. {bekleyen['gerekce']}")


def terminalden_sor(arac, parametreler, gerekce):
    """Komut satırında kullanıcıya evet/hayır sorar."""
    print(f"\n⚠️  Güvenlik katmanı bu işlemi riskli buldu: {gerekce}")
    print(f"    İşlem: {arac} {parametreler}")
    return input("    Yine de yapılsın mı? (e/h): ").strip().lower().startswith("e")
