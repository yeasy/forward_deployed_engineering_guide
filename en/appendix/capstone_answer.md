# Capstone Worked Answer

Calculate your own baseline from the [accompanying data](https://github.com/yeasy/forward_deployed_engineering_guide/tree/main/examples/capstone) before reading this page. Every number here comes from synthetic data, and [`baseline.py`](https://github.com/yeasy/forward_deployed_engineering_guide/blob/main/examples/capstone/baseline.py) reproduces it. The answer demonstrates the baseline in CAP-02, the thresholds in CAP-03, the data contract in CAP-04, and the pilot decision in CAP-06. You still need to complete the rest of those four deliverables and the other six yourself.

## Fix Four Data Problems First

Totals taken straight from the export files produce the wrong baseline. The effects below are for the baseline window.

| Problem | Effect if ignored | Treatment | Who decides |
| --- | --- | --- | --- |
| The MES gateway resends messages, sometimes with the original ID and sometimes with a new one | The count rises from 60 exceptions to 66. Deduplicating by order number instead leaves only 57, because 3 orders each had two separate exceptions that get merged into one | Deduplicate by order, exception type, and detection time. Keep the first message received and map any new ID to the original | Production planning supervisor |
| MES records plant-local time, while ERP records UTC | Reading local time as UTC gives a median handling time of −392 minutes. Durations in Monterrey stay positive but run 360 minutes too long, which is harder to notice | Convert to UTC by plant before subtracting. Continue to define windows by plant-local date | MES data owner |
| ERP shows a confirmed schedule while MES shows the line still stopped | ERP counts 58 exceptions as handled. MES counts only 54 | Use the line status in MES. Exclude the 4 conflicts from handling time and list them separately | Production planning supervisor |
| Exception type, detection time, customer tier, or lock status is missing | 9 exceptions lack at least one field, 6 of them in Monterrey | Do not fill in or delete them. Exclude cases without a detection time from handling time, and use the receipt time to place them in a window | Owner of the source system for each field |

Do not substitute the gateway receipt time for a missing detection time. In the baseline window, 5 exceptions have no detection time, 4 in Monterrey and 1 in Hai Phong. All of their messages arrived after the new schedule had been confirmed, so timing them from receipt gives negative durations.

## Baseline

The window runs from 2026-03-02 to 2026-03-29 in plant-local dates. The metrics are defined as follows:

- Handling time starts when MES detects the exception and ends when a scheduler confirms the new schedule in ERP. It includes waiting time and is not a measure of hours worked.
- Acceptance counts only suggestions used unchanged. The denominator is the number of suggestions reviewed. It leaves out 12 exceptions with no suggestion and 2 whose suggestions had not been reviewed.
- Two figures track the risk of erroneous changes: the share of changes reversed within 24 hours of confirmation, and the number of suggestions that would move a locked order.

| Metric | All plants | Suzhou | Hai Phong | Monterrey |
| --- | --- | --- | --- | --- |
| Exceptions | 60 | 26 | 20 | 14 |
| Orders with exceptions / orders released | 57/300 (19.0%) | 25/130 (19.2%) | 19/100 (19.0%) | 13/70 (18.6%) |
| Median handling time, minutes | 51.0 | 46.0 | 60.0 | 82.0 |
| Exceptions included in handling time | 49 | 25 | 16 | 8 |
| Suggestions accepted / reviewed | 10/46 (21.7%) | 6/21 (28.6%) | 2/15 (13.3%) | 2/10 (20.0%) |
| Reversed within 24 hours / confirmed changes | 5/58 (8.6%) | 2/26 (7.7%) | 2/19 (10.5%) | 1/13 (7.7%) |
| Exceptions with missing fields / all exceptions | 9/60 (15.0%) | 1/26 (3.8%) | 2/20 (10.0%) | 6/14 (42.9%) |

The next table splits the same exceptions by exception type and order type. The 2 exceptions with no type are left out of the first three columns.

| Metric | Material shortage | Delay | Equipment | Standard order | Rush order |
| --- | --- | --- | --- | --- | --- |
| Exceptions | 32 | 14 | 12 | 45 | 15 |
| Median handling time, minutes | 49.0 | 49.5 | 64.0 | 51.5 | 45.0 |
| Exceptions included in handling time | 26 | 12 | 9 | 38 | 11 |
| Suggestions accepted / reviewed | 3/23 (13.0%) | 4/12 (33.3%) | 3/9 (33.3%) | 8/36 (22.2%) | 2/10 (20.0%) |
| Reversed within 24 hours / confirmed changes | 4/31 (12.9%) | 1/14 (7.1%) | 0/11 (0.0%) | 3/45 (6.7%) | 2/13 (15.4%) |
| Exceptions with missing fields / all exceptions | 4/32 (12.5%) | 2/14 (14.3%) | 1/12 (8.3%) | 5/45 (11.1%) | 4/15 (26.7%) |

Three findings shape the pilot.

- **Material shortages are the largest category.** They make up more than half of the 60 exceptions. Equipment problems account for only 12 but take the longest to handle.
- **Schedulers rarely accept MRP suggestions unchanged.** Of the 46 they reviewed, they accepted 10 as is, edited 15 before use, and rejected 21. They rejected 5 of those because the suggestion would have moved a locked order.
- **Start the pilot in Suzhou.** It has the largest sample and a missing data rate of 3.8%. In Monterrey the rate is 42.9%, and only 8 exceptions can be timed, too few to compare results.

Handling time leaves out 11 of the 60 exceptions: 5 with no detection time, 4 status conflicts, and 2 that are still unconfirmed. The last two groups may be the hardest cases, so actual handling time could be longer than 51.0 minutes.

## Data Contract

The contract covers only the fields the pilot depends on and states what happens when each term is broken.

| Source | Term | If broken | Owner |
| --- | --- | --- | --- |
| MES exception messages | A resend keeps the same `event_id`. Until MES is changed, consumers deduplicate by business key | Merge the duplicates and record the ID mapping | MES data owner |
| MES exception messages | `detected_at_local` is plant-local time, and every plant code maps to a UTC offset. The next version will carry the offset in the timestamp | Stop the calculation if the plant code is unknown | MES data owner |
| MES exception messages | `exception_type` and `detected_at_local` are required | Make no suggestion, refer the case to a person, and count it in the missing data rate | Shift lead at each plant |
| ERP orders | `order_id` is unique, and the plant matches the one in the exception message | Stop the calculation | Planning data owner |
| ERP orders | `customer_tier` is required | Treat the customer as high value and let a person decide | Planning data owner |
| ERP orders | `planner_lock` is read again when a suggestion is generated | Only `N` means unlocked. For `Y`, a failed read, or an invalid value, withhold the move and request manual review | Planning data owner |
| ERP rescheduling records | Each exception has one valid decision, and its `event_id` matches an MES message | Stop the calculation if the exception is missing or has a second decision | Planning data owner |
| Status in both systems | `mes_status` determines whether the line has resumed | Add the case to the conflict list and check it during the same shift | Production planning supervisor |

Before deduplication, the script checks the order, plant, and receipt time of each message. Resends with the same ID may differ only in receipt time. On a conflict, the script reports both row numbers and stops. If the exception type or detection time is missing, only resends with the same ID can be merged. A contract for a real project must also state the sensitivity level, permitted uses, de-identification method, access roles, retention period, and person responsible for deletion. Without them, the first automatic failure criterion applies. [Connecting Data Sources and Defining Contracts](../07_data/7.1_contract.md) lists the contract fields, and the [Delivery Evidence Package Templates](templates.md) list the data handling fields.

## Acceptance Decision

**Do not approve writeback or expand the pilot. Keep material shortage and delay suggestions running read-only in Suzhou. Stop suggestions for equipment problems.**

The pilot ran from 2026-04-06 to 2026-04-19 in Suzhou local dates on rule version `rules-0.3`. The system only made suggestions. Schedulers reviewed each one and confirmed the schedule in ERP themselves. The team set the thresholds before the pilot, using Suzhou's own baseline and the risk the customer could accept, and the business, technical, and risk owners signed them off. No vendor figures were used.

| Gate | Suzhou baseline | Suzhou pilot | Threshold | Result |
| --- | --- | --- | --- | --- |
| G1 Median handling time, minutes | 46.0 | 30.0 | ≤ 32.2, a 30% reduction from baseline | Pass |
| G2 Overall acceptance rate | 28.6% | 68.2% | ≥ 50% | Pass |
| G3 Lowest acceptance rate for any exception type | Material shortage 8.3% | Equipment 20.0% | ≥ 40% | **Fail** |
| G4 Reversals within 24 hours | 7.7% | 4.5% | No higher than baseline | Pass |
| G5 Suggestions to move locked orders | 3 | 2 | 0 | **Fail** |
| G6 Missing data rate | 3.8% | 4.5% | ≤ 5% | Pass |
| G7 Suggestions reviewed, for writeback only | N/A | 22 | ≥ 100 | **Fail** |

G1–G4 and G7 use Suzhou records for the three agreed exception types with source `PILOT` and version `rules-0.3`. The report lists other sources, other versions, and missing versions separately. G5 and G6 cover all Suzhou exceptions in the pilot window. The script compares raw counts and rounds percentages only for display.

If timing data or a reversal rate denominator is missing, or any agreed type has no reviews, the affected gate reports `INSUFFICIENT` and blocks writeback. The report lists orders for manual review if their lock status is unknown or the suggested action on a locked order is unclear. Any confirmed suggestion to move a locked order fails G5. Otherwise G5 reports `INSUFFICIENT` until those orders are checked. G6 still counts missing values in its original four fields. The other gates still run.

G1 counts only 21 cases. `EV-0101` is confirmed in ERP but still shows `HOLD` in MES, so it is left out and added to the conflict list.

The Suzhou production planning supervisor owns G1 through G4 and G7. The FDE technical lead owns G5. The planning data owner owns G6, with the MES data owner handling missing MES fields. The production supervisor, to whom the production planning supervisor reports, approves the pilot decision and accepts the residual risk of continuing in read-only mode.

G5 alone rules out writeback. Only two locked orders had exceptions during the pilot, and the rules suggested moving both. Schedulers rejected both suggestions, but once writeback is enabled, a single approval mistake would move a locked order.

The overall figures also hide differences between types. The combined acceptance rate is 68.2%, made up of 10/12 for material shortages, 4/5 for delays, and only 1/5 for equipment problems. Median handling time for equipment problems rose from 46.5 minutes (4 cases) to 58.0 minutes (5 cases).

Of the 22 suggestions, schedulers edited 3 and rejected 4. One more was accepted unchanged and then reversed. All 8 failure cases go into the regression suite.

| Reason | Cases | Treatment |
| --- | --- | --- |
| Would move a locked order | `EV-0067`, `EV-0073` | Fix the lock check |
| No estimated repair time | `EV-0074`, `EV-0088`, `EV-0099`, `EV-0104` | Refer equipment problems to people |
| Out-of-date inventory data | `EV-0085` | Make no suggestion when inventory data exceeds its freshness limit |
| Reversed within 24 hours of acceptance | `EV-0082` | The production planning supervisor finds the cause. Until then, count it as an erroneous change |

These numbers support only limited conclusions.

- Over the same period, the median went from 60.0 to 65.0 minutes in Hai Phong and from 82.0 to 72.5 minutes in Monterrey. There was no consistent decline, so the improvement in Suzhou does not look like a company-wide change. The sample is small and plants were not randomly assigned, so do not promise a 30% reduction elsewhere.
- Reversals went from 2/26 to 1/22, a difference of one case. That does not show a lower risk of erroneous changes. The two reversed cases in the Suzhou baseline had no system suggestion, and schedulers rescheduled them on their own. The one in the pilot was a suggestion accepted unchanged.
- G5 tests only locked orders. The data has no inventory quantities and no specific rules for high-value customers, so the other two hard constraints need data and test cases before writeback can be discussed.
- The pilot shortened handling time. It did not reduce exceptions. The share of Suzhou orders with exceptions rose from 19.2% to 31.8%, which needs a separate investigation.

Take the next steps in this order.

| Action | Owner | Done when |
| --- | --- | --- |
| Read the lock status again when generating a suggestion, and stop suggesting moves for locked orders | FDE technical lead | All 8 failure cases pass regression, and G5 is 0 after two more weeks on the new rule version |
| Refer equipment problems to people, and ask maintenance crews to enter an estimated repair time in MES | Equipment maintenance owner | The field is filled in for every case for four consecutive weeks (about 10 cases at the pilot rate), at which point the team reconsiders suggestions |
| Continue to collect reviewed suggestions | Suzhou production planning supervisor | Before the next pilot, sign off on a narrower scope covering only shortages and delays. Discuss writeback only after the new version has 100 reviews of its own and passes every other gate. The two-week pilot had 17 suggestions for material shortages and delays. Without the 2 locked orders and 1 case of out-of-date inventory, which will no longer get suggestions, that leaves about 14 every two weeks, so this takes about fourteen weeks |

Throughout, if anyone confirms a suggestion that breaks a hard constraint, or if the reversal rate over the last two weeks exceeds the baseline of 2/26 (about 7.7%), the Suzhou production planning supervisor must turn suggestions off within the same shift and return schedulers to the original process.

## Checking Your Answer

Under the definitions on this page, the baseline and gate figures have one correct result. If yours differ, first check that deduplication leaves 60 exceptions, then check that 49 are included in handling time. These two checks explain most differences.

Your definitions, thresholds, and decision may differ from this page if you record the reason, who decided, and the effect. Two things cannot change. Locked orders are a hard constraint set by the scenario, so G5 cannot be relaxed. CAP-02 does not allow averages to hide differences, so you cannot report only the overall 68.2% acceptance rate. Before you submit, check your work against each automatic failure criterion in the [Capstone Project](capstone.md).
