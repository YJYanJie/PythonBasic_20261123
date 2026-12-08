#配置信息
import pymysql

conn_param = {
        "host": "",
        "port": 3306,
        "user": "",
        "password": "",
        "database": ""
    }

# 方式一:使用mysql官方提供的mysql-connector-python驱动
from mysql.connector import connect, Error

def get_conn():
    try:
        conn = connect(**conn_param)
        print("连接成功", conn)
        return conn
    except Error as e:
        print(e)

def get_conn_pymysql():
    try:
        conn = pymysql.connect(**conn_param)
        print("获取连接成功", conn)
        return conn
    except Error as e:
        print(e)

if __name__ == '__main__':
    conn = get_conn()
    conn = get_conn_pymysql()
    conn.close()