"""PC side: type messages and send them to the ESP32 (esp32/echo_server.py).
Reconnects on its own if the ESP32 goes offline."""
import socket
import time

ESP_IP = "192.168.1.5"  # the IP the ESP32 prints when it connects
PORT = 5000

sock = None

while True:
    # ----- Try connecting -----
    if sock is None:
        try:
            sock = socket.socket()
            sock.settimeout(2)
            sock.connect((ESP_IP, PORT))
            print("Connected to ESP32!")
        except OSError:
            sock = None
            print("ESP offline... standby...")
            time.sleep(2)
            continue

    # ----- Connected mode -----
    try:
        msg = input("Send (or blank to skip): ")
        if msg.strip() == "":
            continue

        sock.send((msg + "\n").encode())
        reply = sock.recv(1024).decode().strip()
        print("Reply:", reply)

    except OSError:
        print("Lost connection, returning to standby...")
        sock = None
        time.sleep(2)
