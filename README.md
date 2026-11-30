# Kestrel Home · Service Request Router

**Private evaluator edition · Variant B**

[Read the one-page decision memo](./MEMO.pdf) · [Inspect the predictions](./predictions.csv) · [Watch the 48-second walkthrough](./Walkthrough.mp4) · [Run locally](#run-locally)

A customer writes, *“I paid yesterday. My new fan still needs installation.”* The outstanding job belongs to **Installs & Demo**. This service recommends the first team, explains which words influenced the choice, and flags requests that need a follow-up question.

> **Decision for Operations:** Pilot the router alongside the vendor for five business days. On 2,135 recent cases it would have sent **149 more requests** directly to the team that closed them. Measure transfers, extra contacts, and time spent clarifying requests before retiring the licence.

## How often does it work?

A prediction counts as correct when the suggested team matches the team that closed the request. Training used only cases already closed before each evaluation window. Both renamed queues were mapped to their current names, and legacy closure times were converted from UTC to IST before applying the cutoff.

| First-route measure | January–March 2026 | April–June 2026 |
| --- | ---: | ---: |
| Closed requests evaluated | 2,168 | 2,135 |
| Vendor route matched closing team | 77.5% | 76.7% |
| Shipped router matched closing team | **84.2%** | **83.7%** |

A classifier trained to copy the vendor achieved **93.7% agreement with its labels** in April–June. Only **76.3%** of those suggestions reached the eventual closing team. That finding drove the choice to train on resolution outcomes.

**Expected hidden score: 83.7% exact-team accuracy** across all 2,178 rows in [predictions.csv](./predictions.csv), based on the most recent holdout. The CSV includes one team for every request, including those the service flags for clarification.

### When should an employee step in?

| April–June recommendation | Requests | Correct | Wrong |
| --- | ---: | ---: | ---: |
| Direct route | 1,662 | 1,601 (96.3%) | 61 |
| Clarify before dispatch | 473 | 185 (39.1%) | 288 |

A message such as *“Please call me about my purifier”* identifies a product but gives no symptom or desired action. The service returns a provisional team and asks the employee to clarify. In the holdout, 32 Product Advice cases were routed to Repairs. The impact of a human follow-up still needs to be measured. [See the error analysis and team breakdown](./EVIDENCE.md).

## What is the opportunity worth?

| Annual opportunity | Basis | Estimate |
| --- | --- | ---: |
| Handling capacity released | 149 net corrections per quarter × 4 × (₹305 per transfer + ₹260 per extra contact) | ₹3,36,740 |
| Vendor licence | Full annual fee after retirement | ₹3,20,000 |
| **Gross opportunity** | Before review time, support, and hosting | **₹6,56,740** |

The estimate assumes each net correction avoids one transfer and one extra contact, and that quarterly volumes hold. The local service incurs **₹0 in monthly model API fees**. Realised savings depend on pilot results and the licence decision. [Read the finance assumptions](./EVIDENCE.md).

## Run locally

From the repository root, with Python 3.10 or later installed:

```sh
python app.py
```

Open **[localhost:8000](http://127.0.0.1:8000)**. On Windows, use `py app.py` if needed. The fitted model is included and serving requires only the Python standard library.

Paste the installation example above and select **Find team**. To call the same endpoint directly:

```sh
curl -X POST http://127.0.0.1:8000/route \
  -H "Content-Type: application/json" \
  -d '{"request_text":"I paid yesterday. My new fan still needs installation."}'
```

The response includes `team`, `review`, and employee-readable `reasons`. For this example, expect `Installs & Demo` and `review: false`. The service suggests a route. Dispatch remains with the employee.

## Verify or rebuild

**Check every submitted row.** With the service running, open a second terminal in the repository root. Supply the original unlabelled export:

```sh
python verify.py /path/to/test_unlabelled.csv
```

**Rebuild with authorised data.** In a Python 3.12 virtual environment, place the four exports in a private directory: `train.csv`, `resolution_log.csv`, `test_unlabelled.csv`, and `sample_submission.csv`. The supplied UUID-prefixed filenames also work.

```sh
python -m pip install -r requirements-train.txt
python build.py /path/to/private/exports
```

The build validates request IDs, joins the closure log, evaluates two chronological windows, and regenerates [model.json](./model.json), [metrics.json](./metrics.json), and [predictions.csv](./predictions.csv). The [submission form answers](./FORM.md) document the forecast and implementation choices.

---

**Sharing and demo access.** Keep this repository and its request-level outputs within the engagement team under operations policy §10. The public demo uses illustrative weights and invented examples. The measurements above apply to the fitted model in this private edition. [Open the public demo](https://kestrel-service-router-demo.vercel.app/) · [View public demo source](https://github.com/Mohitrath/kestrel-service-router-demo)
