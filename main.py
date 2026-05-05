from fastapi import FastAPI

app = FastAPI()

# 这是一个测试接口，当你访问服务器的根目录时会触发
@app.get("/")
def read_root():
    return {"status": "success", "message": "Hello Ken! Your Backend is running on Render!"}

# 未来可以添加你的 OCR 接口
@app.get("/api/test")
def test_api():
    return {"message": "OCR API ready to be built."}