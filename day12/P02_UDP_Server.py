"""
    演示了UDP通信服务器端开发
"""
import socket

from day12.P01_Socket import udp_socket

# 创建 socket 对象
udp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
# 绑定 ip 和端口号
udp_socket.bind(('0.0.0.0', 8888))
# 循环
while True:
    # 接收客户端发送的消息
    data, info = udp_socket.recvfrom(1024)
    client_ip = info[0]
    client_port = info[1]
    print(f"客户端{client_ip}:{client_port}说:{data.decode("utf-8")}")
    # udp 发送消息
    udp_socket.sendto("你好，消息已收到".encode("utf-8"), info)

# 关闭套接字
udp_socket.close()