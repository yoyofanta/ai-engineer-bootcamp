import requests


def fetch_post(post_id):
    url = f"https://jsonplaceholder.typicode.com/users/1/{post_id}"

    try:
        response = requests.get(url, timeout=50)
        response.raise_for_status()  # 如果状态码不是 200，会抛异常

        data = response.json()
        return data

    except requests.exceptions.RequestException as e:
        print("请求失败：", e)
        return None


def print_post_info(data):
    if not data:
        print("没有获取到数据")
        return
    
    name=data.get("name", "未知用户")  # 如果没有 name 字段，返回 "未知用户"
    email=data.get("email", "未知邮箱")  # 如果没有 email 字段，返回 "未知邮箱"
    phone=data.get("phone", "未知电话")  # 如果没有 phone 字段，返回 "未知电话"
    company_name=data.get("company", {}).get("name", "未知公司")  # 如果没有 company 字段，返回 "未知公司"

    print("用户信息如下：")
    print("name:", name)
    print("email:", email)
    print("phone:", phone)
    print("company:", company_name)


if __name__ == "__main__":
    post_id = 1
    result = fetch_post(post_id)
    print_post_info(result)