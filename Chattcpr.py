import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 5000))

print("Connected to TCP Server. Type 'exit' to quit.")
while True:
    msg = input("You: ")
    client_socket.send(msg.encode())
    if msg.lower() == 'exit':
        break
    data = client_socket.recv(1024).decode()
    print(f"Server: {data}")

client_socket.close()
