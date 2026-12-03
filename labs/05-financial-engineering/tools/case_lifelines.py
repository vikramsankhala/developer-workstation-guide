from lifelines import KaplanMeierFitter
k = KaplanMeierFitter().fit([5,8,8,12,15,20], event_observed=[1,1,0,1,0,1])
print(k.median_survival_time_)
