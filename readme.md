# Health PPG AI API

Production-ready AI system for analyzing PPG (photoplethysmography) signals and extracting health metrics via API.

---

## 🚀 Features

- PPG signal preprocessing (bandpass filtering)
- Peak detection
- Heart rate calculation
- Heart rate variability (HRV)
- Health classification (risk level)
- FastAPI REST API
- Dockerized deployment

---

## 🧠 Tech Stack

- Python
- FastAPI
- NumPy / SciPy / Pandas
- Docker

---

## 🏗️ System Architecture

Client (Upload CSV)
        ↓
FastAPI Server (/analyze)
        ↓
PPG Signal Processing
  - Bandpass Filter
  - Peak Detection
        ↓
Feature Extraction
  - Heart Rate
  - HRV
        ↓
Health Classification
        ↓
JSON Response

---

### Pipeline Flow

Client (Upload CSV)
        ↓
FastAPI Server (/analyze)
        ↓
PPG Signal Processing
  - Bandpass Filter
  - Peak Detection
        ↓
Feature Extraction
  - Heart Rate
  - HRV
        ↓
Health Classification
        ↓
JSON Response

---

### POST /analyze

Upload a CSV file containing PPG signal:

### bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@health.csv"

---

### Use Cases

Wearable health monitoring

Biomedical signal analysis

AI health applications

---
### Author

Chieh Yin(jackie yin)