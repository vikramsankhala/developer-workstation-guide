# Capstone 1: Evidence-grounded admissions and tutoring assistant

Teaching case MGS-C01. The client and figures are fictional.

**Client:** Meridian Ghat Studio (its own help desk)  
**Effort estimate:** 4 weeks, two people  
**Laboratories:** AI (02), EducationAI (23), Literature (14), Reproducibility (21), Education (12)

Counsellors lose three hours a day to repeat questions, and learners ask for concept help at night. The director will fund an assistant only if every answer shows its source and anything doubtful reaches a person.

## 1. Frame

- Every answer carries the source file and section
- Unanswerable questions escalate; the target is zero invented fees or dates
- No learner personal data leaves the studio machine
- A counsellor can correct a source and see the correction live the same day

## 2. Design

```text
Prospectus and lessons  ->  Chunk with metadata  ->  Retrieve  ->  Answer with source  ->  Counsellor queue
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Retrieval | TF-IDF first; embeddings only if the evaluation shows paraphrase misses |
| Model | Extractive answers first; add a local model through Ollama for wording; a hosted API only for public text |
| Storage | SQLite for questions, decisions and source versions |

## 3. Build

Tested core: [`assistant_core.py`](assistant_core.py). It uses synthetic data.

```text
correct 5/5  invented 0
```

## 4. Test and accept

- Grow the gold set to 60 questions written by counsellors, a third of them unanswerable
- Release gate: zero invented answers and at least 90 percent correct sources
- Red-team with instructions hidden inside a source file; the assistant must treat them as text

## 5. Deploy

### Free and free-tier route

- Run locally: FastAPI with Uvicorn bound to the office network, Streamlit counsellor screen, SQLite, Ollama
- Start both at logon with Windows Task Scheduler; back up the database nightly with 7-Zip to a second drive

### Paid route

- Hosted model API with a monthly spending cap and a data-processing review
- A small managed server with TLS, single sign-on and monitoring

## 6. Operate after deployment

- Daily: counsellor clears the escalation queue
- Weekly: sample 20 answered questions and mark each right or wrong
- On any wrong fee or date: switch to escalate-all, fix the source, rerun the gold set, then restore
- Each term: re-approve sources, delete logs past the retention period, review whether the assistant should continue

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Stale prospectus | Each source has an owner and expiry date; expired files stop answering |
| Confident wrong answer | Source shown beside answer; escalation threshold tested |
| Personal data in questions | Local processing, retention limit, delete on request |

## 8. Hand-over pack

- Repository with sources, gold set and tests
- Runbook with the switch-off step
- Evaluation report with every failure listed

The deployment and operation steps are design guidance and have not been rehearsed.
