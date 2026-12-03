import sys

sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')

from Adafruit_MCP230xx import Adafruit_MCP230XX

import time

mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)

mcp.config(10, mcp.INPUT)
mcp.pullup(10, 1)

mcp.config(11, mcp.OUTPUT)

while (True):
    print "Pin 10 = %d" % (mcp.input(10))

    pin10=mcp.input(10)

    time.sleep(2)

    if (pin10==0):
        mcp.output(11,1)

    else:
        mcp.output(11,0)