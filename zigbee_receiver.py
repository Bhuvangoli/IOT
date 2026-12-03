import time
import serial

'''
s=serial.Serial( port='/dev/ttyUSB0',
                 baudrate=9600,
                 parity=serial.PARITY_NONE,
                 stopbits=serial.STOPBITS_ONE,
                 bytesize=serial.EIGHTBITS,
                 timeout=1 )
'''

s=serial.Serial( port='COM4',
                 baudrate=9600,
                 timeout=1 )

while True:
    msg=s.readline().strip()
    print("MSG",msg.decode())
    time.sleep(1)

    # Run the coordinator first, followed by the end device. Change COM4 according to your computer's serial port.