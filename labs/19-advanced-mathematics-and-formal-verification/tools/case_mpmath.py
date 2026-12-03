from mpmath import mp, nsum, inf, pi
mp.dps=40
print(nsum(lambda k:1/k**4,[1,inf]) - pi**4/90)
