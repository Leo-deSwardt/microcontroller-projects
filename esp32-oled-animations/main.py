"""ESP32-C3 SuperMini + 128x64 SSD1306 OLED animation player.

Press the button on GPIO 2 to cycle through the modes:
  1  two 3D diamonds bouncing around a spinning spiral box
  2  five 3D diamonds bouncing off the walls and each other
  3  one large rotating 3D diamond
  4  a rotating 4D tesseract (hypercube) projected to 2D
  6  a clock with spinning rings
  7  a dino jump game (jump button on GPIO 1)
"""
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from time import sleep, ticks_ms
from display_manager import clear_display, show_display
from modes import setup_mode, update_mode, draw_mode

# --- Display setup ---
i2c = I2C(0, scl=Pin(4), sda=Pin(3), freq=400000)
display = SSD1306_I2C(128, 64, i2c)
WIDTH = 128
HEIGHT = 64

# --- Button setup ---
button = Pin(2, Pin.IN, Pin.PULL_UP)
last_press = 0
MODES = [1, 2, 3, 4, 6, 7]
mode_index = 0
mode = MODES[mode_index]

# --- Initial setup ---
state = setup_mode(mode, WIDTH, HEIGHT)

while True:
    clear_display(display)

    # Button press to change mode (400 ms debounce)
    if not button.value():
        if ticks_ms() - last_press > 400:
            mode_index = (mode_index + 1) % len(MODES)
            mode = MODES[mode_index]
            state = setup_mode(mode, WIDTH, HEIGHT)
            last_press = ticks_ms()

    # Update + draw current mode
    update_mode(mode, state)
    draw_mode(mode, display, state)

    show_display(display)
    sleep(0.01)
