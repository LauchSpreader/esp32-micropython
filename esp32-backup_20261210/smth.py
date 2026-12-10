import network, time

def get_security_name(sec_type):
    if sec_type == 0:
        return "open"
    elif sec_type == 1:
        return "WEP"
    elif sec_type == 2:
        return WPA-PSK
    elif sec_type == 3:
        return "WPA2-PSK"
    elif sec_type == 4:
        return "WPA/WPA2-PSK"
    else:
        return "unkown"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

print("done setup")

while True:
    print("scan started")
    networks = wlan.scan()
    print("scan finished")
    
    if len(networks) == 0:
        print("no networks were found")
    else:
        print(f"{len(networks)} networks were found")
        print("Nr | SSID                             | RSSI | CH | Encryption")
        
        for i, net in enumerate(networks):
            ssid = net[0].decode("utf-8") if net[0] else "Hidden"
            rssi = net[3]
            channel = net[2]
            security = net[4]
            
            print(f"{i+1:2d} | {ssid:32.32s} | {rssi:4d} | {channel:2d} | {get_security_name(security)}")
            
        print("")
        
    time.sleep(10)
