import time
from zeroconf import Zeroconf, ServiceBrowser

class DeviceListener:
    def add_service(self, zeroconf, service_type, name):
        info = zeroconf.get_service_info(service_type, name)
        if info:
            ip = ".".join(map(str, info.addresses[0]))
            print("\nDevice Found")
            print("Name:", name)
            print("IP:", ip)
            print("Port:", info.port)
            print("Metadata:", info.properties)

zeroconf = Zeroconf()
listener = DeviceListener()

service_type = "_mydevice._tcp.local."
browser = ServiceBrowser(zeroconf, service_type, listener)

print("Searching for devices...")
try:
    time.sleep(30)
finally:
    zeroconf.close()