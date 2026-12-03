import neurokit2 as nk
s=nk.ecg_simulate(duration=60,sampling_rate=250,heart_rate=65,random_state=1)
p,_=nk.ecg_peaks(s,sampling_rate=250)
print(nk.hrv_time(p,sampling_rate=250)[["HRV_MeanNN"]].round(0).iloc[0].to_dict())
