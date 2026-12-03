import time
import sys
path = '/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx'
sys.path.append(path)

from Adafruit_MCP230xx import Adafruit_MCP230XX

mcp = Adafruit_MCP230XX(address=0x20, num_gpios=16)

relay = 0

mcp.config(relay, 1)

print("Waiting for 5 seconds...")
time.sleep(5)

print("Relay ON")
mcp.output(relay, 1)

time.sleep(5)

print("Relay OFF")
mcp.output(relay, 0)