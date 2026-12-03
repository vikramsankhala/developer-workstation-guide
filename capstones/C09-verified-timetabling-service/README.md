# Capstone 9: Verified timetabling service

Teaching case MGS-C09. The client and figures are fictional.

**Client:** A fictional school network, Palm Creek Schools  
**Effort estimate:** 6 weeks, developer plus timetable coordinator  
**Laboratories:** Math (03), FormalMath (19), AI (02), Core (01), Reproducibility (21)

Three schools share specialist teachers. Every term the timetable takes two weeks and still double-books someone. The coordinator wants a service that never publishes a clash and explains when no timetable exists.

## 1. Frame

- No teacher, room or class in two places
- An independent checker validates every published plan
- Infeasibility explained in the coordinator's words
- Manual changes pass through the same checker

## 2. Design

```text
Requirements sheet  ->  Solver  ->  Independent checker  ->  Coordinator approval  ->  Publish and amend
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Solver | OR-Tools CP-SAT |
| Checker | Separate plain-Python code written from the rules, not from the model |
| Interface | FastAPI service; a language model may draft constraint entries but never publishes |

## 3. Build

Tested core: [`timetable_service.py`](timetable_service.py). It uses synthetic data.

```text
{'ok': False, 'why': 'Not enough periods for the busiest teacher or class'}
{'ok': True, 'plan': [[0, '7A', 'science', 'Khan'], [1, '7B', 'maths', 'Iyer'], [1, '8A', 'science', 'Khan'], [2, '7A', 'maths', 'Iyer'], [2, '8A', 'art', 'Das']]}
```

## 4. Test and accept

- Property-based tests: random requirement sets, every solver plan passes the checker
- Feed the checker deliberately broken plans; each must fail
- Coordinator compares with last term's hand timetable

## 5. Deploy

### Free and free-tier route

- Windows service or Task Scheduler entry on a school server; SQLite for versions
- GitHub Free for code and automated tests

### Paid route

- Managed container hosting, single sign-on and backups
- Commercial solver if scale demands it

## 6. Operate after deployment

- Every amendment creates a new version with author and reason
- Monitor solve time; alert if it triples
- Rollback: republish the previous version in one command
- Term end: review manual overrides and turn recurring ones into rules

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Wrong rule encoded | Rules signed off in plain language |
| Solver and checker share a bug | Written separately; broken-plan tests |
| Staff data exposure | Role-based access; minimum fields |

## 8. Hand-over pack

- Service with tests
- Rule book in plain language
- Rollback runbook

The deployment and operation steps are design guidance and have not been rehearsed.
