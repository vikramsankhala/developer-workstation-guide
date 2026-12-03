from CoolProp.CoolProp import PropsSI
for p in (101325, 80000): print(p, round(PropsSI("T","P",p,"Q",0,"Water")-273.15,1))
