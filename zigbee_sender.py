import serial
import time

zigbee = serial.Serial('/dev/serial0', 9600, timeout=1)

print("ZigBee Sender Started")

while True:
    message = "Hello from Raspberry Pi!"
    zigbee.write((message + "\n").encode())

    print("Message Sent:", message)

    time.sleep(3)