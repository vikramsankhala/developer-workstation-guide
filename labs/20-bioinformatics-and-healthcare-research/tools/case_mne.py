import mne, numpy as np
fs=200; t=np.arange(fs*10)/fs
x=(np.sin(2*np.pi*10*t)+0.2*np.random.default_rng(0).normal(size=t.size))*1e-5
p,f=mne.time_frequency.psd_array_welch(x[None,:],fs,n_fft=400,verbose=False); print(f[p[0].argmax()])
