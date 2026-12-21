#LUE Vorlage (mehr oder weniger)

"""
# get mac adress

import network, ubinascii

s = network.WLAN(network.STA_IF)
s.active(True)

print("reciever mac adress: ", ubinascii.hexlify(s.config('mac'), ':').decode())
"""


import network, espnow, time

s = network.WLAN(network.STA_IF)
s.active(True)
s.config(channel=1)

e = espnow.ESPNow()
e.active(True)

peer = b"\x20\x50\x0d\x34\x59\x38"
e.add_peer(peer)

print("ESP-NOW sender gestartet...")

while True:
    print(">> ", end="")
    message = input()
    e.send(peer, message.encode("utf-8"))
    print(f"gesendet: {message}")
    time.sleep(1)