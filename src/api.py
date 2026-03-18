from fastapi import FastAPI, UploadFile, File
import pandas as pd
from model import classify_health

from preprocessing import (
    detect_peaks,
    calculate_heart_rate,
    bandpass_filter,
    calculate_hrv
)

app = FastAPI()


@app.get("/")
def root():
    return {"message": "PPG AI API is running"}


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)

    signal = df.iloc[:, 0].values

    # 🔥 新增 filtering
    filtered_signal = bandpass_filter(signal)

    # 🔥 peak detection
    peaks = detect_peaks(filtered_signal, distance=20)

    # 🔥 heart rate
    heart_rate = calculate_heart_rate(peaks)

    # 🔥 HRV
    hrv = calculate_hrv(peaks)
    result = classify_health(heart_rate, hrv)

    return {
        "heart_rate": heart_rate,
        "hrv": hrv,
        "num_peaks": int(len(peaks)),
        "status": result["hr_status"],
        "risk_level": result["risk_level"],
        "message": result["message"]
    }