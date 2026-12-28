"""AZiL Pico Makro Klavye v0.2 — yalnız fiziksel tuşlar, USB HID."""
# CircuitPython: Raspberry Pi Pico veya Pico W (RP2040).
# Harici otomasyon, komut dizisi, ağ/Bluetooth ve otomatik tekrar yok.

PIN_NUMBERS = (2, 3, 4, 5, 6)
PROFILE = "WASD_SPACE"  # veya "FUNCTION_KEYS" (F13–F17)
DEBOUNCE_MS = 25
STARTUP_RELEASE_MS = 100
POLL_SECONDS = 0.005
TICKS_PERIOD = 1 << 29
TICKS_MASK = TICKS_PERIOD - 1


def elapsed_ms(now, then):
    """supervisor.ticks_ms sayacının kısa süreli taşmasını doğru ele al."""
    return (now - then) & TICKS_MASK


class ButtonKeyboard:
    """Aktif-düşük GPIO okuması dışarıda bool dizisine çevrilir.

    HID nesnesi press/release/release_all yöntemlerini sunar.
    """
    def __init__(self, hid, keycodes, now):
        if not 1 <= len(keycodes) <= 5 or len(set(keycodes)) != len(keycodes):
            raise ValueError("1–5 benzersiz tuş gerekli")
        self.hid = hid
        self.keycodes = tuple(keycodes)
        self.candidate = [False] * len(keycodes)
        self.stable = [False] * len(keycodes)
        self.changed_at = [now] * len(keycodes)
        self.armed = False
        self.released_since = None

    def poll(self, pressed, now):
        if len(pressed) != len(self.keycodes):
            raise ValueError("Beklenmeyen buton sayısı")

        # Açılışta hiçbir fiziksel basış iletilmez; tüm butonlar
        # kesintisiz 100 ms serbest kalınca yeni basışlar kabul edilir.
        if not self.armed:
            if any(pressed):
                self.released_since = None
            elif self.released_since is None:
                self.released_since = now
            elif elapsed_ms(now, self.released_since) >= STARTUP_RELEASE_MS:
                self.armed = True
                self.changed_at = [now] * len(self.keycodes)
            return

        for i, is_pressed in enumerate(pressed):
            if is_pressed != self.candidate[i]:
                self.candidate[i] = is_pressed
                self.changed_at[i] = now
            elif (is_pressed != self.stable[i]
                  and elapsed_ms(now, self.changed_at[i]) >= DEBOUNCE_MS):
                if is_pressed:
                    self.hid.press(self.keycodes[i])
                else:
                    self.hid.release(self.keycodes[i])
                self.stable[i] = is_pressed


def profile_keycodes(keycode_type):
    if PROFILE == "WASD_SPACE":
        return tuple(getattr(keycode_type, key) for key in ("W", "A", "S", "D", "SPACE"))
    if PROFILE == "FUNCTION_KEYS":
        return tuple(getattr(keycode_type, key) for key in ("F13", "F14", "F15", "F16", "F17"))
    raise ValueError("Bilinmeyen PROFILE")


def main():
    import board
    import digitalio
    import supervisor
    import time
    import usb_hid
    from adafruit_hid.keyboard import Keyboard
    from adafruit_hid.keycode import Keycode

    buttons = []
    keyboard = None
    try:
        for number in PIN_NUMBERS:
            pin = digitalio.DigitalInOut(getattr(board, "GP" + str(number)))
            buttons.append(pin)
            pin.switch_to_input(pull=digitalio.Pull.UP)

        keyboard = Keyboard(usb_hid.devices)
        keyboard.release_all()  # sadece boş HID raporu
        controller = ButtonKeyboard(keyboard, profile_keycodes(Keycode), supervisor.ticks_ms())

        while True:
            controller.poll(tuple(not pin.value for pin in buttons), supervisor.ticks_ms())
            time.sleep(POLL_SECONDS)
    finally:
        # Ctrl+C, beklenmeyen hata ve normal sonlandırmada en iyi çaba.
        # USB bağlantısı kesilmişse teslim garantisi yoktur.
        if keyboard is not None:
            try:
                keyboard.release_all()
            except Exception:
                pass
        for pin in buttons:
            try:
                pin.deinit()
            except Exception:
                pass


if __name__ == "__main__":
    main()
