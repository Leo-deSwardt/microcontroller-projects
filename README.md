# Microcontroller Projects

Embedded projects on the **ESP32**, **Raspberry Pi Pico** and **Arduino**, written in MicroPython and Arduino C++. They cover displays, sensors, offline voice control, Wi-Fi communication with a PC and real-time graphics on a tiny screen.

## Projects

### ESP32 OLED animations
`esp32-oled-animations/` · ESP32-C3 SuperMini, 128x64 SSD1306 OLED, 2 buttons

A small graphics engine that runs real-time 3D on a microcontroller. A button cycles through six modes:

- 3D diamonds bouncing around a spinning spiral box
- several diamonds that bounce off the walls and **collide with each other**
- one large rotating 3D diamond
- a **4D tesseract** rotated in 4D and projected down to 2D
- a clock with counter-rotating rings
- a **dino jump game** with gravity, collision detection and rising speed

Each mode lives in its own file with `setup`, `update` and `draw` steps, so a new mode can be added without touching the others. The 3D shapes use rotation matrices and perspective projection written from scratch.

Wiring: OLED SDA to GPIO 3 and SCL to GPIO 4, mode button to GPIO 2, jump button to GPIO 1 (buttons to GND).

### ESP32 voice control
`esp32-voice-control/` · ESP32, DFRobot DF2301Q voice module, 7-segment display, relay

Offline voice commands with no internet. The DF2301Q module recognises the speech and the ESP32 reads the command ID over I2C. Say a command to count down or up on a 7-segment display, or to turn a light on and off. The digits are stored as a segment table so each number is one line of data.

Wiring: DF2301Q SDA to GPIO 21 and SCL to GPIO 22. Segments a to g on GPIO 2, 15, 16, 17, 5, 0 and 4. Light or relay on GPIO 23.

### ESP32 Wi-Fi link
`esp32-wifi-link/` · ESP32 and a PC on the same network

Two-way TCP communication between a microcontroller and a computer.

- `esp32/button_client.py` with `pc/button_server.py`: the ESP32 streams a button state to the PC 10 times a second.
- `esp32/echo_server.py` with `pc/send_messages.py`: the PC sends messages and the ESP32 replies with an acknowledgement.

Both sides survive disconnects. They drop into standby and reconnect on their own, so either side can be started first. Copy `esp32/wifi_config_example.py` to `wifi_config.py` on the ESP32 and add your network details.

### Pico plant monitor
`pico-plant-monitor/` · Raspberry Pi Pico, 16x2 I2C LCD, PIR motion sensor, soil moisture sensor

When someone walks past, the LCD wakes up and shows the temperature and soil moisture for 15 seconds, then turns off again. Wiring is listed at the top of `main.py`.

### Arduino sketches
`arduino/` · Arduino Uno

- `rfid_gate`: an RFID access gate with an MFRC522 reader. A known card plus the right button opens the gate. Anything else flashes the red LED.
- `keypad_game`: a number guessing game on a 4x4 keypad and 16x2 LCD.

## Libraries to copy onto the boards

These drivers are written by other people, so they are not included here:

- **SSD1306 OLED** (`ssd1306.py`): `mpremote mip install ssd1306`, from [micropython-lib](https://github.com/micropython/micropython-lib)
- **DF2301Q voice module** (`DFRobot_DF2301Q_I2C.py`): from [micropython-i2c-df2301q](https://github.com/lupin3000/micropython-i2c-df2301q)
- **I2C LCD** (`lcd_api.py` and `pico_i2c_lcd.py`): from [RPI-PICO-I2C-LCD](https://github.com/T-622/RPI-PICO-I2C-LCD)
- **Arduino**: install `MFRC522` and `Keypad` from the Arduino Library Manager

## Running a MicroPython project

1. Flash MicroPython onto the board.
2. Copy the project's `.py` files and its libraries onto the board with Thonny or `mpremote`.
3. Reset the board. The file named `main.py` runs on start-up.

## Built with

MicroPython, Arduino C++, I2C, SPI, ADC, GPIO, TCP sockets and Wi-Fi.

## Author

**Leo de Swardt** · Robotics and AI graduate · [GitHub](https://github.com/Leo-deSwardt) · [LinkedIn](https://www.linkedin.com/in/leo-de-swardt-14a83b422)
