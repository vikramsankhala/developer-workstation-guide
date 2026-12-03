# Capstone 7: ECG rhythm screening research bench

Teaching case MGS-C07. The client and figures are fictional.

**Client:** A fictional public-health college, Arogya Learning Centre  
**Effort estimate:** 8 weeks, student plus clinical mentor  
**Laboratories:** Bioinformatics (20), AI (02), Statistics (15), Reproducibility (21), Publishing (10)

Students want to learn how a rhythm flagging tool is evaluated. The mentor's condition: it is a research bench on simulated and openly licensed recordings, and it never advises anyone about their health.

## 1. Frame

- Only simulated or openly licensed de-identified data
- Sensitivity and specificity with intervals
- Failure gallery reviewed by the mentor
- A visible research-only statement on every output

## 2. Design

```text
Open or simulated ECG  ->  Quality gate  ->  Beat detection  ->  Flag rule  ->  Evaluation report
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Method | A transparent rate rule before any learned model |
| Split | By recording, never by beat |
| Claim | Teaching and research only; no medical-device use |

## 3. Build

Tested core: [`rate_flag.py`](rate_flag.py). It uses synthetic data.

```text
sensitivity 1.0 (np.float64(0.76), 1)
specificity 1.0 (np.float64(0.76), 1)
RESEARCH USE ONLY - not for diagnosis
```

## 4. Test and accept

- Noise sweep until performance breaks, and report where
- Evaluate once on an openly licensed recording set held out from development
- Audit by every subgroup the data description allows, and name those it does not

## 5. Deploy

### Free and free-tier route

- Offline Streamlit viewer on a lab machine; versioned releases in Git
- Report rendered with Quarto

### Paid route

- Regulatory and clinical expertise before any move toward real use
- Secure research computing for restricted datasets

## 6. Operate after deployment

- Each release re-runs the frozen test set
- Log every change to thresholds with a reason
- Withdraw a release if a data licence changes
- Close: archive code, delete restricted data as the agreement requires

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Mistaken for medical advice | Statement on screen and report; no patient upload function |
| Optimistic results on simulation | Independent open recordings and failure gallery |
| Data licence breach | Licence register per file |

## 8. Hand-over pack

- Evaluation protocol and results with intervals
- Failure gallery with mentor comments
- Model card stating prohibited uses

The deployment and operation steps are design guidance and have not been rehearsed.
