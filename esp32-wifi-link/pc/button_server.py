"""PC side: waits for the ESP32 (esp32/button_client.py) and prints the
button state it sends."""
import socket

PORT = 5000
HOST = ""  # listen on all interfaces

server = socket.socket()
server.bind((HOST, PORT))
server.listen(1)
print("Waiting for ESP32...")

conn, addr = server.accept()
print("ESP32 connected from:", addr)

try:
    while True:
        data = conn.recv(1024)
        if not data:
            break
        state = data.decode().strip()
        print(f"Button state: {state}")
except Exception as e:
    print("Connection error:", e)
finally:
    conn.close()
    print("ESP32 disconnected")
