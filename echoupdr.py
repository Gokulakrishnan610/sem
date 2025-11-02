import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_addr = ('127.0.0.1', 12346)

print("Connected to UDP Echo Server. Type 'exit' to quit.")
while True:
    msg = input("You: ")
    if msg.lower() == 'exit':
        break
    client_socket.sendto(msg.encode(), server_addr)
    data, _ = client_socket.recvfrom(1024)
    print(f"Echo from server: {data.decode()}")

client_socket.close()
