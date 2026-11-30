
from machine import Pin, SoftI2C
from neopixel import NeoPixel
from huskylensPythonLibrary import HuskyLensLibrary
import ssd1306
import time

# -------------------------
# 1. NeoPixel 설정
# -------------------------
TIMING = (280, 515, 515, 745)
led = NeoPixel(Pin(16), 10, timing=TIMING)

def green_led():
    for i in range(10):
        led[i] = (0, 255, 0)
    led.write()

def red_led():
    for i in range(10):
        led[i] = (255, 0, 0)
    led.write()

def led_off():
    for i in range(10):
        led[i] = (0, 0, 0)
    led.write()


# -------------------------
# 2. OLED 설정
# -------------------------
i2c_oled = SoftI2C(
    sda=Pin(8),
    scl=Pin(9),
    freq=10000
)

oled = ssd1306.SSD1306_I2C(
    128, 64, i2c_oled, addr=0x3C
)

def show_text(message):
    oled.fill(0)
    oled.text("FACE SYSTEM", 10, 5)
    oled.text("----------------", 0, 20)
    oled.text(message, 25, 40)
    oled.show()


# -------------------------
# 3. HuskyLens 설정
# -------------------------
hl = HuskyLensLibrary("I2C")
hl.face_recognition_mode()

show_text("READY")
led_off()

previous_state = ""

# -------------------------
# 4. 얼굴 인식 반복
# -------------------------
while True:
    try:
        result = hl.command_request_blocks()

        known = (
            isinstance(result, list)
            and any(
                len(block) >= 5 and block[4] > 0
                for block in result
            )
        )

        if known:
            green_led()
            show_text("OPEN")
            print("OPEN")
            previous_state = "open"

        else:
            red_led()
            show_text("CLOSE")
            print("CLOSE")
            previous_state = "close"

        time.sleep(0.1)

    except Exception as e:
        print("ERROR:", e)
        red_led()
        show_text("ERROR")
        time.sleep(0.5)

