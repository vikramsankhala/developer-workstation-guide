from amaranth import Signal, Module
from amaranth.back import rtlil
m=Module(); a=Signal(); y=Signal(); m.d.comb += y.eq(~a)
print("module" in rtlil.convert(m, ports=[a,y]))
