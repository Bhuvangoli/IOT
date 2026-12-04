import bluetooth
import time
import sys
path = '/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx'
sys.path.append(path)

from Adafruit_MCP230xx import Adafruit_MCP230XX

mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)

LED_PIN = 0
BUZZER_PIN = 11

mcp.config(LED_PIN, mcp.OUTPUT)
mcp.config(BUZZER_PIN, mcp.OUTPUT)

mcp.output(LED_PIN, 0)
mcp.output(BUZZER_PIN, 0)

server_sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)

port = 1

server_sock.bind(("", port))
server_sock.listen(1)

print "Waiting for client..."

client_sock, address = server_sock.accept()

print "Connected to", address

while True:
    data = client_sock.recv(1024)

    if not data:
        break

    msg = data.strip().upper()

    if msg == "ON":
        mcp.output(BUZZER_PIN, 1)
        mcp.output(LED_PIN, 1)
        print "LED and Buzzer ON"

        time.sleep(0.5)

        mcp.output(LED_PIN, 0)
        print "LED OFF, Buzzer ON"

        time.sleep(0.5)

    elif msg == "OFF":
        mcp.output(LED_PIN, 0)
        mcp.output(BUZZER_PIN, 0)
        print "LED and Buzzer OFF"

    else:
        print "Invalid command"

mcp.output(LED_PIN, 0)
mcp.output(BUZZER_PIN, 0)

client_sock.close()
server_sock.close()