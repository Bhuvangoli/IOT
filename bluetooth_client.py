import bluetooth

bd_addr="B8:27:EB:D3:80:2E"

port=1

sock=bluetooth.BluetoothSocket(bluetooth.RFCOMM)

sock.connect((bd_addr,port))

for i in range(5):
    text=raw_input('Enter a message:')

    sock.send(text)

sock.close()