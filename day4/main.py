from fastapi import FastAPI

app = FastAPI()#创建一个FastAPI应用实例


@app.get("/")#根路径
def read_root():
    return {"message": "Hello FastAPI"}


@app.get("/hello")#普通get接口，访问路径为 /hello
def say_hello():
    return {"message": "hello"}


@app.get("/user/{name}")#路径参数接口，访问路径为 /user/{name}，其中 {name} 是一个变量，可以替换成任意字符串
def get_user(name: str):
    return {"user_name": name}


@app.get("/items")#查询参数接口，访问路径为 /items?page=1&size=10，其中 page 和 size 是查询参数，可以通过 ? 后面添加参数来传递
def get_items(page: int = 1, size: int = 10):
    return {
        "page": page,
        "size": size,
        "message": "this is item list"
    }#FastAPI会自动把URL里的查询参数解析出来

@app.post("/echo")#POST接口，访问路径为 /echo，接收一个 JSON 格式的请求体，并返回相同的数据
def echo_message(message: str):
    return {
        "reply":f"你发送的内容是：{message}"
    }

@app.get("/about")
def get_about():
    return{
        "project":"fastapi demo",
        "author":"yoyo"
    }

@app.get("/product/{product_id}")
def get_product(product_id:int):
    return{
        "product_id": product_id
    }

@app.get("/search")
def search(keyword: str = "", page: int = 1):
    return {
        "keyword": keyword,
        "page": page,
        "results": []
    }

@app.post("/chat")
def chat(data: dict):
    message = data.get("message", "")
    return {
        "user_message": message,
        "bot_reply": f"你刚刚说的是：{message}"
    }