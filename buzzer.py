import sys
import time

pathstr = "/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx"

sys.path.append(pathstr)

from Adafruit_MCP230xx import Adafruit_MCP230xx

mcp = Adafruit_MCP230xx(busnum=1, address=0x20, num_gpios=16)

mcp.config(12, mcp.OUTPUT) 

while True:
    mcp.output(12, 1)
    time.sleep(1)

    mcp.output(12, 0)
    time.sleep(1)