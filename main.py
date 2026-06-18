from typing import Optional
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import random

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}

@app.get("/omikuji")
def omikuji():
    omikuji_list = [
        "大吉！素晴らしい幸運が舞い込むでしょう。",
        "中吉！努力が実を結び、良い結果が待っています。",
        "小吉！ちょっとした幸運があなたの元にやってきます。",
        "吉！安定した幸せな日々が続くでしょう。",
        "末吉！努力が実り始め、良い方向に進む時期です。"
    ]
    return {"result": random.choice(omikuji_list)}


@app.get("/index", response_class=HTMLResponse)
def index():
    html_content = """
    <html>
        <head>
            <title>My FastAPI Page</title>
            <style>
                body { font-family: Arial, sans-serif; text-align: center; padding-top: 50px; background-color: #f4f4f9; }
                h1 { color: #3333aa; }
            </style>
        </head>
        <body>
            <h1>電気電子工学のFastAPIサーバーへようこそ！</h1>
            <p>これは課題9-1で作成したオリジナルのHTMLページです。</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)


@app.post("/present")
async def give_present(present: str):
    return {"response": f"サーバです！{present}をいただき、ありがとうございます。お礼にシステムエンジニアの知恵を授けます。"}
