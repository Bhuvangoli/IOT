import time
import sys
import urllib.request as url

path= '/home/pi/ETS_IoT KIT demo/DemoCode/BME280'

sys.path.append(path)

import BME280lib as bme

c=0

while True:
    t,p,h = bme.readBME280All()

    print ('temparature: ',t)
    print ('pressure: ',p)
    print ('humidity: ',h)

    req_url = url.urlopen(
        'https://api.thingspeak.com/update?api_key=YOUR_API_KEY&field1=%s&field2=%s&field3=%s' % (t,p,h)
    )

    req_url.close()