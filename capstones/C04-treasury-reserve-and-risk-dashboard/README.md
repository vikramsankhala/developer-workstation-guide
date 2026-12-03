# Capstone 4: Treasury reserve and risk dashboard

Teaching case MGS-C04. The client and figures are fictional.

**Client:** A fictional cooperative, Sea-Breeze Housing Society  
**Effort estimate:** 4 weeks, analyst plus society treasurer  
**Laboratories:** Finance (05), Math (03), Statistics (15), Reproducibility (21), Core (01)

The managing committee wants to see each month whether the repair reserve will meet bills due over five years, with the assumptions printed on the same page.

## 1. Frame

- Reconciled to bank statements to the rupee
- Shortfall probability with the assumptions beside it
- No automatic transactions; the tool only reports
- A past month can be rebuilt exactly

## 2. Design

```text
Bank and bill CSVs  ->  Validate and reconcile  ->  Simulate  ->  Report with assumptions  ->  Committee decision
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Scope | Decision support only; investment advice stays with a qualified adviser |
| Returns | Three named scenarios, not one forecast |
| History | Every month's inputs hashed and kept |

## 3. Build

Tested core: [`reserve_monthly.py`](reserve_monthly.py). It uses synthetic data.

```text
cautious  mean 6.0% sd 2%  P(shortfall within 5y) 0.0%
base      mean 7.0% sd 5%  P(shortfall within 5y) 1.3%
volatile  mean 8.5% sd 12%  P(shortfall within 5y) 13.6%
input hash 273b28b603d0
```

## 4. Test and accept

- Zero-volatility run checked by hand in a spreadsheet
- Backtest the reconciliation on twelve past months
- Treasurer signs off that each exception is real

## 5. Deploy

### Free and free-tier route

- Monthly script builds an HTML and Excel report on the studio machine; sent after human review
- Read-only Streamlit view on the local network

### Paid route

- Licensed market data and accounting-system integration
- Managed hosting with access control and audit logs

## 6. Operate after deployment

- Monthly close: reconcile, run, review, file
- Alert if shortfall probability moves by more than five points; explain why before sending
- If a bad input is found: reissue with a correction note, never silently
- Yearly: independent review of assumptions

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| False precision | Scenarios and ranges; no single figure headline |
| Data entry error | Schema checks and bank reconciliation |
| Over-reliance | Page states that the committee decides |

## 8. Hand-over pack

- Validated pipeline with tests
- Monthly report template
- Assumption register

The deployment and operation steps are design guidance and have not been rehearsed.
