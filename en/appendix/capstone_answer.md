# Capstone Worked Answer

Calculate your own baseline from the [accompanying data](https://github.com/yeasy/forward_deployed_engineering_guide/tree/main/examples/capstone) before reading this page. Every number here comes from synthetic data, and [`baseline.py`](https://github.com/yeasy/forward_deployed_engineering_guide/blob/main/examples/capstone/baseline.py) reproduces it. The answer covers the baseline in CAP-02, the data contract in CAP-04, and the pilot decision in CAP-06. You still need to complete the other deliverables yourself.

## Fix Four Data Problems First

Totals taken straight from the export files produce the wrong baseline. The effects below are for the baseline window.

| Problem | Effect if ignored | Treatment | Who decides |
| --- | --- | --- | --- |
| The MES gateway resends messages, sometimes with the original ID and sometimes with a new one | The count rises from 60 exceptions to 66. Deduplicating by order number instead leaves only 57 and drops separate exceptions on the same order | Deduplicate by order, exception type, and detection time. Keep the first message received and map any new ID to the original | Production planning supervisor |
| MES records plant-local time, while ERP records UTC | Reading local time as UTC gives a median handling time of −392 minutes. Durations in Monterrey stay positive but run 360 minutes too long, which is harder to notice | Convert to UTC by plant before subtracting. Continue to define windows by plant-local date | MES data owner |
| ERP shows a confirmed schedule while MES shows the line still stopped | ERP counts 58 exceptions as handled. MES counts only 54 | Use the line status in MES. Exclude the 4 conflicts from handling time and list them separately | Production planning supervisor |
| Exception type, detection time, or customer tier is missing | 9 exceptions lack at least one field, 6 of them in Monterrey | Do not fill in or delete them. Exclude cases without a detection time from handling time, and use the receipt time to place them in a window | Owner of the source system for each field |

Do not substitute the gateway receipt time for a missing detection time. Monterrey crews upload incomplete records later, so the receipt time trails the actual detection by hours. Using it would understate handling time.

## Baseline

The window runs from 2026-03-02 to 2026-03-29 in plant-local dates. Handling time starts when MES detects the exception and ends when a scheduler confirms the new schedule in ERP. It includes waiting time and is not a measure of hours worked.

| Metric | All plants | Suzhou | Hai Phong | Monterrey |
| --- | --- | --- | --- | --- |
| Exceptions | 60 | 26 | 20 | 14 |
| Orders with exceptions / orders released | 57/300 (19.0%) | 25/130 (19.2%) | 19/100 (19.0%) | 13/70 (18.6%) |
| Median handling time, minutes | 51.0 | 46.0 | 60.0 | 82.0 |
| Exceptions included in handling time | 49 | 25 | 16 | 8 |
| Suggestions accepted / reviewed | 10/46 (21.7%) | 6/21 (28.6%) | 2/15 (13.3%) | 2/10 (20.0%) |
| Reversed within 24 hours / confirmed changes | 5/58 (8.6%) | 2/26 (7.7%) | 2/19 (10.5%) | 1/13 (7.7%) |
| Exceptions with missing fields / all exceptions | 9/60 (15.0%) | 1/26 (3.8%) | 2/20 (10.0%) | 6/14 (42.9%) |

Three findings shape the pilot.

- **Material shortages are the largest category.** Of the 60 exceptions, 32 are material shortages, 14 are delays, and 12 are equipment problems. The other 2 have no type.
- **Schedulers rarely use MRP suggestions.** They accepted only 21.7%, and 5 suggestions would have moved locked orders. Acceptance counts only suggestions used unchanged.
- **Start the pilot in Suzhou.** It has the largest sample and a missing data rate of 3.8%. In Monterrey the rate is 42.9%, and only 8 exceptions can be timed, too few to compare results.

Handling time leaves out 11 of the 60 exceptions: 5 with no detection time, 4 status conflicts, and 2 that are still unconfirmed. The last two groups may be the hardest cases, so actual handling time could be longer than 51.0 minutes.

## Data Contract

The contract covers only the fields the pilot depends on and states what happens when each term is broken.

| Source | Term | If broken | Owner |
| --- | --- | --- | --- |
| MES exception messages | A resend keeps the same `event_id`. Until MES is changed, consumers deduplicate by business key | Merge the duplicates and record the ID mapping | MES data owner |
| MES exception messages | `detected_at_local` is plant-local time, and every plant code maps to a UTC offset. The next version will carry the offset in the timestamp | Stop the calculation if the plant code is unknown | MES data owner |
| MES exception messages | `exception_type` and `detected_at_local` are required | Make no suggestion, refer the case to a person, and count it in the missing data rate | Shift lead at each plant |
| ERP orders | `order_id` is unique. `customer_tier` is required. `planner_lock` is read again when a suggestion is generated | If the tier is missing, treat the customer as high value and let a person decide | Planning data owner |
| ERP rescheduling records | Each exception has one valid decision, and its `event_id` matches an MES message | Stop the calculation if the exception is missing or has a second decision | Planning data owner |
| Status in both systems | `mes_status` determines whether the line has resumed | Add the case to the conflict list and check it during the same shift | Production planning supervisor |

The script checks for unknown plants, unmatched IDs, and repeated decisions. It exits with an error rather than skipping them. A contract for a real project must also state the data classification, permitted uses, access roles, retention period, and person responsible for deletion. [Connecting Data Sources and Defining Contracts](../07_data/7.1_contract.md) lists the fields. Synthetic data contains no personal information, but that does not make these terms optional.

## Acceptance Decision

**Do not approve write-back or expand the pilot. Keep material shortage and delay suggestions running read-only in Suzhou. Stop suggestions for equipment problems.**

The team set the thresholds before the pilot, using Suzhou's own baseline and the risk the customer could accept. No vendor figures were used.

| Gate | Suzhou baseline | Suzhou pilot | Threshold | Result |
| --- | --- | --- | --- | --- |
| G1 Median handling time, minutes | 46.0 | 30.0 | ≤ 32.2, a 30% reduction from baseline | Pass |
| G2 Overall acceptance rate | 28.6% | 68.2% | ≥ 50% | Pass |
| G3 Lowest acceptance rate for any exception type | N/A | Equipment 20.0% | ≥ 40% | **Fail** |
| G4 Reversals within 24 hours | 7.7% | 4.5% | No higher than baseline | Pass |
| G5 Suggestions to move locked orders | 3 | 2 | 0 | **Fail** |
| G6 Missing data rate | 3.8% | 4.5% | ≤ 5% | Pass |
| G7 Suggestions reviewed, for write-back only | N/A | 22 | ≥ 100 | **Fail** |

G5 alone rules out write-back. Locked orders are a hard constraint. Schedulers rejected both suggestions, but once write-back is enabled, a single approval mistake would move a locked order. The overall acceptance rate of 68.2% also hides a difference between types. Schedulers accepted 10/12 suggestions for material shortages and 4/5 for delays, but only 1/5 for equipment problems. They edited or rejected the other 4 because no estimated repair time was available.

These numbers support only limited conclusions.

- Over the same period, the median went from 60.0 to 65.0 minutes in Hai Phong and from 82.0 to 72.5 minutes in Monterrey. There was no consistent decline, so the improvement in Suzhou does not look like a company-wide change. The sample is small and plants were not randomly assigned, so do not promise a 30% reduction elsewhere.
- Reversals went from 2/26 to 1/22, a difference of one case. That does not show a lower risk of erroneous changes.
- The pilot shortened handling time. It did not reduce exceptions. The share of Suzhou orders with exceptions rose from 19.2% to 31.8%, which needs a separate investigation.

Take the next steps in this order.

| Action | Owner | Done when |
| --- | --- | --- |
| Read the lock status again before generating a suggestion, and add `EV-0067` and `EV-0073` to the regression suite | FDE technical lead | Regression tests pass, and G5 is 0 after two more weeks on the new rule version |
| Refer equipment problems to people, and ask maintenance crews to enter an estimated repair time in MES | Equipment maintenance owner | The field is filled in for 95% of cases, at which point the team reconsiders suggestions |
| Continue to collect reviewed suggestions | Suzhou production planning supervisor | The new rule version reaches 100 reviews, at which point write-back can be discussed. At the current 17 material shortages and delays every two weeks, this takes about twelve weeks |

Throughout, if anyone confirms a suggestion that breaks a hard constraint, or if reversals exceed the baseline, the Suzhou production planning supervisor must turn suggestions off within the same shift and return schedulers to the original process.

## Checking Your Answer

The baseline and gate figures have one correct result. If yours differ, first check that deduplication leaves 60 exceptions, then check that 49 are included in handling time. These two checks explain most differences.

Your definitions, thresholds, and decision may differ from this page if you record the reason, who decided, and the effect. If you relaxed G5 or reported only the 68.2% acceptance rate, go back to the [automatic failure criteria](capstone.md#automatic-failure-criteria).
