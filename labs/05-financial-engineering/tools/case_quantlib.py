import QuantLib as ql
today = ql.Date(1,12,2026); ql.Settings.instance().evaluationDate = today
sch = ql.Schedule(today, ql.Date(1,12,2029), ql.Period(ql.Annual), ql.NullCalendar(), ql.Unadjusted, ql.Unadjusted, ql.DateGeneration.Backward, False)
bond = ql.FixedRateBond(0, 100.0, sch, [0.07], ql.Thirty360(ql.Thirty360.BondBasis))
print(round(bond.cleanPrice(0.08, ql.Thirty360(ql.Thirty360.BondBasis), ql.Compounded, ql.Annual),4))
print(round(sum(7/1.08**t for t in (1,2,3)) + 100/1.08**3, 4))
