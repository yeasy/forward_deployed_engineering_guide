# Capstone Data

[中文](README.md)

Every order, plant record, and decision here is **synthetic**. The data was written for the [Capstone Project](../../en/appendix/capstone.md). It comes from no customer and says nothing about industry norms. Calculate your own baseline first, then check it against the [Worked Answer](../../en/appendix/capstone_answer.md).

## Running the Script

You need Python 3.10 or later and no third-party packages. From the repository root, run:

```bash
python3 examples/capstone/baseline.py
python3 examples/capstone/baseline.py --json
```

The first command prints summary tables. The second prints every numerator, denominator, and ratio. The script already contains the rules for duplicates, time zones, and status conflicts, so read only the field descriptions below if you want to work through the exercise yourself.

## Scenario and Windows

The data covers one production line at each of three plants: Suzhou (`SZ`, UTC+8), Hai Phong (`HP`, UTC+7), and Monterrey (`MTY`, UTC−6). None of them observes daylight saving time. Windows use plant-local dates and include both end dates.

| Window | Dates | Source of suggestions |
| --- | --- | --- |
| Baseline, `baseline` | 2026-03-02 to 2026-03-29 | Rescheduling messages from the ERP system's MRP module |
| Pilot, `pilot` | 2026-04-06 to 2026-04-19 | Pilot rules in Suzhou, MRP at the other two plants |

The week between the windows was used for deployment. Its records remain in the export but belong to neither window.

`pilot` covers the whole window. In Suzhou, G1–G4 and G7 count only suggestions from `PILOT` for the agreed exception types on `rules-0.3` (`pilot_sz_rules`). The `pilot_sz_scope` section counts other sources, other versions, missing versions, and out-of-scope types separately. Set `PILOT_VERSION` and `PILOT_TYPES` before each trial. Each new version needs its own reviews.

G5 and G6 cover all Suzhou exceptions in the window. A gate marked `INSUFFICIENT` blocks writeback while the other gates still run. The script compares raw counts and rounds percentages only for display.

## Files

`data/erp_orders.csv` has one row per order.

| Field | Meaning |
| --- | --- |
| `order_id`, `plant` | Order number and plant |
| `order_type` | `STANDARD` or `RUSH` |
| `customer_tier` | Customer tier. `A` marks a high-value customer |
| `planner_lock` | `Y` means locked and `N` means unlocked. Blank or invalid values count as missing and require manual review |
| `released_at_utc` | Release time in UTC |

`data/mes_exceptions.csv` has one row per exception message received by the gateway.

| Field | Meaning |
| --- | --- |
| `event_id`, `order_id`, `plant` | Message ID, order number, and plant |
| `exception_type` | `MATERIAL` shortage, `DELAY`, or `EQUIPMENT` problem |
| `detected_at_local` | Plant-local time when the line detected the exception, with no time zone |
| `received_at_utc` | Time the gateway received the message, in UTC |
| `mes_status` | Line status at export. `RESUMED` or still on `HOLD` |

`data/erp_replans.csv` has one row per rescheduling decision.

| Field | Meaning |
| --- | --- |
| `replan_id`, `event_id` | Rescheduling ID and the exception message it answers |
| `suggestion_source`, `rule_version` | Source of the suggestion (`MRP`, `PILOT`, or `NONE` when there was no suggestion) and rule version |
| `suggested_action` | `MOVE` the order or `HOLD_SLOT` to keep the current schedule. Leave blank only for source `NONE` with no rule version, decision, or reason. A missing or invalid action on a locked order blocks G5 and requires manual review |
| `decision` | The scheduler's review: `ACCEPTED` as is, `EDITED` before use, or `REJECTED`. Blank means no review |
| `reason` | Why the suggestion was edited or rejected: `STALE_STOCK` (out-of-date inventory data), `LOCKED_ORDER`, `NO_REPAIR_ETA` (no estimated repair time), or `CUSTOMER_PRIORITY` (conflict with customer priority) |
| `confirmed_at_utc` | Time the scheduler confirmed the new schedule in ERP, in UTC |
| `erp_status` | `CONFIRMED` or `OPEN` |
| `reverted_24h` | `Y` means the change was reversed within 24 hours of confirmation |
