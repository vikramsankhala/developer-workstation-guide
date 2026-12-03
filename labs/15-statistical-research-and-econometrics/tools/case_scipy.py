from scipy.stats import mannwhitneyu
print(round(mannwhitneyu([55,61,64,70,90],[40,48,52,58,60]).pvalue,3))
