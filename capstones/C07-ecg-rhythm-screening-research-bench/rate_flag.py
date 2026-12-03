import numpy as np, neurokit2 as nk
FS = 250
def flag(hr_true, noise, seed):
    x = nk.ecg_simulate(duration=20, sampling_rate=FS, heart_rate=hr_true, noise=noise, random_state=seed)
    _, i = nk.ecg_peaks(nk.ecg_clean(x, sampling_rate=FS), sampling_rate=FS)
    hr = 60*FS/np.median(np.diff(i["ECG_R_Peaks"]))
    return hr > 100
cases = [(h, h > 100) for h in (60,70,80,90,115,125,135,145)]
tp=fp=tn=fn=0
for seed,(hr,truth) in enumerate(cases*3):
    pred = flag(hr, 0.05, seed)
    tp += pred and truth; fp += pred and not truth; tn += (not pred) and (not truth); fn += (not pred) and truth
def wilson(k,n,z=1.96):
    p=k/n; c=(p+z*z/(2*n))/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n); return round(c-h,2), round(min(1,c+h),2)
print("sensitivity", tp/(tp+fn), wilson(tp,tp+fn))
print("specificity", tn/(tn+fp), wilson(tn,tn+fp))
print("RESEARCH USE ONLY - not for diagnosis")
