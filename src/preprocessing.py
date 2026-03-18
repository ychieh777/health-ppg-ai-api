import numpy as np
from scipy.signal import find_peaks
from scipy.signal import butter, filtfilt


def bandpass_filter(signal, lowcut=0.5, highcut=5, fs=100, order=2):
    nyquist = 0.5 * fs
    low = lowcut / nyquist
    high = highcut / nyquist

    b, a = butter(order, [low, high], btype='band')
    filtered = filtfilt(b, a, signal)

    return filtered

def calculate_hrv(peaks, fs=100):
    if len(peaks) < 2:
        return 0

    rr_intervals = np.diff(peaks) / fs
    hrv = np.std(rr_intervals)

    return round(hrv, 4)

def detect_peaks(signal, distance=30):
    peaks, _ = find_peaks(signal, distance=distance)
    return peaks


def calculate_heart_rate(peaks, fs=100):
    # fs = sampling rate (Hz)
    if len(peaks) < 2:
        return 0

    rr_intervals = np.diff(peaks) / fs  # seconds
    avg_rr = np.mean(rr_intervals)

    heart_rate = 60 / avg_rr
    return round(heart_rate, 2)