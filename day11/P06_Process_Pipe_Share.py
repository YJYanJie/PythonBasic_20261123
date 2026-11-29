"""
    演示了 Pipe 管道
"""
import time
from idlelib.pyparse import trans

"""
    需求:
        一个进程A向 Pipe 通道中放数据,另一个进程B从 Pipe 通道中取数据
        反过来,进程B可以向Pipe通道放数据,另一个进程A可以从Pipe通道中取数据
        
    Pipe 就像一根**双向的 “水管”**：
        - 创建 Pipe 时会返回两个 “端口”（`conn1`和`conn2`），数据可以从一端进、另一端出；
        - 支持**双向通信**（默认）：conn1 可以写也可以读，conn2 同理；
          - conn.send(数据)：写数据
          - conn.recv()：读数据
        - 无内置锁机制，多进程同时读写可能出现数据错乱（需手动加锁）；
        - 比 Queue 更轻量，效率更高，但安全性稍低。

"""
from multiprocessing import Process, Pipe, current_process
from concurrent.futures import ProcessPoolExecutor

# 定义往管道中放入数字的任务函数, 获取其他进程放入的字母
def put_num_get_letter(conn1):
    cp = current_process()
    num = 1
    while True:
        conn1.send(num)
        print(f"{cp.name}往里放了数字:{num}")
        num += 1

        letter = conn1.recv()
        print(f"{cp.name}往里取了字母:{letter}")

        time.sleep(0.5)


# 定义往管道中放入字母的任务函数，获取其他进程放入的数字
def put_letter_get_num(conn2):
    cp = current_process()
    letter = 'a'
    while True:
        conn2.send(letter)
        print(f"{cp.name}放入了字母:{letter}")
        letter = chr(ord(letter) + 1)
        if letter > 'z':
            letter = 'a'

        num = conn2.recv()
        print(f"{cp.name}往里取了数字:{num}")


if __name__ == '__main__':
    # Pipe 同时支持普通的进程,也支持进程池中的进程
    # 创建管道：duplex=True（默认）表示双向管道，False表示单向
    conn1, conn2 = Pipe(duplex=True)

    p1 = Process(target=put_num_get_letter, args=(conn1,))
    p2 = Process(target=put_letter_get_num, args=(conn2, ))
    p1.start()
    p2.start()
    p1.join()
    p2.join()

# if __name__ == "__main__":
#      # 创建管道：duplex=True（默认）表示双向管道，False表示单向
#     conn1, conn2 = Pipe(duplex=True)
#     with ProcessPoolExecutor(2) as pool:
#         future1 = pool.submit(put_num_in_pipe,conn1)
#         future2 = pool.submit(put_letter_in_pipe,conn2)