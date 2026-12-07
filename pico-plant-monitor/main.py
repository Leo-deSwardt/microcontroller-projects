"""Raspberry Pi Pico plant monitor.

When the PIR motion sensor sees someone, a 16x2 I2C LCD shows the
temperature (from the Pico's built-in sensor) and the soil moisture
reading for 15 seconds. Otherwise the screen stays blank to save power.

Wiring
  LCD    VCC -> 3.3V, GND -> GND, SDA -> GP0, SCL -> GP1
  PIR    OUT -> GP15
  Soil   AOUT -> GP26 (ADC0)
"""
from machine import Pin, ADC, I2C
from utime import sleep
from pico_i2c_lcd import I2cLcd

I2C_ADDR = 39  # 0x27, the usual address of a PCF8574 LCD backpack
I2C_NUM_ROWS = 2
I2C_NUM_COLS = 16

i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
lcd = I2cLcd(i2c, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)

# --- Pin setup ---
motion = Pin(15, Pin.IN)
soil_sensor = ADC(Pin(26))
temp_sensor = ADC(4)  # built-in temperature sensor


def read_temperature():
    volt = (3.3 / 65535) * temp_sensor.read_u16()
    return round(27 - (volt - 0.706) / 0.001721)


def read_moisture():
    # Raw 16-bit ADC reading. Calibrate dry and wet values for your sensor
    # to turn this into a percentage.
    return soil_sensor.read_u16()


def show(temp, moist):
    lcd.clear()
    lcd.move_to(0, 0)
    lcd.putstr("Temp: " + str(temp) + "C")
    lcd.move_to(0, 1)
    lcd.putstr("Moist: " + str(moist))


def greeting():
    lcd.clear()
    lcd.move_to(0, 0)
    lcd.putstr("Welcome")
    lcd.move_to(0, 1)
    lcd.putstr("Leo de Swardt")
    sleep(1)
    lcd.clear()


greeting()

while True:
    if motion.value() == 1:
        show(read_temperature(), read_moisture())
        sleep(15)
    else:
        lcd.clear()
        sleep(1)
