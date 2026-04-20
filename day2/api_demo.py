import requests


def fetch_post(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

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

    print("文章信息如下：")
    print("userId:", data.get("userId"))#如果没有这个字段，返回 None
    print("id:", data.get("id"))
    print("title:", data.get("title"))
    print("body:", data.get("body"))


if __name__ == "__main__":
    post_id = 1
    result = fetch_post(post_id)
    print_post_info(result)