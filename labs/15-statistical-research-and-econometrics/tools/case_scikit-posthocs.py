import scikit_posthocs as sp
print(sp.posthoc_dunn([[10,12,11,13],[20,22,21,23],[11,13,12,14]],p_adjust="holm").round(3))
