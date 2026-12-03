"""Generates the ESPHome configs for the other ESP32 chips from esphome/duplo-remote-devkitc6.yaml.

The train logic lives in duplo-remote-devkitc6.yaml; only header comments, chip, pins and throttle defaults differ.
After changing the logic there, run:  python esphome/tools/generate_variants.py
"""
import re, sys
import os
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
base = open(f"{ROOT}/esphome/duplo-remote-devkitc6.yaml").read()
body = base[base.index("substitutions:"):]

ROLES = [("pot", "potentiometer wiper (ADC1)"), ("horn", "button horn   (yellow)"), ("light", "button light  (white)"),
         ("water", "button water  (blue)"), ("stop", "button stop   (red)"),
         ("x1", "extra button 1 (Home Assistant only)"), ("x2", "extra button 2 (Home Assistant only)")]
OLD = {"pot": 0, "horn": 1, "light": 2, "water": 21, "stop": 22, "x1": 23, "x2": 19}

def rv_block(rv, umax, rng):
    if rv is None:
        return f"""# Throttle potentiometer (10 kOhm): ADC range of this chip at 12 dB is {rng}, so the pot goes straight to 3V3:
#   3V3 ---------------- pot outer leg
#   GPIO (see above) --- pot wiper (middle leg)
#   GND ---------------- pot other outer leg
"""
    if rng.startswith("not verified"):
        why = f"""# Throttle potentiometer (10 kOhm) - SERIES RESISTOR RECOMMENDED (precaution):
#   The usable ADC range of this chip at 12 dB is {rng}. A small resistor Rv between 3V3 and the pot keeps
#   the voltage below the end of the range (costs only ~10 % resolution):
"""
    else:
        why = f"""# Throttle potentiometer (10 kOhm) - SERIES RESISTOR REQUIRED:
#   The ADC of this chip only measures {rng} at 12 dB. With the pot directly on 3V3 the upper part of the
#   lever travel would read "full" (saturation). Put a resistor Rv between 3V3 and the pot:
"""
    return why + f"""#
#   3V3 ---[ Rv = {rv} ]--- pot outer leg
#   GPIO (see above) ------- pot wiper (middle leg)
#   GND -------------------- pot other outer leg
#
#   U_max = 3.3 V * 10k / (10k + Rv) = approx. {umax} V. Other pot values: Rv = R_pot * {round(3.3/float(umax)-1, 2)} (next E12 value).
#   Then calibrate throttle_min / throttle_max with the "Throttle voltage" sensor (lever at both end stops).
"""

V = [
 dict(file="esp32", title="ESP32 (classic) - NodeMCU-32S, ESP32 DevKit V1 (30 or 38 pins), WROOM-32/-32E/-32D boards",
      variant="esp32", board="esp32dev", flash="4MB",
      pins=dict(pot=34, horn=32, light=33, water=25, stop=26, x1=27, x2=13),
      rv="3.9 kOhm", umax="2.37", rng="approx. 0.15 - 2.45 V", tmin="0.15", tmax="2.30",
      notes="""# 30-pin DevKit V1: all seven pins and a GND pin sit on ONE header row (D34 ... D13, GND); 3V3 is on the other row.
# 38-pin NodeMCU-32S: same GPIO numbers, labels without 'D'.
# Do not use: 0, 2, 5, 12, 15 (strapping pins), 6-11 (internal flash), 1/3 (TX0/RX0, USB-UART),
#             34-39 for buttons (input only, NO internal pull-up - fine for the pot), ADC2 pins (0, 2, 4, 12-15, 25-27)
#             for the pot (ADC2 does not work while Wi-Fi is on).
# RAM: Wi-Fi + Bluetooth + API work on the classic ESP32 (it is a common Bluetooth proxy), but with less headroom
# than the newer chips. Logs/flashing: the board's micro-USB/USB-C port (USB-UART bridge CP2102/CH340)."""),
 dict(file="esp32c3", title="ESP32-C3 - ESP32-C3-DevKitM-1, ESP32-C3 Super Mini, Seeed XIAO ESP32C3 (see note)",
      variant="esp32c3", board="esp32-c3-devkitm-1", flash="4MB",
      pins=dict(pot=3, horn=4, light=5, water=6, stop=7, x1=10, x2=1),
      rv="3.9 kOhm", umax="2.37", rng="approx. 0 - 2.5 V", tmin="0.10", tmax="2.30",
      notes="""# Seeed XIAO ESP32C3: GPIO1 is not broken out -> use GPIO21 (pin D6) for extra button 2. XIAO labels:
#   D1=GPIO3 (pot), D2=GPIO4, D3=GPIO5, D4=GPIO6, D5=GPIO7, D10=GPIO10, D6=GPIO21. The XIAO C3 has NO on-board
#   antenna - the supplied U.FL antenna must be connected.
# Do not use: 2, 8, 9 (strapping pins), 11-17 (flash), 18/19 (USB). 20/21 are RX/TX of UART0 (fine on boards with
#   native USB like the Super Mini / XIAO; on the DevKitM-1 they go to the USB-UART bridge).
# Logs: ESPHome logs via native USB (USB_SERIAL_JTAG). On the DevKitM-1 (USB-UART bridge) add
#   logger: {hardware_uart: UART0} to see the logs on its USB port.
# Cheap "Super Mini" boards sometimes have a weak antenna - fine for the train, check Wi-Fi range."""),
 dict(file="esp32s3", title="ESP32-S3 - ESP32-S3-DevKitC-1 (N8/N16/N8R8...) and clones, Seeed XIAO ESP32S3 (see note)",
      variant="esp32s3", board="esp32-s3-devkitc-1", flash=None,
      pins=dict(pot=8, horn=4, light=5, water=6, stop=7, x1=15, x2=16),
      rv="1 kOhm", umax="3.0", rng="approx. 0 - 3.1 V", tmin="0.10", tmax="2.95",
      notes="""# DevKitC-1: all seven pins and 3V3/GND are on the same header row (3V3, RST, 4, 5, 6, 7, 15, 16, 17, 18, 8, ...).
# Seeed XIAO ESP32S3: D9=GPIO8 (pot), D3=GPIO4, D4=GPIO5, D5=GPIO6, D8=GPIO7; GPIO15/16 are not broken out ->
#   use GPIO1 (D0) and GPIO2 (D1) for the extra buttons.
# Do not use: 0, 3, 45, 46 (strapping pins), 19/20 (USB), 26-32 (flash/PSRAM), 33-37 on boards with octal PSRAM
#   (N8R8, N16R8), 43/44 (UART0), 48 resp. 38 (RGB LED on DevKitC-1 v1.0 / v1.1).
# Flash size: set esp32: flash_size: to your module (8MB for N8, 16MB for N16) - 4 MB (ESPHome default) works for all.
# Logs/flashing: the "USB" port (native) or the "COM/UART" port (then logger: {hardware_uart: UART0})."""),
 dict(file="esp32c5", title="ESP32-C5 - ESP32-C5-DevKitC-1 and other ESP32-C5 boards (dual-band Wi-Fi 6, BLE 5)",
      variant="esp32c5", board="esp32-c5-devkitc-1", flash="4MB", experimental=True,
      pins=dict(pot=6, horn=3, light=4, water=5, stop=8, x1=9, x2=10),
      rv="1 kOhm", umax="3.0", rng="not verified for the C5 (Espressif: up to approx. 3 V)", tmin="0.10", tmax="2.95",
      notes="""# EXPERIMENTAL: pin choice based on the ESP32-C5 datasheet / ESPHome pin checks, not tested on real hardware.
#   Compare with the pinout of YOUR board. The series resistor is a precaution (costs ~10 % of the range).
# Do not use: 2, 7, 27, 28 (strapping pins), 13/14 (USB), 16-22 (flash), 11/12 (UART0 TX/RX), 27 (RGB LED on DevKitC-1)."""),
 dict(file="esp32c61", title="ESP32-C61 - ESP32-C61-DevKitC-1 and other ESP32-C61 boards (Wi-Fi 6, BLE 5)",
      variant="esp32c61", board="esp32-c61-devkitc1", flash="4MB", experimental=True,
      pins=dict(pot=1, horn=3, light=4, water=5, stop=6, x1=7, x2=2),
      rv="1 kOhm", umax="3.0", rng="not verified for the C61", tmin="0.10", tmax="2.95",
      notes="""# EXPERIMENTAL: pin choice based on the ESP32-C61 datasheet / ESPHome pin checks, not tested on real hardware.
#   Compare with the pinout of YOUR board. ADC only on GPIO1, 3, 4, 5. The series resistor is a precaution.
# Do not use: 8, 9 (strapping pins), 12/13 (USB), 14-17 and 19-21 (flash)."""),
 dict(file="esp32c2", title="ESP32-C2 (ESP8684) - ESP8684-DevKitM-1 and other ESP32-C2 boards",
      variant="esp32c2", board="esp32-c2-devkitm-1", flash="2MB", experimental=True,
      pins=dict(pot=0, horn=1, light=2, water=3, stop=4, x1=5, x2=6),
      rv="3.9 kOhm", umax="2.37", rng="approx. 0 - 2.5 V (like the C3)", tmin="0.10", tmax="2.30",
      notes="""# EXPERIMENTAL / NOT RECOMMENDED: the C2 has only 272 KB RAM. Wi-Fi + Bluetooth + Home Assistant API is very tight;
#   the config compiles, but run-time stability is not tested. No OTA headroom on 2 MB flash variants -> check the
#   flash size of your module (ESP8684H2 = 2 MB, ESP8684H4 = 4 MB) and set flash_size accordingly.
# Do not use: 8, 9 (strapping pins), 11-17 (flash), 19/20 (UART0 RX/TX, USB-UART bridge on most boards)."""),
 dict(file="esp32h2", title="ESP32-H2 - ESP32-H2-DevKitM-1 and other ESP32-H2 boards  *** NO WI-FI ***",
      variant="esp32h2", board="esp32-h2-devkitm-1", flash="4MB", nowifi=True,
      pins=dict(pot=1, horn=2, light=3, water=4, stop=5, x1=10, x2=11),
      rv="1 kOhm", umax="3.0", rng="not verified for the H2 (Espressif: up to approx. 3 V)", tmin="0.10", tmax="2.95",
      notes="""# The ESP32-H2 has Bluetooth LE but NO Wi-Fi: the remote controls the train stand-alone, there is NO Home Assistant
#   connection and no OTA - updates only via USB. The extra buttons have no function (kept for the wiring).
# Do not use: 8, 9, 25 (strapping pins), 26/27 (USB), 6, 7, 15-21 (flash on some H2 variants), 8 (RGB LED on DevKitM-1)."""),
]

def header(v):
    p = v["pins"]
    lines = "\n".join(f"#   GPIO{p[k]:<3} -> {desc}" for k, desc in ROLES)
    exp = "# *** EXPERIMENTAL - see notes below ***\n" if v.get("experimental") else ""
    return f"""# ESPHome remote control for the LEGO(R) DUPLO(R) train (Powered Up / "Train Base" hub)
# Hardware: {v['title']}
#           6 tactile switches (12x12 mm), 10k potentiometer (throttle lever)
{exp}# Variant of duplo-remote.yaml (XIAO ESP32-C6): same functions, only chip, pins (and the throttle resistor) differ.
# Overview of all variants: docs/boards.md
#
# Wiring (every switch between its GPIO and GND, internal pull-ups are used):
{lines}
#   3V3 / GND        -> potentiometer outer legs (NEVER 5 V on the pot!)
#
{rv_block(v['rv'], v['umax'], v['rng'])}#
{v['notes']}
#
# First start: leave train_mac as is, flash, open the logs and switch the train on.
# The log prints ">>> LEGO hub found ... MAC xx:xx:..." - put that MAC below and flash again.
# Then read "Throttle voltage" at both end stops of the lever and set throttle_min / throttle_max.

"""

for v in V:
    b = body
    # pins (unique replacements; do x2 first to avoid GPIO1/GPIO19 overlap issues)
    for role, old in OLD.items():
        if role == "pot":
            b, n = re.subn(r"pin: GPIO0\n", f"pin: GPIO{v['pins']['pot']}\n", b); assert n == 1
        else:
            b, n = re.subn(rf"number: GPIO{old},", f"number: @@{v['pins'][role]},", b); assert n == 1, role
    b = b.replace("number: @@", "number: GPIO")
    b = b.replace('throttle_min: "0.10"  ', f'throttle_min: "{v["tmin"]}"  ').replace('throttle_max: "3.20"', f'throttle_max: "{v["tmax"]}"')
    esp = f"""esp32:
  board: {v['board']}
  variant: {v['variant']}
""" + (f"  flash_size: {v['flash']}\n" if v['flash'] else "  # flash_size: 8MB          # set to your module, 4 MB default works for all\n") + """  framework:
    type: esp-idf
"""
    b = re.sub(r"esp32:\n  board: .*?\n    type: esp-idf\n", esp, b, flags=re.S)
    if v.get("nowifi"):
        b = re.sub(r"api:\n.*?\ncaptive_portal:\n\n", "", b, flags=re.S) if "captive_portal" in b else \
            re.sub(r"api:\n.*?reboot_timeout: 0s        # \.\.\.and without Wi-Fi\n\n",
                   "# No api, ota and Wi-Fi blocks here: the ESP32-H2 has no Wi-Fi.\n\n", b, flags=re.S)
        assert not re.search(r"^(api|wifi|ota):", b, re.M)
        b = b.replace("# ---------------- Home Assistant ----------------",
                      "# ---------------- Template entities (no Home Assistant on the H2, kept for identical behaviour) ----------------")
    open(f"{ROOT}/esphome/duplo-remote-{v['file']}.yaml", "w").write(header(v) + b)
    print("wrote", v["file"])
