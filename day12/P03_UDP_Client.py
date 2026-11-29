"""
    演示了UDP通信客户端开发
"""
import socket

udp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
server_ip_port = ("127.0.0.1", 8888)

# 循环发送消息
while True:
    # 向服务器发送消息
    udp_socket.sendto(input("对服务器说:").encode("utf-8"), server_ip_port)
    # 接收服务器发送的消息
    data, info = udp_socket.recvfrom(1024)
    print(f"服务器说:{data.decode("utf-8")}")

# 关闭套接字
udp_socket.close()