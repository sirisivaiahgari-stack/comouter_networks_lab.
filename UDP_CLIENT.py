
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

message = input("Enter message: ")
client.sendto(message.encode(), ('localhost', 12345))

data, address = client.recvfrom(1024)
print("Response from server:", data.decode())

client.close()
