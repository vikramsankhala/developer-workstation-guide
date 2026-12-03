# Laboratory 18: Electronics and semiconductor R&D

From schematic to logic to firmware, simulate first, then measure on the bench with current limits.

**Time:** about 7 hours  
**Environment:** Labs\Electronics\.venv

## The case

The studio wants a 20-seat quiz buzzer that locks out all but the first press, built and tested before anyone solders.

## You will be able to

- Capture a schematic and run rule checks
- Describe and simulate digital logic
- Test firmware logic off the board
- Plan bench safety

## Worked laboratory

File: [`first_press.py`](first_press.py)

Output from the Linux test run:

```text
winner 0b100
after clear 0
```

Seat 3 wins and keeps the lock when seat 1 presses later. Clear returns the winner to zero. Simultaneous presses resolve to the lowest seat.

**Prompt for an AI coding assistant**

```text
Generalise first_press.py to 20 seats and add tests for simultaneous presses and switch bounce. State the fairness limitation of fixed priority and propose a fix.
```

**Verify:** Two buttons in the same clock cycle must never both light.

## Costs

### Free

- KiCad, Amaranth, cocotb, pyserial, LTspice (freeware), ngspice, Qucs-S, Digital, Logisim Evolution, Yosys, Verilator, Icarus Verilog, GHDL, GTKWave, OpenROAD, OpenLane, Magic, KLayout, Chisel, Arduino IDE, PlatformIO Core, ESP-IDF, Zephyr, FreeRTOS, QEMU, Renode, RISC-V GNU toolchain

### Free tier or free with conditions

- Arduino and PlatformIO offer optional cloud services with paid levels (check vendor terms)

### Paid options

- Altium Designer
- Cadence, Synopsys and Siemens EDA suites
- FPGA vendor premium editions
- Boards, instruments, parts and PCB fabrication

## Software tutorials

### Free

#### kicad

*Lite · Scoop*

**Case.** Draw the buzzer's input stage with pull-down resistors.

Steps, not run:

1. Create a project and place switches, resistors and a connector.
2. Run the Electrical Rules Checker.
3. Assign footprints and run the Design Rules Checker on the board.

**Check.** Both checks report no errors, or each waiver is explained.

#### amaranth

*Lite · Python wheel*

**Case.** Prove the clear signal has priority.

File: [`tools/case_amaranth.py`](tools/case_amaranth.py)

```python
from amaranth import Signal, Module
from amaranth.back import rtlil
m=Module(); a=Signal(); y=Signal(); m.d.comb += y.eq(~a)
print("module" in rtlil.convert(m, ports=[a,y]))
```

Output from the Linux test run:

```text
True
```

**Check.** The design converts to an intermediate netlist without errors.

#### cocotb

*Lite · Python wheel*

**Case.** Verification engineers want Python tests on Verilog.

Steps, not run:

1. Write lockout.v and test_lockout.py with a Clock and an async test.
2. Set SIM=icarus in a Makefile or use the cocotb runner.
3. Open the waveform for a failing case.

**Check.** The test fails when you deliberately break priority.

**Cost and limits.** Needs a Verilog simulator.

#### pyserial

*Full · Python wheel*

**Case.** Log button events from the board.

File: [`tools/case_pyserial.py`](tools/case_pyserial.py)

```python
import serial
p=serial.serial_for_url("loop://", timeout=1)
p.write(b"SEAT,3\n"); print(p.readline().decode().strip().split(","))
```

Output from the Linux test run:

```text
['SEAT', '3']
```

**Check.** The loopback returns the message; on hardware use the COM port.

#### LTspice

*Manual / server / web*

**Case.** How long does the RC debounce take?

Steps, not run:

1. Draw 10 kOhm and 100 nF with a pulse source.
2. Run a transient analysis.
3. Measure time to the logic threshold.

**Check.** Time constant is about 1 ms.

**Cost and limits.** Free of charge, not open source.

#### ngspice

*Manual / server / web*

**Case.** Script the same debounce check.

PowerShell, not run:

```powershell
"rc`nV1 in 0 PULSE(0 5 0 1n 1n 5m 10m)`nR1 in out 10k`nC1 out 0 100n`n.tran 10u 5m`n.measure tran t63 when v(out)=3.16`n.end" | Set-Content rc.cir
ngspice -b rc.cir
```

**Check.** t63 is close to 1 ms.

#### Qucs-S

*Manual / server / web*

**Case.** A student wants a graphical simulator.

Steps, not run:

1. Build a voltage divider.
2. Run DC and AC analyses.
3. Compare with hand calculation.

**Check.** Values agree.

#### Digital

*Manual / server / web*

**Case.** Explain priority logic with gates.

Steps, not run:

1. Draw four-input priority logic.
2. Add a test case table component.
3. Run the tests.

**Check.** All rows pass.

#### Logisim Evolution

*Manual / server / web*

**Case.** Build the lockout from flip-flops in class.

Steps, not run:

1. Place registers, gates and LEDs.
2. Poke inputs and step the clock.
3. Save the .circ file.

**Check.** Only one LED lights.

#### Yosys

*Manual / server / web*

**Case.** Estimate how many cells the design needs.

PowerShell, not run:

```powershell
yosys -p "read_verilog lockout.v; synth -top lockout; stat"
```

**Check.** Cell count is recorded before and after changes.

#### Verilator

*Manual / server / web*

**Case.** Lint the design strictly.

PowerShell, not run:

```powershell
verilator --lint-only -Wall lockout.v
```

**Check.** No warnings remain unexplained.

**Cost and limits.** Easiest on Windows through WSL.

#### Icarus Verilog

*Manual / server / web*

**Case.** Run a plain testbench.

PowerShell, not run:

```powershell
iverilog -g2012 -o sim lockout.v tb.v
vvp sim
```

**Check.** The testbench prints PASS and writes a waveform.

#### GHDL

*Manual / server / web*

**Case.** A college teaches VHDL.

PowerShell, not run:

```powershell
ghdl -a lockout.vhd tb.vhd
ghdl -e tb
ghdl -r tb --vcd=wave.vcd
```

**Check.** Simulation ends without assertion errors.

#### GTKWave

*Manual / server / web*

**Case.** Find why the winner changed twice.

PowerShell, not run:

```powershell
gtkwave wave.vcd
```

**Check.** The offending clock edge is identified with signals in view.

#### OpenROAD

*Manual / server / web*

**Case.** Show learners place and route.

Steps, not run:

1. Use a documented container with the example design.
2. Run through placement and routing.
3. Read the timing report.

**Check.** Worst slack is explained.

**Cost and limits.** Linux environment.

#### OpenLane

*Manual / server / web*

**Case.** Take the lockout toward an open process kit.

Steps, not run:

1. Create a design configuration with the Verilog source.
2. Run the flow in the documented environment.
3. Review DRC and LVS results.

**Check.** Zero violations or each is listed; no fabrication claim is made.

#### Magic

*Manual / server / web*

**Case.** Inspect a standard cell layout.

Steps, not run:

1. Load the technology file and open the cell.
2. Run DRC.
3. Extract a netlist.

**Check.** DRC count is zero.

#### KLayout

*Manual / server / web*

**Case.** Review the final GDS before sharing.

Steps, not run:

1. Open the GDS with the layer properties file.
2. Measure a minimum width.
3. Run an available DRC deck.

**Check.** Measured width meets the rule.

#### Chisel

*Manual / server / web*

**Case.** A hardware generator for any number of seats.

Steps, not run:

1. Set up the documented Scala toolchain.
2. Parameterise the seat count.
3. Emit Verilog and lint it.

**Check.** 4 and 20 seat versions both pass the same tests.

#### PlatformIO

*Manual / server / web*

**Case.** Reproducible firmware builds across laptops.

PowerShell, not run:

```powershell
pio project init --board uno
pio run
pio test -e uno
```

**Check.** A clean checkout builds with pinned platform versions.

#### ESP-IDF

*Manual / server / web*

**Case.** Add a Wi-Fi scoreboard on ESP32.

Steps, not run:

1. Install with the official Windows installer.
2. Build the hello_world example, flash and monitor.
3. Keep Wi-Fi credentials out of the repository.

**Check.** The monitor shows the boot log.

#### Zephyr

*Manual / server / web*

**Case.** The same firmware must move across vendors.

Steps, not run:

1. Set up the west workspace as documented.
2. Build the blinky sample for an emulated board.
3. Run it with west build -t run where supported.

**Check.** Output appears without hardware.

#### FreeRTOS

*Manual / server / web*

**Case.** Buttons and display need separate tasks.

Steps, not run:

1. Create a button task and a display task joined by a queue.
2. Assign priorities and stack sizes.
3. Check stack high-water marks.

**Check.** No stack margin falls to zero under load.

#### QEMU

*Manual / server / web*

**Case.** Run ARM firmware in a pipeline with no board.

PowerShell, not run:

```powershell
qemu-system-arm -M lm3s6965evb -nographic -kernel firmware.elf
```

**Check.** The expected boot message appears and the run is time limited.

#### Renode

*Manual / server / web*

**Case.** Simulate board plus sensor.

Steps, not run:

1. Load a platform description and the ELF.
2. Open the UART analyzer.
3. Script a button press.

**Check.** The scripted press produces the same log each run.

#### RISC-V GNU

*Manual / server / web*

**Case.** Compile a tiny program for RISC-V.

PowerShell, not run:

```powershell
riscv64-unknown-elf-gcc -march=rv32i -mabi=ilp32 -nostdlib -o a.elf start.s main.c
riscv64-unknown-elf-objdump -d a.elf
```

**Check.** Disassembly contains only RV32I instructions.

### Free tier

#### Arduino

*Manual / server / web*

**Case.** Prototype the buzzer on a microcontroller.

Steps, not run:

1. Use INPUT_PULLUP and record the first press in a variable.
2. Upload and open the serial monitor.
3. Test bounce with rapid presses.

**Check.** One press gives one event.

**Cost and limits.** The IDE is free; boards and cloud plans cost money.

## Pitfalls

- Mains voltage is out of scope for beginners
- Always set a current limit on the bench supply
- A simulation ignores wiring faults

## Checkpoint

1. Why isolate the lowest set bit?
2. What cannot simulation show?
3. First bench step?

<details><summary>Answers</summary>

1. It selects exactly one winner when presses coincide.
2. Bad solder, noise and real bounce timing.
3. Check supply voltage and current limit with the board disconnected.

</details>
