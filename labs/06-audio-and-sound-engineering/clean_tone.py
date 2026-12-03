import numpy as np, soundfile as sf
from scipy.signal import butter, iirnotch, filtfilt

sr = 16000; t = np.arange(sr*2)/sr
speech = 0.1*np.sin(2*np.pi*440*t)
hum = 0.2*np.sin(2*np.pi*50*t)
raw = speech + hum
sf.write("raw.wav", raw, sr)

b, a = iirnotch(50, 10, sr)
clean = filtfilt(b, a, raw)
clean *= 0.5/np.max(np.abs(clean))
sf.write("clean.wav", clean, sr)

def level(x, f):
    X = np.abs(np.fft.rfft(x)); return X[int(f*len(x)/sr)]
print("hum/speech before", round(level(raw,50)/level(raw,440),2))
print("hum/speech after ", round(level(clean,50)/level(clean,440),4))
