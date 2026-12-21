#für den empfänger
#LUE Vorlage

import network, espnow, time

s = network.WLAN(network.STA_IF)
s.active(True)
s.config(channel=1)

e = espnow.ESPNow()
e.active(True)

while True:
    host, msg = e.recv()
    if msg:
        print(f"narchicht erhalten von {host}: {msg.decode('utf-8')}")
    time.sleep(0.01)