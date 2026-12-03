from lifelines import KaplanMeierFitter
k=KaplanMeierFitter().fit([2,3,3,6,8,8,8],[1,1,0,1,0,0,0])
print(k.survival_function_.round(2).iloc[:,0].to_dict())
