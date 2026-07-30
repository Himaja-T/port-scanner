import socket

target = input("Enter target IP (example: 127.0.0.1): ")

print(f"\nScanning target: {target}")
print("-" * 40)

open_ports = []

for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)

    result = s.connect_ex((target, port))
    if result == 0:
        open_ports.append(port)
    s.close()

if open_ports:
    print("Open ports:")
    for port in open_ports:
        print(f"Port {port} is OPEN")
else:
    print("No open ports were found")
