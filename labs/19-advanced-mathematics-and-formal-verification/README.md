# Laboratory 19: Advanced mathematics and formal verification

Testing samples cases. A proof or solver covers all of them, within the model you wrote.

**Time:** about 6 hours  
**Environment:** Labs\FormalMath\.venv

## The case

The fee calculator has a rule for scholarships, siblings and late payment. Finance wants proof that no combination ever produces a negative or doubled discount.

## You will be able to

- State properties precisely
- Search for counterexamples with SMT
- Prove a small theorem in a proof assistant
- Say what the proof does not cover

## Worked laboratory

File: [`fee_rules.py`](fee_rules.py)

Output from the Linux test run:

```text
cap False BROKEN: scholar True sibling True fee 1
cap True proved for all positive fees
```

Without the cap the solver finds a learner with both discounts and a negative bill. With the cap it proves the property.

**Prompt for an AI coding assistant**

```text
Add a late-payment surcharge to fee_rules.py. State two properties in English first, ask me to confirm them, then check them.
```

**Verify:** Removing the cap must make the check fail again.

## Costs

### Free

- SymPy, Z3, mpmath, cvc5, Lean and Mathlib, Rocq, Isabelle, Agda, Prover9, Vampire, SageMath, Maxima, GAP, PARI/GP, Singular, Macaulay2, Oscar and Nemo, TLA+, Alloy

### Free tier or free with conditions

- Wolfram Engine is free for developers for non-production use only

### Paid options

- Wolfram Engine production licence and Mathematica
- Maple
- Magma
- Commercial verification tools and consulting

## Software tutorials

### Free

#### sympy

*Lite · Python wheel*

**Case.** Verify an identity used in the interest handout.

File: [`tools/case_sympy.py`](tools/case_sympy.py)

```python
import sympy as sp
n,k=sp.symbols("n k",integer=True,positive=True)
print(sp.factor(sp.summation(k,(k,1,n))))
```

Output from the Linux test run:

```text
n*(n + 1)/2
```

**Check.** n(n+1)/2.

#### z3-solver

*Lite · Python wheel*

**Case.** Find a seating clash in a rule set.

File: [`tools/case_z3-solver.py`](tools/case_z3-solver.py)

```python
from z3 import Ints, Solver, Distinct
a,b,c=Ints("a b c"); s=Solver(); s.add(Distinct(a,b,c), a>=1,a<=2,b>=1,b<=2,c>=1,c<=2)
print(s.check())
```

Output from the Linux test run:

```text
unsat
```

**Check.** unsat: three people cannot take two distinct seats.

#### mpmath

*Lite · Python wheel*

**Case.** Check a conjectured constant to 40 digits.

File: [`tools/case_mpmath.py`](tools/case_mpmath.py)

```python
from mpmath import mp, nsum, inf, pi
mp.dps=40
print(nsum(lambda k:1/k**4,[1,inf]) - pi**4/90)
```

Output from the Linux test run:

```text
0.0
```

**Check.** The difference is at the level of rounding; this is evidence, not proof.

#### cvc5

*Full · Python wheel*

**Case.** Get a second solver's opinion.

File: [`tools/case_cvc5.py`](tools/case_cvc5.py)

```python
import cvc5
from cvc5 import Kind
s=cvc5.Solver(); s.setLogic("QF_LIA")
x=s.mkConst(s.getIntegerSort(),"x")
s.assertFormula(s.mkTerm(Kind.GT,x,s.mkInteger(3))); s.assertFormula(s.mkTerm(Kind.LT,x,s.mkInteger(4)))
print(s.checkSat())
```

Output from the Linux test run:

```text
unsat
```

**Check.** unsat: no integer lies between 3 and 4.

#### Lean / Mathlib

*Manual / server / web*

**Case.** Prove the capped discount never exceeds 100.

Steps, not run:

1. Install with the elan toolchain manager and open a Mathlib project.
2. State theorem capped (d : Nat) : min d 100 ≤ 100 := Nat.min_le_right d 100
3. Add a second lemma about the due amount.

**Check.** The file compiles with no sorry.

#### Rocq

*Manual / server / web*

**Case.** A functional list function must preserve length.

Steps, not run:

1. Define reverse and state the length lemma.
2. Prove by induction.
3. Run Print Assumptions on the theorem.

**Check.** Closed under the global context.

**Cost and limits.** Rocq is the current name of Coq.

#### Isabelle

*Manual / server / web*

**Case.** Use automation on a set-theory lemma.

Steps, not run:

1. State the lemma in a theory file.
2. Run sledgehammer.
3. Replace with the suggested proof and recheck.

**Check.** The theory processes with no oops or sorry.

#### Agda

*Manual / server / web*

**Case.** Show types as propositions in an advanced class.

Steps, not run:

1. Define natural numbers and addition.
2. Prove n + zero equals n by induction.
3. Type-check the module.

**Check.** No holes remain.

#### Prover9

*Manual / server / web*

**Case.** A classic group theory puzzle.

Steps, not run:

1. Write assumptions and goal in an input file.
2. Run prover9 and mace4.
3. Read the proof or counter-model.

**Check.** Either a proof or a finite counterexample is recorded.

**Cost and limits.** An older tool; check it builds on your system.

#### Vampire

*Manual / server / web*

**Case.** First-order reasoning over prerequisite rules.

Steps, not run:

1. Encode axioms in TPTP format.
2. Run vampire with a time limit.
3. Inspect the refutation.

**Check.** A refutation of the negated goal is found.

#### SageMath

*Manual / server / web*

**Case.** Explore modular arithmetic for a cryptography module.

Steps, not run:

1. Install through WSL or a container.
2. Compute power_mod and factor examples.
3. Compare with Python's pow.

**Check.** Results agree.

#### Maxima

*Manual / server / web*

**Case.** Check an integral by machine.

PowerShell, not run:

```powershell
maxima --very-quiet --batch-string="integrate(x*exp(x),x); diff(%,x), expand;"
```

**Check.** Differentiating returns the integrand.

#### GAP

*Manual / server / web*

**Case.** Count symmetries of a cube puzzle.

Steps, not run:

1. Define permutation generators.
2. Compute Size of the group.
3. Test an element's order.

**Check.** The rotation group has order 24.

#### PARI/GP

*Manual / server / web*

**Case.** Quick number theory.

PowerShell, not run:

```powershell
'print(factor(2^64+1))' | gp -q
```

**Check.** Two prime factors, the smaller being 274177.

#### Singular

*Manual / server / web*

**Case.** Solve a polynomial system symbolically.

Steps, not run:

1. Declare a ring and ideal.
2. Compute a Groebner basis with std.
3. Check dimension.

**Check.** Basis elements vanish on a known solution.

**Cost and limits.** Linux or WSL is easiest.

#### Macaulay2

*Manual / server / web*

**Case.** A commutative-algebra student needs resolutions.

Steps, not run:

1. Define the ring and ideal.
2. Compute res and betti.
3. Save the script.

**Check.** Betti table matches the textbook example.

**Cost and limits.** Linux or WSL.

#### Oscar / Nemo

*Manual / server / web*

**Case.** Exact algebra in Julia.

Steps, not run:

1. Add the Oscar package in a project environment, on WSL if on Windows.
2. Build a polynomial ring and factor an example.
3. Record versions.

**Check.** Product of factors equals the input.

#### TLA+

*Manual / server / web*

**Case.** Can two counsellors take the same enquiry?

Steps, not run:

1. Model enquiries and counsellors with a Claim action.
2. State the invariant of one owner.
3. Run the TLC model checker.

**Check.** A broken Claim produces a counterexample trace.

#### Alloy

*Manual / server / web*

**Case.** Check a data model for orphan receipts.

Steps, not run:

1. Declare signatures for Student and Receipt.
2. Assert every receipt has one student.
3. Run check with a small scope.

**Check.** No counterexample in scope, or the instance is shown.

### Free tier

#### Wolfram Engine

*Manual / server / web*

**Case.** A script uses Wolfram Language during development.

Steps, not run:

1. Activate the free developer licence.
2. Run wolframscript -code "Integrate[x Exp[x], x]".
3. Note in the README that deployment needs a production licence.

**Check.** Result matches Maxima.

**Cost and limits.** Free for non-production development only.

## Pitfalls

- Proving the wrong specification
- Hidden assumptions such as positive fees
- A timeout is not a proof

## Checkpoint

1. What does unsat mean here?
2. Why confirm properties in English?
3. What lies outside the proof?

<details><summary>Answers</summary>

1. No counterexample exists in the model.
2. The proof is only as useful as the statement.
3. The code that actually runs, unless it is derived from or checked against the model.

</details>
