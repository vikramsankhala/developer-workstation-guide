import numpy as np
def simulate(batt_wh, panel_w, seed, days=365):
    r=np.random.default_rng(seed); soc=batt_wh*0.8; dark=0
    for d in range(days):
        sky=r.choice([1.0,0.55,0.2],p=[0.6,0.25,0.15])
        for h in range(24):
            sun=max(0,np.sin(np.pi*(h-6)/12))*panel_w*sky*0.8 if 6<=h<=18 else 0
            load=40 if 9<=h<=20 else 5
            charge=sun*0.95
            if load>5 and soc+charge-load < batt_wh*0.2:
                dark+=1; load=5          # shed the service load, keep the monitor alive
            soc=min(batt_wh, max(0.0, soc+charge-load))
    return dark
for name,batt,panel,cost in (("small",600,150,38000),("battery+",1200,150,52000),("balanced",900,220,50000)):
    runs=[simulate(batt,panel,s) for s in range(30)]
    lo,med,hi=np.percentile(runs,[5,50,95])
    print(f"{name:9s} Rs {cost}  service hours lost per year: median {med:.0f} (5-95%: {lo:.0f}-{hi:.0f})")
