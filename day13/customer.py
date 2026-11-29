"""
    客户类
"""
import re

class Customer:
    """客户类"""
    def __init__(self, id, name, age, phone, email):
        """
        初始化客户信息
        :param id:  客户编号
        :param name:    客户姓名
        :param age:     客户年龄
        :param phone:   客户电话
        :param email:   客户邮箱
        """
        self.id = id
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email


    def __str__(self):
        """格式化输出"""
        return f"ID:{self.id:<15},Name:{self.name:<15},Age:{self.age:<15},Phone:{self.phone:<15},Email:{self.email:<15}"

    @staticmethod
    def check_id(c_id):
        return c_id.isdigit()

    @staticmethod
    def check_name(n):
        return n.isalpha()

    @staticmethod
    def check_age(age):
        return age.isdigit() and 0 < int(age) < 120

    @staticmethod
    def check_phone(phone):
        return True if re.match(r"^1[3456789]\d{9}$", phone) else False

    @staticmethod
    def check_email(email):
        """检查email格式"""
        # 检查客户邮箱是否合法
        pattern = r"[\w!#$%&'*+-/=?^`{|}~.]+@[\w!#$%&'*+-/=?^`{|}~.]+\.[a-zA-Z]{2,}$"
        return True if re.match(pattern, email) else False