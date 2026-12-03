import wfdb, numpy as np
wfdb.wrsamp("rec", fs=250, units=["mV"], sig_name=["II"], p_signal=np.sin(np.arange(500)/10)[:,None], fmt=["16"])
r=wfdb.rdrecord("rec"); print(r.fs, r.sig_len, r.sig_name)
