import serial

zigbee = serial.Serial('/dev/serial0', 9600, timeout=1)

print("ZigBee Receiver Started")

while True:
    if zigbee.in_waiting > 0:
        message = zigbee.readline().decode().strip()

        if message:
            print("Message Received:", message)