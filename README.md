# AZiL Pico Makro Klavye

**v0.2 — yeniden geliştirilmiş eğitim örneği (28 Aralık 2026)**  
Raspberry Pi Pico / Pico W ile beş fiziksel butondan oluşan USB klavye.

İlk projenin 2024'teki amacı oyun için küçük bir **W, A, S, D ve Space** klavyesi yapmaktı. Bu amaç korunmuştur. Eski `code.py` dosyası ilk commit dahil erişilebilir ana dal geçmişinde boş olduğu için v0.2 kodu yeni yazılmıştır; eski kodun geri kazanıldığı iddia edilmez. [2024 özgün README](docs/README-2024.md) değişmeden saklanmıştır.

> **Doğrulama:** 7/7 sahte GPIO/HID ile CPython testi geçti. Gerçek Pico kartı, CircuitPython firmware'i ve fiziksel USB klavye testi henüz yapılmadı.

## Özellikler

- Beş fiziksel buton, her butona bir fiziksel tuş işlevi.
- Dahili pull-up, aktif-düşük okuma, 25 ms yazılımsal kontak sıçraması (debounce) filtresi.
- Başlangıçta tüm butonlar 100 ms boyunca serbest kalana kadar hiçbir basış gönderilmez.
- Tuş basılıyken geleneksel klavye gibi basılı tutulur, bırakılınca bırakma raporu gönderilir. Yazılım kendisi tekrar basmaz; işletim sisteminin normal tuş tekrarı olabilir.
- İki ayrı fiziksel buton ayrı ayrı çalışır. Herhangi bir tek basıştan birden çok tuş, komut, parola veya oyun otomasyonu üretilmez.
- USB bağlantısı mevcutken normal durdurma/hata anında tuşlar bırakılmaya çalışılır. Ani güç/USB kaybında HID raporunun teslimi garanti değildir.
- Wi-Fi, sürücü kurulumu, arka planda komut çalıştırma yok. Kullanıcıya ait test bilgisayarında ve izin verilen ortamlarda kullanın.

## Malzemeler ve pinler

- Raspberry Pi Pico veya Pico W (**RP2040**, Pico 2/Pico 2 W ayrı modeller).
- 5 normalde açık mekanik buton, jumper kablo, breadboard veya güvenli bağlantı kartı.
- USB **veri** kablosu.
- Dahili pull-up kullanıldığı için harici pull-up direnç gerekmez.

| Buton | GPIO | Pico fiziksel pin | Varsayılan | Alternatif |
|---|---:|---:|---|---|
| 1 | GP2 | 4 | W | F13 |
| 2 | GP3 | 5 | A | F14 |
| 3 | GP4 | 6 | S | F15 |
| 4 | GP5 | 7 | D | F16 |
| 5 | GP6 | 9 | SPACE | F17 |
| Ortak uç | GND | 8 | — | — |

Her butonun bir ucunu ilgili GPIO'ya, diğerini ortak **GND**'ye bağlayın. Açık buton HIGH, kapalı buton LOW okur. Dört bacaklı butonun hangi uçlarının ortak olduğunu multimetreyle doğrulayın. USB kablosu çıkarılmışken bağlantıları yapın. Pico GPIO'ları 3,3 V mantıktadır; GPIO'ya harici gerilim veya 5 V uygulamayın. Besleme yalnız USB üzerinden yapılır. [Resmî Pico pin şeması](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008309-DS-1-Pico-R3-A4-Pinout.pdf).

## Kurulum (CircuitPython)

1. Kartınızı doğrulayın. [Pico için resmî firmware](https://circuitpython.org/board/raspberry_pi_pico/) veya [Pico W için resmî firmware](https://circuitpython.org/board/raspberry_pi_pico_w/) sayfasından doğru modelin **kararlı** CircuitPython UF2 sürümünü seçin. Mevcut kart içeriğini önce yedekleyin. Bu depo eski/boş UF2 dosyalarını kurulum için kullanmaz.
2. USB bağlantısı kesikken BOOTSEL butonunu basılı tutun ve veri kablosunu bağlayın. RPI-RP2 sürücüsü açılınca BOOTSEL'i bırakıp indirilen doğru UF2 dosyasını bu sürücüye kopyalayın. Kart yeniden açılır ve CIRCUITPY sürücüsü görünür.
3. [Resmî CircuitPython kütüphane paketinden](https://circuitpython.org/libraries) kurduğunuz CircuitPython **ana sürümüyle eşleşen** bundle dosyasını indirin/çıkarın. Bundle içindeki `lib/adafruit_hid` klasörünü karttaki `CIRCUITPY/lib/` içine kopyalayın. Kartta eski kök `adafruit_hid` kopyası varsa yedeğini alıp kart dışına taşıyın; eski kopyanın yeni kütüphaneyi gölgelemesine izin vermeyin.
4. Yalnız bu deponun [`code.py`](code.py) dosyasını `CIRCUITPY/code.py` olarak kaydedin. Önceden bulunan kodunuzu ayrıca yedekleyin; deponun tamamını karta kopyalamayın. Varsayılan USB HID klavye kullanılır; özel `boot.py` gerekmez. Daha önce özel USB ayarı yaptıysanız HID klavye ve seri bağlantının etkin olduğundan emin olun.
5. Butonların tamamını bırakın. Sonra güvenli bir boş test alanında, örneğin boş bir metin düzenleyicide birer birer basarak deneyin. Bir tuş sürekli basılı görünürse USB'yi çıkarın, bağlantıları doğrulayın ve güvenli ortamda yeniden başlatın.

### Eşleme değiştirme

`code.py` içindeki `PROFILE = "WASD_SPACE"` varsayılan seçimdir. `"FUNCTION_KEYS"` seçerseniz F13–F17 gönderilir. Bu tuşların tanınıp tanınmadığı işletim sistemi ve uygulamaya bağlıdır; boş metin editöründe görünmeyebilir. Yeni eşleme için yalnız `profile_keycodes()` içindeki beş farklı tek tuşu değiştirin. Tuş kodları fiziksel HID tuş konumlarını temsil eder; işletim sistemi klavye düzenine göre görünen karakter değişebilir.

## Test

Donanımsız:

```bash
python3 -B tests/test_keyboard.py
```

7/7 CPython testi: açılışta basılı butonu yok sayma, sıçrama filtresi ve tekrar yok, bağımsız iki fiziksel butonun bırakılması, sayaç taşması, eşleme kısıtları, iki profil, sahte kart giriş noktasında kesme sonrası tuş bırakma ve GPIO kapatma.

Gerçek kart kabul kontrolü (henüz yapılmadı):

- Her butonda tek doğru tuş raporu; bırakınca duruş; aynı butona yeniden basınca yeni olay.
- Açılış esnasında bir buton basılı iken istemsiz tuş raporu yok; tüm butonlar serbest kalınca yeni basış kabulü.
- İki buton basılıyken yalnız fiziksel basışlara karşılık gelen tuşlar; biri bırakılınca yalnız ilgili tuş bırakılır.
- Çok kısa basışlar filtrelenebilir; 25 ms ve tarama gecikmesi fiziksel ölçümle incelenmelidir.
- Seri konsolda durdurma (Ctrl+C) ardından basılı tuş kalmadığını kontrol edin. Ani USB çıkarma sonrası uygulama davranışını ayrıca doğrulayın.
- Başarı kaydı: kart modeli, CircuitPython sürümü, HID bundle sürümü, OS, tarih ve sonuçlar.

Ayrıntılar: [tarihsel dosyalar](docs/LEGACY.md) · [üçüncü taraf bildirimleri](docs/THIRD-PARTY.md) · [sürüm notları](CHANGELOG.md).

## Kaynaklar ve diğer projeler

- [Adafruit HID API belgeleri](https://docs.circuitpython.org/projects/hid/en/latest/api.html)
- [CircuitPython](https://circuitpython.org/)
- [AZiL Elektronik Atölyesi](https://github.com/scAzil/azil-elektronik-atolyesi)
- [AZiL proje portföyü](https://github.com/scAzil/azil-assets/blob/main/PORTFOLIO.md)

## English summary

Educational five-button USB keyboard for Raspberry Pi Pico/Pico W. The 2024 WASD + Space concept is retained in the new v0.2 implementation, with optional F13–F17 mapping, active-low buttons, debounce and safe startup. Each key follows a physical button only. Seven CPython mock tests passed; actual CircuitPython, USB and hardware tests are pending. Obtain firmware and the matching Adafruit HID bundle from official sources; legacy UF2 placeholders are empty.
