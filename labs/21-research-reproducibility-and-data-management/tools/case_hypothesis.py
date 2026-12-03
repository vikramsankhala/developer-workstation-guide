from hypothesis import given, strategies as st, settings
@settings(max_examples=200, deadline=None)
@given(st.lists(st.integers(0,100),min_size=1))
def t(xs): assert min(xs) <= sum(xs)/len(xs) <= max(xs)
t(); print("property held")
