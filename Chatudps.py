import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 5001))

print("UDP Server running on 127.0.0.1:5001")
while True:
    data, addr = server_socket.recvfrom(1024)
    msg = data.decode()
    if msg.lower() == 'exit':
        print("Client exited chat.")
        break
    print(f"Client ({addr}): {msg}")
    reply = input("You: ")
    server_socket.sendto(reply.encode(), addr)
