import numpy as np, neurokit2 as nk
fs = 250
sig = nk.ecg_simulate(duration=30, sampling_rate=fs, heart_rate=72, noise=0.05, random_state=4)
clean = nk.ecg_clean(sig, sampling_rate=fs)
_, info = nk.ecg_peaks(clean, sampling_rate=fs)
peaks = info["ECG_R_Peaks"]
rate = 60 * fs / np.median(np.diff(peaks))
print("beats", len(peaks), "estimated bpm", round(float(rate),1), "(truth 72)")
