from mpmath import mp, mpf, sqrt
x = 1e16
print((x+1)**0.5 - x**0.5)
mp.dps = 50
print(sqrt(mpf("1e16")+1) - sqrt(mpf("1e16")))
