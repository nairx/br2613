import ipaddress 
addresses = ["192.168.1.10","10.0.0.1","256.100.1.1","google.com"]
for ip in addresses:
    try:
        address = ipaddress.ip_address(ip)
        print(ip, " is a valid IP address")
    except ValueError:
        print(ip, " is invalid")