import socket
import time
from zeroconf import ServiceInfo, Zeroconf

def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip

zeroconf = Zeroconf()

service_type = "_mydevice._tcp.local."
service_name = "Laptop-Device._mydevice._tcp.local."

ip_address = socket.inet_aton(get_ip())
port = 8080

info = ServiceInfo(
    service_type,
    service_name,
    addresses=[ip_address],
    port=port,
    properties={
        "device": "laptop",
        "owner": "Sid",
    },
)

zeroconf.register_service(info)

print("Service published on network...")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    zeroconf.unregister_service(info)
    zeroconf.close()