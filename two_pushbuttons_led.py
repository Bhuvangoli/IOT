import sys

sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')

from Adafruit_MCP230xx import Adafruit_MCP230XX

import time

mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)

mcp.config(9, mcp.INPUT)
mcp.pullup(9, 1)

mcp.config(10, mcp.INPUT)
mcp.pullup(10, 1)

mcp.config(0, mcp.OUTPUT)
mcp.config(1, mcp.OUTPUT)
mcp.config(2, mcp.OUTPUT)
mcp.config(3, mcp.OUTPUT)
mcp.config(4, mcp.OUTPUT)
mcp.config(5, mcp.OUTPUT)
mcp.config(6, mcp.OUTPUT)
mcp.config(7, mcp.OUTPUT)
mcp.config(8, mcp.OUTPUT)

while (True):
    print "Pin 9 = %d" % (mcp.input(9))
    print "Pin 10 = %d" % (mcp.input(10))

    pin9=mcp.input(9)
    pin10=mcp.input(10)

    #time.sleep(2)

    if (pin9==0):
        mcp.output(0,1)

    elif (pin10==0):
        mcp.output(4,1)

    else:
        mcp.output(0,0)
        mcp.output(4,0)