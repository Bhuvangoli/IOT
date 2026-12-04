import time
import Rpi.GPIO as GPIO
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(36, GPIO.OUT)
while True:
    GPIO.output(36, 1)
    time.sleep(2)
    GPIO.output(36, 0)
    time.sleep(2)