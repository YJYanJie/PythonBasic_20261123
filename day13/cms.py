"""
    客户管理类
"""
import re
from customer import Customer


class CustomerManager():
    """客户管理类"""

    def __init__(self):
        """初始化客户管理系统"""
        # 要求可以根据 id 或姓名来查找用户, 使用字典的数据结构来存储客户信息
        # id : customer
        self.id_customer = {} # id 字典;
        # name : {id : customer}
        self.name_customer = {} # 姓名字典

    def display_menu(self):
        """显式菜单"""
        print("""
                    ================欢迎来到CMS系统===============
                                    1.添加客户
                                    2.删除客户
                                    3.修改客户
                                    4.查询客户
                                    5.显示所有客户
                                    6.退出系统
                """)

    def start(self):
        """启动系统"""
        while True:
            # 显式器械
            self.display_menu()

            choise = input("请输入您要进行的操作(1~6):")
            match choise:
                case "1":
                    # 添加客户
                    # print("添加客户")
                    self.add_customer()
                case "2":
                    # 删除客户
                    # print("删除客户")
                    self.delete_customer()
                case "3":
                    # 修改客户
                    # print("修改客户")
                    self.update_customer()
                case "4":
                    # 查询
                    # print("查询客户")
                    self.search_customer()
                case "5":
                    # 展示
                    self.display_customer()
                case "6":
                    print("您已经退出系统")
                    break
                case _:
                    print("您的输入不合理,需要在1~6之间,请重新输入")

    def input_customer_id(self):
        """
        输入看客户id
        :return: 客户编号
        """
        for i in range(3):
            input_info = "请输入客户id:"
            id_digit_info = "客户id必须为纯数字"
            if i == 2:
                input_info = "最后一次机会,请输入客户id:"
                id_digit_info = "终止添加客户"

            c_id = input(input_info)
            if Customer.check_id(c_id):
                # 输入的 id 合法,再判断是否已存在
                if c_id in self.id_customer:
                    print("客户id已存在,终止添加客户")
                    return
                else:
                    return c_id
            else:
                print(id_digit_info)
        return

    def input_customer_name(self):
        """
        输入客户姓名
        :return:
        """
        for i in range(3):
            input_info = "请输入客户姓名:"
            name_char_info = "客户姓名必须为纯字符"
            if i == 2:
                input_info = "最后一次机会,请输入客户姓名:"
                name_char_info = "终止添加客户"

            c_name = input(input_info)
            if Customer.check_name(c_name):
                return c_name
            else:
                print(name_char_info)
        return

    def set_customer_age(self):
        """
        添加或修改age
        :return:
        """
        c_age = input("请输入客户年龄:")
        if Customer.check_age(c_age):
            return c_age
        else:
            print("好吧，暂时不添加年龄也可以")
        return "None"

    def set_customer_phone(self):
        """
        添加或修改客户手机号
        :return:
        """
        c_phone = input("请输入客户手机号:")
        if Customer.check_phone(c_phone):
            return c_phone
        elif re.search(r"^[\d-]+$", c_phone):
            print("这个电话号码不太常见，但是可以添加")
            return c_phone
        else:
            print("好吧，暂时不添加电话号码也可以")
        return "None"

    def set_customer_email(self):
        """
        添加或修改客户邮箱
        :return:
        """
        c_email = input("请输入客户邮箱:")
        if Customer.check_email(c_email):
            return c_email
        else:
            print("好吧，暂时不添加邮箱也可以")
        return "None"


    def add_customer(self):
        """
        添加客户
        :return: 返回客户对象
        """
        c_id = self.input_customer_id()
        if c_id is None:
            return
        c_name = self.input_customer_name()
        if c_name is None:
            return
        c_age = self.set_customer_age()
        c_phone = self.set_customer_phone()
        c_eamil = self.set_customer_email()
        cus = Customer(c_id, c_name, c_age, c_phone, c_eamil)
        # 添加到 id 字典中
        self.id_customer[c_id] = cus
        # 添加至 name 字典中,找到 name 对应的 value
        name_customer_inner = self.name_customer.get(c_name)
        if name_customer_inner is None:
            self.name_customer[c_name] = {c_id: cus}
        else:
            name_customer_inner[c_id] = cus
        print(f"添加客户{c_id}成功")


    def display_customer(self):
        """显式所有用户"""
        # 如果没有用户,打印目前还没有客户
        if len(self.id_customer) == 0:
            print("目前还没有客户")
        # 打印客户信息
        else:
            for cus in self.id_customer.values():
                print(cus)


    def delete_customer(self):
        """
        删除客户
        :return:
        """
        c_id = input("请输入要删除的客户id:")
        if Customer.check_id(c_id):
            # 判断是否存在
            if c_id in self.id_customer:
                cus_name = self.id_customer[c_id].name
                del self.id_customer[c_id]
                # 获取 name 字典中的 c_id 相关客户信息
                name_customer_inner = self.name_customer.get(cus_name)
                del name_customer_inner[c_id]
                if name_customer_inner is None:
                    del self.name_customer[cus_name]

                print(f"客户{c_id}删除完毕")
            else:
                print("客户id不存在")
                print("终止删除客户")
        else:
            print("客户id合法")
            print("终止删除客户")

    def update_customer(self):
        """
        修改客户信息
        只能修改年龄,客户,邮箱
        :return:
        """
        c_id = input("请输入要修改的客户id:")
        if not Customer.check_id(c_id):
            print("客户 id 必须为纯数字")
            print("终止修改客户")
            return
        else:
            if c_id not in self.id_customer:
                print("客户 id 不存在")
                print("终止修改客户")
                return
        c_age = self.set_customer_age()
        self.id_customer[c_id].age = c_age
        c_phone = self.set_customer_phone()
        self.id_customer[c_id].phone = c_phone
        c_eamil = self.set_customer_email()
        self.id_customer[c_id].email = c_eamil

        print(f"客户{c_id}修改完毕")

    def search_customer(self):
        """
        查询客户
        :return:
        """
        customer_info = input("请输入要查询的客户id或姓名:")
        if Customer.check_id(customer_info):
            if customer_info in self.id_customer:
                print(self.id_customer[customer_info])
            else:
                print("客户 id 不存在")
        elif Customer.check_name(customer_info):
            if customer_info in self.name_customer:
                # 遍历 姓名字典,并打印
                for c_id in self.name_customer[customer_info]:
                    print(self.name_customer[customer_info][c_id])
        else:
            print("输入的好像不是客户id或姓名")

if __name__ == '__main__':
    cms = CustomerManager()
    cms.start()