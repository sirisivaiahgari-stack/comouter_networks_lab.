
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(('localhost', 12345))

print("UDP Server is ready...")

while True:
    data, address = server.recvfrom(1024)
    print("Message from client:", data.decode())

    response = "Message received by server"
    server.sendto(response.encode(), address)
