# Does the right desk get the first call?
## Evaluation contract
The unit is one request. A hit means exact agreement with the canonical team that closed it. The CSV receives one forced choice even if the screen asks for clarification. A genuine misroute can still be transferred more than once. Closure ownership is the best available proxy, particularly imperfect for two unrelated jobs in one ticket.

The pack contains 10,822 closed requests and 2,178 later unlabelled requests. We joined by unique request_id, folded both renamed queues, and checked first_team against team_label after the rename. Legacy closure events were advanced by 5h30m to IST before checking availability at cutoff. Training used only cases closed before the respective window. No resolution fields, IDs, timestamps or vendor assignments enter the served feature vector. Fourteen early tickets were still open at the first test arrival and were excluded from the final fit. No test outcomes were available.

| Measure of actual closure-team agreement | Jan–Mar 2026, n=2,168 | Apr–Jun 2026, n=2,135 |
|---|---:|---:|
| Existing bot | 1,680 (77.5%) | 1,637 (76.7%) |
| Word unigram/bigram model trained on bot labels | 1,691 (78.0%) | 1,628 (76.3%) |
| Same text model trained on closure teams | 1,829 (84.4%) | 1,790 (83.8%) |
| Shipped interpretable model | 1,825 (84.2%) | 1,786 (83.7%) |

The imitation model met Ritu’s requested agreement with the vendor on 2,001/2,135 recent cases (93.7%). On actual outcomes it did slightly worse than the vendor. The shipped model gives up four correct answers in each window versus the closure-text model in exchange for traceable cues and a dependency-free server. Logistic regression learns the weight of issue cues, their order, incidental payment and, when there are no cues, intake metadata. Its internal score is used for triage and is not presented as a calibrated probability.

## Where confidence breaks down
| April–June decision | Requests | Correct | Wrong |
|---|---:|---:|---:|
| Suggested direct route | 1,662 | 1,601 (96.3%) | 61 |
| Ask for clarification | 473 | 185 (39.1%) | 288 |
| All forced choices | 2,135 | 1,786 (83.7%) | 349 |

The recurring failures include advice cases sent to Repairs (32), returns sent to Repairs (31), and advice sent to Returns (31). A product name, a callback request or two independent jobs often cannot identify a single owner. The screen offers a fallback team in those cases. Human follow-up effectiveness was not measured. On the unseen batch, 482/2,178 requests trigger review.

Expected hidden exact-team accuracy: **83.7%**. Latest-window Wilson 95% sampling interval: 82.0–85.2%, assuming independent requests. This is uncertainty on the validation proportion, not a guarantee for the future quarter. Repeated language, unseen expressions or a staffing change may widen the forecasting error. The older window is a temporal cross-check. Both are retrospective, with templates shared across dates.

## Headcount signal
April–June, current team names. Count closures to estimate demand; use handle time, shift coverage and case mix before allocating positions.

| Team | Vendor arrivals | Actual closures | Correct model routes |
|---|---:|---:|---:|
| Billing | 331 | 255 | 218 |
| Filters & Consumables | 285 | 207 | 175 |
| Installs & Demo | 230 | 321 | 261 |
| Product Advice | 221 | 269 | 198 |
| Repairs | 617 | 498 | 450 |
| Returns & Replacement | 252 | 326 | 274 |
| Warranty Claims | 199 | 259 | 210 |

## Decision economics
April–June saw 772 logged transfers and 498 first/last mismatches. Using the policy assumptions, historical handling plus extra contact cost was 772 × ₹305 + 498 × ₹260 = ₹364,940. The candidate corrected 228 vendor mistakes and introduced 79 errors on historically correct routes. Net improvement: 149 first routes.

Assume each net correction avoids one transfer and one extra contact: 149 × (₹305 + ₹260) = ₹84,185 for the quarter. At four identical quarters this is ₹336,740/year. Add ₹320,000/year only once the licence ends, giving ₹656,740/year gross opportunity. No technician visits or repeat transfers are counted as avoided. Labour value is freed capacity unless payroll or overtime actually falls. No observed cost saving is claimed.

Serving has ₹0 model/API fees per month and ₹0 assumed incremental hosting on an existing machine. Support, power and staff review are unpriced. For example, at ₹50 per review, 473 × 4 reviews cost ₹94,600/year, leaving ₹562,140 before support and hosting, assuming the full licence is retired. The handling-only benefit breaks even at about ₹178 per review in this scenario. While running both systems, licence savings are zero. Track actual contact and transfer deltas to replace these assumptions.
