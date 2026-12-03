import sys

import paho.mqtt.publish as publish

sys.path.append("/home/pi/ETS_IoT KIT demo/DemoCode/BME280")

import BME280lib as b

t,p,h=b.readBME280All()

publish.single(
    "iot/topic26",
    "BME Sensor data(t,p,h) %s %s %s" % (t,p,h),
    hostname="test.mosquitto.org"
)

print("done")