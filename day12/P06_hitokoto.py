"""
    演示了发送 http 请求,访问一言网
"""
import requests

# url = "https://v1.hitokoto.cn/"
url = "https://international.v1.hitokoto.cn/"

params = {"encode":"json"}

# requests.request(method="GET", url=url, params=params)
# 发送 get 请求,获取一言网接口数据
try:
    response = requests.get(url, params=params)
    status_code = response.status_code
    if status_code == 200:
        # 服务器处理成功
        res_data = response.json()
        hitokoto = res_data["hitokoto"]
        from_who = res_data["from_who"] if res_data["from_who"] else "未知"
        print(f"随机名言:{hitokoto},出自{from_who}")
except Exception as e:
    print(e)

