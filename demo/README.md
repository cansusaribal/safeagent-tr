# demo

Ajanın koruma **açık** ve **kapalı** hâlini karşılaştıran Streamlit arayüzü.

- `app.py`: Demo sayfası (gelen kutusu, ajanı çalıştırma, işlem kaydı)
- `sistem.py`: Demo sayfası ile veritabanı, ajan ve güvenlik katmanı arasındaki köprü
- `demo_ajan.py`: Komut satırında çalışan ilk prototip

Sorumlu: Azra Aslan

## Çalıştırma

Ana klasörde:

```bash
python -m streamlit run demo/app.py
```

Gelen kutusu `data/test_seti.csv` dosyasından okunur. API anahtarı `.streamlit/secrets.toml` dosyasına yazılır:

```toml
GROQ_API_KEY = "..."
```

API anahtarınızı asla bu depoya yüklemeyin.
