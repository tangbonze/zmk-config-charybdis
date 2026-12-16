# Charybdis 4×6 with ZMK Vial

[简体中文](README.md) · [Firmware builds](https://github.com/tangbonze/zmk-config-charybdis/actions?query=branch%3Azmk-vial)

This branch follows the [Keyball61 zmk-vial branch](https://github.com/tangbonze/zmk-config-Keyball61/tree/zmk-vial) and uses upstream ZMK `v0.3`, [zmk-vial](https://github.com/tangbonze/zmk-vial), and the [PMW3610 driver](https://github.com/tangbonze/zmk-pmw3610-driver). It uses the existing 56-key layout, right-hand central, keymap, and PMW3610 wiring. Both halves enter deep sleep after 15 minutes of inactivity.

## Flash and connect

Flash `charybdis_right` to the right half and `charybdis_left` to the left. Use firmware from this branch on both halves when migrating. The `settings_reset` build clears Bluetooth pairings and saved settings.

- **USB** · Plug a data cable into the right half and open stock Vial Desktop or Vial Web in a WebHID-capable browser.
- **Bluetooth** · Pair the keyboard with your computer and select it in [Vial+ Desktop](https://github.com/tangbonze/vial-gui/releases/latest) or [Vial+ Web](https://tangbonze.github.io/vial-web/) on a browser with Web Bluetooth.
- **Matrix tester** · Click Unlock and hold the two leftmost physical keys on the top row of the left half.

## Trackball

The PMW3610 uses a hardware baseline of 800 CPI. The Vial **Layout** page controls pointer scale, scroll speed, axis inversion and swapping, and the layers used for Auto-Mouse, Scroll, and Snipe. The default layer indices are Mouse 3, Scroll 4, and Snipe 5. Snipe defaults to 50%.

Use the `TB_*` keycodes in **Keymap → User** to assign scroll, Snipe, and CPI actions. USB and Bluetooth read the same settings stored on the keyboard.

After changing the switch positions or physical layout, regenerate Vial's definition with:

```sh
python3 tools/generate-vial-layout.py /path/to/zmk-vial
```

The original DYA firmware is available on [main](https://github.com/tangbonze/zmk-config-charybdis/tree/main).
