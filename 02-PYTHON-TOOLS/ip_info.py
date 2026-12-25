import ipaddress

print("=" * 45)
print("       RK CYBER SECURITY")
print("       IP INFORMATION TOOL")
print("=" * 45)

ip_input = input("Enter an IP Address: ").strip()

try:
    ip = ipaddress.ip_address(ip_input)

    print("\nIP Address:", ip)
    print("IP Version: IPv" + str(ip.version))

    if ip.is_private:
        print("IP Type: Private IP")
    else:
        print("IP Type: Public IP")

    if ip.is_loopback:
        print("Loopback: Yes")
    else:
        print("Loopback: No")

    if ip.is_multicast:
        print("Multicast: Yes")
    else:
        print("Multicast: No")

    print("\nIP Address check completed.")

except ValueError:
    print("\nInvalid IP Address!")
    print("Please enter a valid IPv4 or IPv6 address.")

print("=" * 45)
