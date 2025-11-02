import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_addr = ('127.0.0.1', 5001)

print("Connected to UDP Server. Type 'exit' to quit.")
while True:
    msg = input("You: ")
    client_socket.sendto(msg.encode(), server_addr)
    if msg.lower() == 'exit':
        break
    data, _ = client_socket.recvfrom(1024)
    print(f"Server: {data.decode()}")

client_socket.close()
