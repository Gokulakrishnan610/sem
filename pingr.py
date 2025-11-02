import socket
import time

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

host = input("Enter host: ")
port = 12345
server_addr = (host, port)

message = "ping"

start = time.time()
client.sendto(message.encode(), server_addr)

data, _ = client.recvfrom(1024)
end = time.time()

rtt = (end - start) * 1000  # in ms

print(f"Reply from {host} : {data.decode()}")
print(f"Time = {rtt:.2f} ms")

