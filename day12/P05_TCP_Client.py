"""
    TCP 编程客户端
"""
import socket

tcp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
# 建立连接
tcp_socket.connect(('127.0.0.1', 8888))
# 循环
while True:
    # 向服务器发送消息
    tcp_socket.send(input("对服务器说:").encode("utf-8"))
    # 接收服务器返回的消息
    recv_data = tcp_socket.recv(1024)
    print(f"服务器说:{recv_data.decode("utf-8")}")

# 关闭套接字
tcp_socket.close()