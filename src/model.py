def classify_health(heart_rate, hrv):
    # 心率範圍
    if heart_rate < 50:
        hr_status = "low"
    elif heart_rate > 100:
        hr_status = "high"
    else:
        hr_status = "normal"

    # HRV 判斷（簡化版）
    if hrv < 0.02:
        hrv_status = "low"
    elif hrv > 0.1:
        hrv_status = "high"
    else:
        hrv_status = "normal"

    # 綜合判斷
    if hr_status == "normal" and hrv_status == "normal":
        risk = "low"
        message = "Healthy signal"
    else:
        risk = "medium"
        message = f"Check HR ({hr_status}) and HRV ({hrv_status})"

    return {
        "hr_status": hr_status,
        "hrv_status": hrv_status,
        "risk_level": risk,
        "message": message
    }