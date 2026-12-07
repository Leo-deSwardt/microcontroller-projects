"""ESP32 side: a small TCP server on port 5000.

Every message from the PC is printed and sent back as "ACK:<message>".
Pressing the button on GPIO 13 also sends a message to the PC.
Pair with pc/send_messages.py.
"""
import network
import socket
import time
from machine import Pin

from wifi_config import SSID, PASSWORD

button = Pin(13, Pin.IN, Pin.PULL_UP)

# --- WiFi ---
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)
while not wlan.isconnected():
    time.sleep(0.1)
print("Connected! IP:", wlan.ifconfig()[0])

# --- TCP Server ---
server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("", 5000))
server.listen(1)
server.settimeout(1)  # prevents blocking forever

print("Server ready")

while True:
    try:
        conn, addr = server.accept()
        print("Client connected:", addr)
        conn.settimeout(1)

        while True:
            try:
                if button.value() == 0:
                    conn.send("button has been pressed\n".encode())
                data = conn.recv(1024)
                if not data:
                    break
                print("Received:", data.decode())
                conn.send(("ACK:" + data.decode() + "\n").encode())
            except OSError:
                time.sleep(0.05)  # timeout: no data yet, keep looping
    except OSError:
        time.sleep(0.05)  # no client yet, standby
    except Exception as e:
        print("Server error:", e)
