import highspy
h = highspy.Highs(); h.setOptionValue("output_flag", False)
a = h.addVariable(lb=0); b = h.addVariable(lb=0)
h.addConstr(2*a + b >= 10); h.addConstr(a + 3*b >= 15)
h.minimize(40*a + 30*b)
print(round(h.val(a),2), round(h.val(b),2))
