import socket

print("=" * 45)
print("       RK CYBER SECURITY")
print("       LOCALHOST PORT CHECKER")
print("=" * 45)

host = "127.0.0.1"

ports = [80, 443, 3306, 5432, 8080, 8000, 5000]

print("Checking your own computer:", host)

for port in ports:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(1)

    result = client.connect_ex((host, port))
    client.close()

    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: CLOSED")

print("\nLocalhost check completed.")
