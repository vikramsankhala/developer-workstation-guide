answers = {  # learner: 1 = correct per item
 "L1":[1,1,1,0], "L2":[1,1,0,0], "L3":[1,0,1,0],
 "L4":[1,1,1,1], "L5":[1,0,0,0], "L6":[1,1,1,0]}
rows = list(answers.values())
total = [sum(r) for r in rows]
order = sorted(range(len(rows)), key=lambda i: total[i], reverse=True)
top, low = order[:3], order[-3:]
for q in range(4):
    p = sum(r[q] for r in rows)/len(rows)
    d = sum(rows[i][q] for i in top)/3 - sum(rows[i][q] for i in low)/3
    print(f"item {q+1} difficulty {p:.2f} discrimination {d:+.2f}")
