# Capstone 8: Quantum versus classical optimisation, honestly compared

Teaching case MGS-C08. The client and figures are fictional.

**Client:** A fictional engineering college, Western Ghats Institute of Technology  
**Effort estimate:** 6 weeks, faculty plus two students  
**Laboratories:** Quantum (04), Math (03), FormalMath (19), Simulation (17), Reproducibility (21)

A department wants a quantum project for accreditation. The brief: split a small network into two groups to maximise cut links, solve it classically and with a quantum circuit, and report the comparison without hype.

## 1. Frame

- Exact classical answer as ground truth
- Same instance and random seeds across methods
- Simulator first; any paid hardware has a written budget
- Conclusion states problem size limits

## 2. Design

```text
Graph instance  ->  Exact solve  ->  Variational circuit  ->  Compare and test  ->  Report with cost
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Problem | Max-cut on five nodes, small enough to verify by brute force |
| Algorithm | One-layer QAOA with a grid search |
| Hardware | Only after the simulator study is signed off |

## 3. Build

Tested core: [`maxcut_qaoa.py`](maxcut_qaoa.py). It uses synthetic data.

```text
exact optimum 5
QAOA expected cut 4.094 ratio 0.819
P(optimal) 0.422 vs random 0.125
```

## 4. Test and accept

- Verify the exact optimum with OR-Tools as a second method
- Repeat with noise in Qiskit Aer and report degradation
- State classical run time beside quantum simulation time

## 5. Deploy

### Free and free-tier route

- Notebook and scripts in Git; results page published from the repository
- IBM Quantum Open Plan for one budget-free hardware run within its minute limit

### Paid route

- Braket or IBM paid hardware minutes with a spending alert
- Cloud compute for larger simulations

## 6. Operate after deployment

- Re-run on each SDK major version and record breaking changes
- Keep the environment lock file with each result
- Archive raw hardware counts with backend name and date
- Retire claims that no longer reproduce

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Hype | Report advantage as not demonstrated unless measured against the best classical method |
| Runaway cloud cost | Budget alert, manual submission only |
| SDK churn | Pinned versions |

## 8. Hand-over pack

- Reproducible comparison
- Cost sheet
- Plain-language conclusion for the accreditation file

The deployment and operation steps are design guidance and have not been rehearsed.
