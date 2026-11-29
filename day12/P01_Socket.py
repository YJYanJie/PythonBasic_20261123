"""
    演示了 Socket 对象的创建
"""
import socket

# TCP 协议: type=socket.SOCK_STREAM
# UDP 协议: type=socket.SOCK_DGRAM

tcp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
udp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

print(tcp_socket, type(tcp_socket))
print(udp_socket, type(udp_socket))