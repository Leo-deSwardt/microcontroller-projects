"""ESP32 side: sends the state of a push button to the PC 10 times a second.

Pair with pc/button_server.py. If the PC is not reachable the ESP32 waits
in standby and keeps retrying, so either side can be started first.
"""
import network
import socket
import time
from machine import Pin

from wifi_config import SSID, PASSWORD

# --- PC IP & port (the PC running pc/button_server.py) ---
PC_IP = "192.168.1.2"
PORT = 5000

# --- Button on GPIO 13 (pressed = connected to GND) ---
button = Pin(13, Pin.IN, Pin.PULL_UP)

# --- Connect to WiFi ---
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

print("Connecting to WiFi...")
while not wlan.isconnected():
    time.sleep(0.1)
print("Connected! IP:", wlan.ifconfig()[0])

# --- TCP client loop ---
sock = None

while True:
    if sock is None:
        try:
            sock = socket.socket()
            sock.settimeout(2)
            sock.connect((PC_IP, PORT))
            print("Connected to PC!")
        except OSError:
            sock = None
            print("PC not reachable, standby...")
            time.sleep(2)
            continue

    try:
        state = 1 if button.value() == 0 else 0  # 1 = pressed, 0 = not pressed
        sock.send((str(state) + "\n").encode())
        time.sleep(0.1)  # send every 100 ms
    except OSError:
        print("Connection lost, returning to standby...")
        sock.close()
        sock = None
        time.sleep(2)
