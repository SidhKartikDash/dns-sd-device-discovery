# DNS-SD Device Discovery
This project demonstrates custom device discovery on a local network using
mDNS/DNS-SD with Python and the zeroconf library.
## Files
- publisher.py – Publishes a service with metadata on the LAN
- browser.py – Discovers and lists available services dynamically
## How to Run
1. Install dependency: python -m pip install zeroconf
2. Run publisher: python publisher.py
3. In a new terminal, run browser: python browser.py
 ## Output
The browser displays device name, IP address, port, and metadata discovered via DNS-SD.
## Use Case
Useful for IoT and Raspberry Pi environments requiring zero-configuration networking.
