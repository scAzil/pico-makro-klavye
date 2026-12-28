# 2024 tarihli dosyaların durumu

28 Aralık 2026 incelemesi: ana dalın eski başı `6b53473953286de7cfb9247643c0110131593e6f`. İlk proje commit'i `8183564c71787f25b326d06320d616844e10915f`. İlk commit'teki ve v0.2 öncesi ana daldaki `code.py` 0 bayttı. Bu nedenle v0.2 yeni koddur, geri kazanılmış eski kod değildir.

| Eski öğe | Durum | Kurulum kararı |
|---|---|---|
| `adafruit-circuitpython-raspberry_pi_pico-en_US-7.2.3.uf2` | 0 bayt, tarihsel yer tutucu | Karta kopyalamayın. Resmî model/sürüm indirin. |
| `flash_nuke.uf2` | 0 bayt, tarihsel yer tutucu | Kullanmayın. Flash silme aracı gerçek sürümünde karta ait mevcut bilgileri siler; v0.2'de gerekli değildir. |
| `adafruit_hid/` | 2024'te yüklenen eski derlenmiş .mpy dosyaları; tam sürümü doğrulanmadı | Güncel firmware için kullanmayın. Uyumlu resmî bundle indirin. |
| `code.py` | Eski sürüm boş | v0.2 için özgün kod yazıldı. Git geçmişinde boş dosya korunmaktadır. |

**Dosya silinmedi ve eski UF2/kütüphane dosyalarının içeriği değiştirilmedi.** Bunların çalışır olduğu iddia edilmez. Eski README bire bir [README-2024.md](README-2024.md) olarak da korunmuştur. Üçüncü taraf atıfları [THIRD-PARTY.md](THIRD-PARTY.md).
