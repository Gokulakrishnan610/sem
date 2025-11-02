import socket

# Create UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
host = "127.0.0.1"
port = 12345
server.bind((host, port))

print(f"UDP Server running on {host}:{port}")

while True:
    data, addr = server.recvfrom(1024)
    print(f"Received from {addr}: {data.decode()}")
    server.sendto(data, addr)  # Echo back the same message
