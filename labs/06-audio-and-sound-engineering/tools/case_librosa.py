import numpy as np, librosa
sr=16000; tone=np.sin(2*np.pi*300*np.arange(sr)/sr)
y=np.r_[tone, np.zeros(sr*2), tone].astype("float32")
print([(round(a/sr,1), round(b/sr,1)) for a,b in librosa.effects.split(y, top_db=30)])
