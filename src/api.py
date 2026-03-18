from fastapi import FastAPI, UploadFile, File
import pandas as pd

app = FastAPI()


@app.get("/")
def root():
    return {"message": "PPG AI API is running"}


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)

    # 暫時用簡單方式計算（之後會換成真正 PPG）
    heart_rate = len(df)

    return {
        "heart_rate": heart_rate,
        "status": "ok"
    }