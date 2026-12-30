import ipaddress

try:
    ip = ipaddress.ip_address("999.999.999.999")
    print("Private" if ip.is_private else "Public")
except ValueError:
    print(f"Error: Invalid IP")
