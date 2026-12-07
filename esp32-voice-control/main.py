"""Voice-controlled ESP32 with the DFRobot DF2301Q offline voice module.

Speech is recognised on the module itself, with no internet. The ESP32
reads the command ID over I2C and:
  - counts down from 9 to 0 on a 7-segment display
  - counts up from 1 to 0 on the display
  - switches a light on or off on GPIO 23 (for example through a relay)
"""
from machine import Pin
from micropython import const
from utime import sleep

from DFRobot_DF2301Q_I2C import DFRobot_DF2301Q_I2C

SDA_PIN = const(21)
SCL_PIN = const(22)
SLEEP_SECONDS = const(1)

# Command IDs from the DF2301Q command word list
CMD_COUNT_DOWN = 5
CMD_COUNT_UP = 6
CMD_LIGHTS_ON = 103
CMD_LIGHTS_OFF = 104

# 7-segment display: segment letter -> GPIO pin
SEGMENTS = {
    "a": Pin(2, Pin.OUT), "b": Pin(15, Pin.OUT), "c": Pin(16, Pin.OUT),
    "d": Pin(17, Pin.OUT), "e": Pin(5, Pin.OUT), "f": Pin(0, Pin.OUT),
    "g": Pin(4, Pin.OUT),
}

# Segments to light for each digit
DIGITS = {
    0: "abcdef", 1: "bc", 2: "abdeg", 3: "abcdg", 4: "bcfg",
    5: "acdfg", 6: "acdefg", 7: "abc", 8: "abcdefg", 9: "abcdfg",
}

lights = Pin(23, Pin.OUT)


def clear_display():
    for segment in SEGMENTS.values():
        segment.value(0)


def show_digit(n):
    clear_display()
    for letter in DIGITS[n]:
        SEGMENTS[letter].value(1)


def count(numbers):
    for n in numbers:
        show_digit(n)
        sleep(0.75)
        clear_display()
        sleep(0.25)


def setup(sensor):
    sensor.set_volume(10)
    sensor.set_mute_mode(0)
    sensor.set_wake_time(20)


def get_cmd_id(sensor):
    """Return the last recognised command ID, or None if there is none."""
    command_id = sensor.get_cmdid()
    if command_id != 0:
        return int(command_id)
    return None


if __name__ == "__main__":
    voice_sensor = DFRobot_DF2301Q_I2C(sda=SDA_PIN, scl=SCL_PIN)
    setup(voice_sensor)
    print("Speak your commands:")

    while True:
        cmd_id = get_cmd_id(voice_sensor)
        if cmd_id is not None:
            print("COMMAND ID:", cmd_id)

        if cmd_id == CMD_COUNT_DOWN:
            print("Counting down!")
            count(range(9, -1, -1))
        elif cmd_id == CMD_COUNT_UP:
            print("Counting up!")
            count(list(range(1, 10)) + [0])
        elif cmd_id == CMD_LIGHTS_ON:
            print("Lights are now on!")
            lights.value(1)
        elif cmd_id == CMD_LIGHTS_OFF:
            print("Lights are now off!")
            lights.value(0)

        sleep(SLEEP_SECONDS)
