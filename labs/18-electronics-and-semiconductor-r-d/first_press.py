from amaranth import Module, Signal, Elaboratable
from amaranth.sim import Simulator

class Lockout(Elaboratable):
    def __init__(self):
        self.btn = Signal(4); self.winner = Signal(4); self.clear = Signal()
    def elaborate(self, platform):
        m = Module()
        with m.If(self.clear): m.d.sync += self.winner.eq(0)
        with m.Elif(self.winner == 0):
            m.d.sync += self.winner.eq(self.btn & (~self.btn + 1))
        return m

dut = Lockout()
async def bench(ctx):
    ctx.set(dut.btn, 0b0100); await ctx.tick()
    ctx.set(dut.btn, 0b0101); await ctx.tick()
    print("winner", bin(ctx.get(dut.winner)))
    ctx.set(dut.clear, 1); ctx.set(dut.btn, 0); await ctx.tick()
    print("after clear", ctx.get(dut.winner))
sim = Simulator(dut); sim.add_clock(1e-6); sim.add_testbench(bench); sim.run()
