import bluetooth

bd_addr = "B8:27:EB:D3:80:2E"

port = 1

sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)

sock.connect((bd_addr, port))

print "Connected to Bluetooth Server"

while True:
    msg = raw_input("Enter ON or OFF (EXIT to quit): ")

    if msg.upper() == "EXIT":
        break

    sock.send(msg.upper())

sock.close()