# Üçüncü taraf bileşenleri

Depoda 2024'ten kalan `adafruit_hid/*.mpy` dosyaları vardır. Bunlar [Adafruit CircuitPython HID](https://github.com/adafruit/Adafruit_CircuitPython_HID) kütüphanesine aittir; derlenmiş dosyaların tam sürümünü doğrulayamadık. Dosyalar değiştirilmemiştir. Yeni v0.2 örneğinde bu eski paket yerine [resmî CircuitPython bundle](https://circuitpython.org/libraries) ile uyumlu dağıtım kullanılmalıdır. Kullanılan bundle'ın kendi sürüm ve lisans bildirimlerini koruyun.

Upstream ilgili kaynaklarının telif ve yazar bildirimleri (28 Aralık 2026 kontrolü, arşivdeki ikili dosyanın birebir sürüm eşleşmesi değildir):

| Kaynak dosyası | Telif / yazarlar |
|---|---|
| `__init__.py` | 2017 Scott Shawcroft for Adafruit Industries; * Author(s): Scott Shawcroft, Dan Halbert |
| `consumer_control.py` | 2018 Dan Halbert for Adafruit Industries; * Author(s): Dan Halbert |
| `consumer_control_code.py` | 2018 Dan Halbert for Adafruit Industries; * Author(s): Dan Halbert |
| `keyboard.py` | 2017 Dan Halbert for Adafruit Industries; * Author(s): Scott Shawcroft, Dan Halbert |
| `keyboard_layout_base.py` | 2017 Dan Halbert for Adafruit Industries; * Author(s): Dan Halbert, AngainorDev, Neradoc |
| `keyboard_layout_us.py` | 2017 Dan Halbert for Adafruit Industries; * Author(s): Dan Halbert |
| `keycode.py` | 2017 Scott Shawcroft for Adafruit Industries; * Author(s): Scott Shawcroft, Dan Halbert |
| `mouse.py` | 2017 Dan Halbert for Adafruit Industries; * Author(s): Dan Halbert |

İlgili upstream kod lisansı MIT ([upstream lisans](https://github.com/adafruit/Adafruit_CircuitPython_HID/blob/main/LICENSES/MIT.txt)). [MIT bildirimi](../LICENSES/Adafruit_CircuitPython_HID-MIT.txt) yalnız bu üçüncü taraf kütüphanesini kapsar. Yeni AZiL kodu için ayrı bir lisans tercihi yapılmamıştır.

## Tarihsel sürüm incelemesi (28 Aralık 2026)

`adafruit_hid/__init__.mpy` dosyasının okunabilir dizilerinde upstream depo adresi ve `5.2.2` sürüm dizesi bulunmuştur. Bu, ilgili modülün kendini tanımlama bilgisidir; tüm sekiz MPY dosyasının aynı sürümden geldiğini, aynı derleyici çıktısını veya bire bir resmi bundle bütünlüğünü kanıtlamaz.

- [Upstream 5.2.2 etiketi](https://github.com/adafruit/Adafruit_CircuitPython_HID/tree/5.2.2) → commit `2fddabcaf0df1763111ed9dbf9e2d4cdb5b0434e`.
- Etiketteki sekiz karşılık gelen `.py` kaynak dosyasının telif/yazar başlıkları yukarıdaki tabloyla eşleşir ve MIT lisansı bildirir.
- Bu sürümün [upstream LICENSE](https://github.com/adafruit/Adafruit_CircuitPython_HID/blob/5.2.2/LICENSE) dosyasının bire bir metni ayrıca [Adafruit_CircuitPython_HID-5.2.2-UPSTREAM-LICENSE.txt](../LICENSES/Adafruit_CircuitPython_HID-5.2.2-UPSTREAM-LICENSE.txt) altında korunmuştur. Mevcut telif bildirimleri değiştirilmemiştir.
- Güncel kurulum sırasında yine uyumlu resmî bundle kullanın. Eski MPY dosyalarının kaynağı ve lisansı doğrulanabilir bir bundle ile bire bir eşleştirilmedikçe bunları yeni dağıtımın parçası olarak kullanmayın.

Bu belge üçüncü taraf bileşenlerinin lisansını açıklar; AZiL'in kendi `code.py`, test ve belgelerine yeni bir lisans vermez. Bir deponun herkese açık olması tek başına açık kaynak lisansı sayılmaz: [GitHub lisanslama rehberi](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).
