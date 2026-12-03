from datetime import date, timedelta

def schedule(history, start=date(2026,12,1)):
    box, day = 0, start
    gaps = [1,3,7,16,35]
    out = []
    for correct in history:
        box = min(box+1, 4) if correct else 0
        day += timedelta(days=gaps[box])
        out.append((("right" if correct else "wrong"), box, day.isoformat()))
    return out

for row in schedule([True, True, False, True]):
    print(row)
