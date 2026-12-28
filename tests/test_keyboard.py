"""CPython benzetimi; gerçek USB cihazı veya kart kullanmaz."""
from pathlib import Path
import importlib.util
import sys
import types
import unittest
from unittest.mock import patch

PATH = Path(__file__).resolve().parents[1] / "code.py"
SPEC = importlib.util.spec_from_file_location("pico_keyboard_example", PATH)
app = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(app)


class FakeHID:
    def __init__(self):
        self.events = []
        self.held = set()

    def press(self, key):
        self.events.append(("press", key))
        self.held.add(key)

    def release(self, key):
        self.events.append(("release", key))
        self.held.discard(key)

    def release_all(self):
        self.events.append(("release_all", None))
        self.held.clear()


KEYS = (26, 4, 22, 7, 44)
OFF = (False,) * 5
ONE = (True, False, False, False, False)
TWO = (True, True, False, False, False)


class ButtonTests(unittest.TestCase):
    def setUp(self):
        self.hid = FakeHID()
        self.controller = app.ButtonKeyboard(self.hid, KEYS, 0)

    def arm(self, start=0):
        self.controller.poll(OFF, start)
        self.controller.poll(OFF, start + 100)
        self.assertTrue(self.controller.armed)

    def test_start_held_blocks_all(self):
        self.controller.poll(ONE, 0)
        self.controller.poll(ONE, 500)
        self.controller.poll(OFF, 510)
        self.controller.poll(ONE, 550)
        self.controller.poll(OFF, 560)
        self.controller.poll(OFF, 659)
        self.assertFalse(self.controller.armed)
        self.controller.poll(OFF, 660)
        self.assertTrue(self.controller.armed)
        self.assertEqual(self.hid.events, [])

    def test_debounce_and_hold_never_repress(self):
        self.arm()
        for pressed, t in ((ONE, 110), (OFF, 114), (ONE, 119), (ONE, 143)):
            self.controller.poll(pressed, t)
        self.assertEqual(self.hid.events, [])
        self.controller.poll(ONE, 144)
        self.controller.poll(ONE, 4000)
        self.assertEqual(self.hid.events, [("press", KEYS[0])])
        self.controller.poll(OFF, 4010)
        self.controller.poll(ONE, 4015)
        self.controller.poll(OFF, 4020)
        self.controller.poll(OFF, 4045)
        self.assertEqual(self.hid.events, [("press", KEYS[0]), ("release", KEYS[0])])
        self.assertFalse(self.hid.held)

    def test_two_real_buttons_independent_release(self):
        self.arm()
        self.controller.poll(TWO, 110)
        self.controller.poll(TWO, 135)
        self.assertEqual(self.hid.held, {KEYS[0], KEYS[1]})
        self.controller.poll(ONE, 140)
        self.controller.poll(ONE, 165)
        self.assertEqual(self.hid.held, {KEYS[0]})
        self.controller.poll(OFF, 170)
        self.controller.poll(OFF, 195)
        self.assertFalse(self.hid.held)

    def test_wraparound(self):
        period = app.TICKS_PERIOD
        self.arm(period - 200)
        self.controller.poll(ONE, period - 10)
        self.controller.poll(ONE, 14)
        self.assertFalse(self.hid.held)
        self.controller.poll(ONE, 15)
        self.assertEqual(self.hid.held, {KEYS[0]})

    def test_mapping_constraints(self):
        with self.assertRaises(ValueError):
            app.ButtonKeyboard(self.hid, (1, 1), 0)
        with self.assertRaises(ValueError):
            app.ButtonKeyboard(self.hid, (), 0)
        with self.assertRaises(ValueError):
            self.controller.poll((True,), 0)

    def test_profiles_are_single_key_mappings(self):
        keycode = types.SimpleNamespace(W=26, A=4, S=22, D=7, SPACE=44,
                                        F13=104, F14=105, F15=106, F16=107, F17=108)
        with patch.object(app, "PROFILE", "WASD_SPACE"):
            self.assertEqual(app.profile_keycodes(keycode), KEYS)
        with patch.object(app, "PROFILE", "FUNCTION_KEYS"):
            self.assertEqual(app.profile_keycodes(keycode), (104, 105, 106, 107, 108))
        with patch.object(app, "PROFILE", "invalid"):
            with self.assertRaises(ValueError):
                app.profile_keycodes(keycode)

    def test_main_releases_on_interrupt_and_deinitializes(self):
        # main() gerçek giriş noktasını sahte board/Pico USB modülleriyle çağır.
        times = iter((0, 0, 100, 110, 135))
        reads = iter((OFF, OFF, ONE, ONE))
        samples = [OFF]
        pins = []

        class Pin:
            def __init__(self, pin):
                self.index = pin - 2
                self.closed = False
                pins.append(self)

            def switch_to_input(self, pull):
                if pull != "UP":
                    raise AssertionError("pull-up gerekli")

            @property
            def value(self):
                if self.index == 0:
                    samples[0] = next(reads)
                return not samples[0][self.index]

            def deinit(self):
                self.closed = True

        sleeps = [0]
        def sleep(_):
            sleeps[0] += 1
            if sleeps[0] == 4:
                raise KeyboardInterrupt

        fake = {
            "board": types.SimpleNamespace(**{"GP%d" % i: i for i in range(2, 7)}),
            "digitalio": types.SimpleNamespace(DigitalInOut=Pin, Pull=types.SimpleNamespace(UP="UP")),
            "supervisor": types.SimpleNamespace(ticks_ms=lambda: next(times)),
            "time": types.SimpleNamespace(sleep=sleep),
            "usb_hid": types.SimpleNamespace(devices=()),
            "adafruit_hid": types.ModuleType("adafruit_hid"),
            "adafruit_hid.keyboard": types.SimpleNamespace(Keyboard=lambda _: self.hid),
            "adafruit_hid.keycode": types.SimpleNamespace(
                Keycode=types.SimpleNamespace(W=26, A=4, S=22, D=7, SPACE=44))
        }
        with patch.dict(sys.modules, fake), patch.object(app, "PROFILE", "WASD_SPACE"):
            with self.assertRaises(KeyboardInterrupt):
                app.main()
        self.assertEqual(self.hid.events, [("release_all", None), ("press", KEYS[0]),
                                          ("release_all", None)])
        self.assertFalse(self.hid.held)
        self.assertEqual(len(pins), 5)
        self.assertTrue(all(p.closed for p in pins))


if __name__ == "__main__":
    unittest.main(verbosity=2)
