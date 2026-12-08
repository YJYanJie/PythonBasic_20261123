import pymysql
from pymysql import connect

def get_conn():
    conn_param = {
        "host": "",
        "port": 3306,
        "user": "",
        "password": "",
        "database": ""
    }
    try:
        conn = connect(**conn_param)
        if conn:
            print("pymsql连接成功")
            return conn
    except Exception as e:
        print("pymysql连接失败")

def select_department(conn):
    my_cursor = conn.cursor()
    sql = "select * from t_department"
    # pymsql 的 execute 函数会返回记录数,标准库的execute函数返回None
    row_number = my_cursor.execute(sql)
    print(f"一共返回了{row_number}行记录")
    print("每一行的数据：")
    rows = my_cursor.fetchall()
    for row in rows:
        print(row)

def insert_department(conn):
    try:
        my_cursor = conn.cursor()
        sql = "insert into t_department values(null, '保安部', '负责安保工作')"
        row_number = my_cursor.execute(sql)
        print(f"一共添加了{row_number}行记录")
        conn.commit()
    except:
        print("添加失败")
        conn.rollback()

def update_department(conn):
    try:
        my_cursor = conn.cursor()
        sql = "update t_department set description='负责发放工资' where dname='财务部'"
        row_number = my_cursor.execute(sql)
        print(f"一共修改了{row_number}行记录")
        conn.commit()
    except:
        print("添加失败")
        conn.rollback()

def delete_department(conn):
    try:
        my_cursor = conn.cursor()
        sql = "delete from t_department where dname='财务部'"
        row_number = my_cursor.execute(sql)
        print(f"一共删除了{row_number}行记录")
        conn.commit()  # 提交事务
    except:
        print("删除失败")
        conn.rollback()

if __name__ == '__main__':
    conn = get_conn()
    select_department(conn) #查询
    # insert_department(conn) #添加
    # update_department(conn)#修改
    delete_department(conn) #删除

    print("*" * 20)
    select_department(conn)
    conn.close()