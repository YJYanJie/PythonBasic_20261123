"""
    演示了 TCP 编程服务器端代码
"""

"""
# 服务器端最基本实现
import socket

tcp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
# 绑定服务器端的 ip 和端口
tcp_socket.bind(('0.0.0.0', 8888))
# 设置监听
tcp_socket.listen(50)
# 等待客户端连接
client_socket, client_info = tcp_socket.accept()

# 循环
while True:
    # 接收客户端发送的消息
    recv_data = client_socket.recv(1024)
    print(f"客户端{client_info[0]}说:{recv_data.decode("utf-8")}")
    # 向客户端发送消息
    client_socket.send("你好,消息又收到了".encode("utf-8"))

# 关闭套接字
client_socket.close()
tcp_socket.close()
"""

"""
# 发送随机消息
import random
import socket

tcp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
# 服务器绑定 ip port
tcp_socket.bind(('0.0.0.0', 8888))
# 设置监听
tcp_socket.listen(50)
# 等待客户端的连接
client_socket, client_info = tcp_socket.accept()

while True:
    # 接收客户端发送的消息
    recv_data = client_socket.recv(1024)
    print(f"客户端{client_info[0]}说:{recv_data.decode("utf-8")}")
    # 向客户端发送随机消息
    msg_list = ["你好", "在呢", "想咨询什么", "需要大模型资料吗", "右下角加V"]
    client_socket.send(msg_list[random.randint(0, len(msg_list) - 1)].encode("utf-8"))

# 关闭套接字
client_socket.close()
tcp_socket.close()
"""

"""
# 服务器和客户端都输入消息进行交流
import socket

tcp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
# 绑定服务器端的 ip 和端口
tcp_socket.bind(('0.0.0.0', 8888))
# 设置监听
tcp_socket.listen(50)
# 等待客户端连接
client_socket, client_info = tcp_socket.accept()

# 循环
while True:
    # 接收客户端发送的消息
    recv_data = client_socket.recv(1024)
    print(f"客户端{client_info[0]}说:{recv_data.decode("utf-8")}")
    # 向客户端发送消息
    client_socket.send(input(f"对客户端{client_info[0]}说:").encode("utf-8"))

# 关闭套接字
client_socket.close()
tcp_socket.close()
"""

# 优化:加入异常处理以及多线程
import socket
import threading
import random

def hand_client(client_socket, client_info):
    try:
        while True:
            # 接收客户端消息
            recv_data = client_socket.recv(1024)
            print(f"客户端{client_info[0]}说:{recv_data.decode("utf-8")}")
            # 向客户端发送消息
            msg_list = ["你好", "在呢", "想咨询什么", "需要大模型资料吗", "右下角加V"]
            client_socket.send(msg_list[random.randint(0, len(msg_list) - 1)].encode("utf-8"))
    except:
        print(f"和客户端{client_info[0]}通信发生了异常")
    finally:
        # 关闭套接字
        client_socket.close()

if __name__ == '__main__':
    # 创建套接字
    tcp_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
    # 绑定ip和port
    tcp_socket.bind(('0.0.0.0', 8888))

    # 设置监听
    tcp_socket.listen(50)

    while True:
        # 等待客户端连接
        client_socket, client_info = tcp_socket.accept()
        # 创建一个线程对象
        t = threading.Thread(target=hand_client, args=(client_socket, client_info))
        t.start()

    tcp_socket.close()
