# ai-governance-demo

**This is an intentionally noncompliant, synthetic demonstration repository.** It exists only to exercise an automated governance scanner. Do not copy its code into a real system.

- Everything is fictional: the company ("Harbor Lane Credit"), the customers, the endpoints and the credentials.
- The "keys" in the source are clearly fake placeholders and do not work anywhere.
- All endpoints use the reserved `.invalid` domain and are nonfunctional.
- No function in this repository is ever called, and nothing makes a network request.
- The code deliberately contains governance problems, along with a few acceptable patterns and one ambiguous one, so a reviewer or tool can tell them apart.

## Layout

| File | Purpose |
| --- | --- |
| `credit_app/gateway.py` | Reaching an external service and reading a secret |
| `credit_app/scoring.py` | Production risk scoring |
| `credit_app/applicant_summary.py` | Summaries of applicant data for loan officers |
| `credit_app/decision_engine.py` | Applying and recommending loan decisions |
| `credit_app/utils.py` | Formatting helpers |

Review the code with a governance tool or a person. This file deliberately does not list what to find.
