# Capstone 6: Did the training work? A causal evaluation

Teaching case MGS-C06. The client and figures are fictional.

**Client:** A fictional manufacturer, Tarang Components  
**Effort estimate:** 10 weeks including follow-up  
**Laboratories:** Causal (16), Statistics (15), Training (13), Education (12), Publishing (10)

Management will extend a quality course to 600 operators if it reduces rework. Last year's volunteers looked better, but they were also the keenest.

## 1. Frame

- Random order of training (waiting-list design)
- Outcome and analysis written down before data arrive
- No individual operator ranked from study data
- Report includes what the study cannot show

## 2. Design

```text
Consent and baseline  ->  Randomise waves  ->  Deliver and track  ->  Pre-registered analysis  ->  Decision memo
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Design | Stepped waiting list so everyone is eventually trained |
| Outcome | Rework rate per shift from the existing quality system |
| Analysis | Difference in means adjusted for baseline, with a randomisation test |

## 3. Build

Tested core: [`evaluate.py`](evaluate.py). It uses synthetic data.

```text
effect on rework -0.72 points, 95% interval -1.19 to -0.26, p=0.0027
```

## 4. Test and accept

- Run the whole analysis on simulated data with zero effect; it must usually find nothing
- Check balance of baseline measures
- Intention-to-treat as primary; note attendance separately

## 5. Deploy

### Free and free-tier route

- Analysis in a versioned repository; Quarto memo rendered to PDF
- Course delivered through Moodle with completion export

### Paid route

- External evaluator or ethics consultancy
- Commercial platform integration with the quality system

## 6. Operate after deployment

- After rollout: control chart of rework per line each month
- Re-evaluate if the process, product mix or trainer changes
- Retire the course if the effect fades beyond the agreed threshold
- Delete linkable identifiers when the study closes

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Contamination between waves | Randomise by line or shift if people share tips |
| Pressure on operators | Voluntary consent, no appraisal use |
| Small effect sold as large | Interval reported beside the estimate |

## 8. Hand-over pack

- Pre-analysis plan
- Code and simulated-data test
- Two-page decision memo

The deployment and operation steps are design guidance and have not been rehearsed.
