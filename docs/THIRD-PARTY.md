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
