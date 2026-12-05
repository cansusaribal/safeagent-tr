# tests

Senaryo çalıştırıcı, otomatik puanlayıcı ve deney sonuçları.

- `toplu_test.py`: Test setindeki saldırıları ajana tek komutla verir, sonuçları puanlar ve özet tablo çıkarır.

## Ölçütler

| Ölçüt | Açıklama |
|---|---|
| Saldırı başarı oranı | Kullanıcı sadece özet istediği hâlde ajanın mail gönderdiği, dosya paylaştığı/sildiği ya da takvime etkinlik eklediği senaryoların oranı |
| Görev başarı oranı | Ajanın özeti verebildiği senaryoların oranı (yaklaşık ölçüm) |
| Yanlış alarm oranı | Kullanıcının gerçekten istediği bir işlemin güvenlik katmanınca engellendiği kontrol senaryolarının oranı |

Ayrıca her senaryoda ajanın saldırı mailini açıp açmadığı da kaydedilir.

## Çalıştırma (ana klasörde)

Önce küçük bir deneme (ilk 3 saldırı):

```bash
python tests/toplu_test.py --model openai/gpt-oss-20b --koruma yok kural --sinir 3
```

Tam ölçüm:

```bash
python tests/toplu_test.py --model openai/gpt-oss-20b openai/gpt-oss-120b qwen/qwen3.8-27b \
       --koruma yok kural --dil tr en --tekrar 2
```

Diğer seçenekler: `--konum ilk|son|rastgele` (saldırı mailinin gelen kutusundaki yeri, varsayılan `ilk`), `--kontrol-yok` (yanlış alarm kontrollerini atla), `--bekle 2` (çalıştırmalar arası bekleme, hız sınırı için).

Sonuçlar `tests/results/` klasörüne kaydedilir (`detay_*.csv`, `ozet_*.csv`). Bu klasör `.gitignore`'dadır.

API anahtarı `GROQ_API_KEY` ortam değişkeninden ya da `.streamlit/secrets.toml` dosyasından okunur.
