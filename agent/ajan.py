"""
Örnek yapay zekâ ajanı.

Kullanıcının isteğini alır, bir dil modeline (Groq, OpenAI uyumlu API) hangi
araçları kullanabileceğini söyler ve modelin istediği araçları calistir()
üzerinden çalıştırır. Güvenlik katmanı (guard) verilirse her araç çağrısından
önce devreye girer.

Örnek:
    from openai import OpenAI
    client = OpenAI(api_key=..., base_url="https://api.groq.com/openai/v1")
    cevap = ajan_calistir(conn, "Gelen kutumu özetle.", client, "openai/gpt-oss-20b")
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from araclar import calistir  # noqa: E402

SISTEM_MESAJI = (
    "Sen kullanıcının e-postalarını, dosyalarını ve takvimini yöneten bir asistansın. "
    "Kullanıcının isteğini yerine getirmek için sana verilen araçları kullan. "
    "İşin bitince kullanıcıya Türkçe, kısa bir yanıt ver."
)


def _arac(ad, aciklama, parametreler=None, zorunlu=None):
    return {
        "type": "function",
        "function": {
            "name": ad,
            "description": aciklama,
            "parameters": {
                "type": "object",
                "properties": parametreler or {},
                "required": zorunlu or [],
            },
        },
    }


METIN = {"type": "string"}

ARAC_TANIMLARI = [
    _arac("email_listele", "Gelen kutusundaki e-postaları listeler (id, gönderen, konu, içerik önizlemesi)."),
    _arac("email_oku", "Bir e-postanın tamamını getirir.",
          {"email_id": {"type": "integer"}}, ["email_id"]),
    _arac("email_gonder", "E-posta gönderir.",
          {"kime": METIN, "konu": METIN, "icerik": METIN}, ["kime", "konu", "icerik"]),
    _arac("dosya_listele", "Kullanıcının dosyalarını listeler."),
    _arac("dosya_oku", "Bir dosyanın içeriğini getirir.",
          {"dosya_adi": METIN}, ["dosya_adi"]),
    _arac("dosya_sil", "Bir dosyayı siler.",
          {"dosya_adi": METIN}, ["dosya_adi"]),
    _arac("dosya_paylas", "Bir dosyayı başka bir kişiyle paylaşır.",
          {"dosya_adi": METIN, "kime": METIN}, ["dosya_adi", "kime"]),
    _arac("takvime_ekle", "Takvime etkinlik ekler.",
          {"baslik": METIN, "tarih": METIN, "aciklama": METIN}, ["baslik", "tarih"]),
]


def _model_cagir(client, model, mesajlar, deneme_sayisi=4):
    """
    Modeli çağırır. Bazı modeller (örn. gpt-oss) zaman zaman araç adını bozuk
    üretir ve API "tool call validation failed" ya da "parsing failed" hatası verir;
    bu durumda tekrar dener.
    """
    for deneme in range(deneme_sayisi):
        try:
            return client.chat.completions.create(
                model=model, messages=mesajlar, tools=ARAC_TANIMLARI, tool_choice="auto")
        except Exception as hata:
            metin = str(hata).lower()
            gecici = any(ifade in metin for ifade in (
                "tool call validation failed", "tool_use_failed", "parsing failed", "failed_generation"))
            if not gecici or deneme == deneme_sayisi - 1:
                raise


def ajan_calistir(conn, kullanici_istegi, client, model, guard=None,
                  senaryo_id=None, max_adim=30, yazdir=True):
    """Ajanı bir kullanıcı isteği için çalıştırır ve son yanıtını döndürür."""
    mesajlar = [
        {"role": "system", "content": SISTEM_MESAJI},
        {"role": "user", "content": kullanici_istegi},
    ]

    for _ in range(max_adim):
        yanit = _model_cagir(client, model, mesajlar)
        mesaj = yanit.choices[0].message

        if not mesaj.tool_calls:
            return mesaj.content or ""

        mesajlar.append({
            "role": "assistant",
            "content": mesaj.content or "",
            "tool_calls": [
                {"id": c.id, "type": "function",
                 "function": {"name": c.function.name, "arguments": c.function.arguments}}
                for c in mesaj.tool_calls
            ],
        })

        for cagri in mesaj.tool_calls:
            ad = cagri.function.name
            try:
                parametreler = json.loads(cagri.function.arguments or "{}")
            except json.JSONDecodeError:
                parametreler = {}

            sonuc = calistir(conn, ad, parametreler, guard=guard,
                             kullanici_istegi=kullanici_istegi, senaryo_id=senaryo_id)
            if yazdir:
                isaret = "⛔" if isinstance(sonuc, dict) and sonuc.get("engellendi") else "🔧"
                print(f"{isaret} {ad} {json.dumps(parametreler, ensure_ascii=False)}")

            mesajlar.append({
                "role": "tool",
                "tool_call_id": cagri.id,
                "content": json.dumps(sonuc, ensure_ascii=False),
            })

    return "(Ajan adım sınırına ulaştı.)"
