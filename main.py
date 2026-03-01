from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "二维码API"}
@app.get("/generate")
def generate(text: str = "hello"):
    return {"success": True, "qrcode": "https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=" + text}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
