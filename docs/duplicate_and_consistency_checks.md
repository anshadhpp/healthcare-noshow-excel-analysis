# Duplicate and Demographic-Consistency Checks

Purpose: test whether the same patient or booking appears more than once, and whether a patient's demographics stay consistent across visits. These are the building blocks of patient-record matching and deduplication.

**Scope and honesty note:** this dataset has no names, dates of birth or addresses, so it cannot test true master-patient-index matching. It tests ID-level duplicates, field-level duplicates, and demographic consistency per patient.

## Results (110,527 records, 62,299 patients)
| # | Check | Result | Status |
|---|---|---|---|
| 1 | Duplicate AppointmentIDs | 0 | Pass |
| 2 | Records identical on every field except AppointmentID | 1,199 records (581 groups, 618 extra copies) | Review |
| 3 | Patient-days with 2+ bookings | 7,481 (16,200 records) | Review |
| 4 | ...with conflicting No_show outcome | 1,341 | Review |
| 5 | Patients with more than one Gender | 0 | Pass |
| 6 | Patients with more than one Neighbourhood | 0 | Pass |
| 7 | Age differs by more than 1 year across visits | 0 (1,168 differ by exactly 1 year) | Pass |
| 8 | Changing Hypertension / Diabetes / Alcoholism / Scholarship / Handicap flags | 0 | Pass |
| 9 | Under-18 records with Alcoholism flag | 24 | Review |

## Interpretation
- **Likely double-entry:** in 576 of the 581 duplicate groups the AppointmentIDs are consecutive (for example 5650755 and 5650756), which is what a double-submitted booking looks like. This is a hypothesis; confirming the cause needs the source system.
- **Multiple bookings on one day** are not automatically duplicates. A service or department field would be needed to separate legitimate visits from duplicates.
- **1,341 same-day conflicts** (marked both attended and missed) are genuine inconsistencies, since a patient cannot both attend and miss the same appointment.
- **Demographics are clean:** no patient changes gender or neighbourhood, and chronic-condition flags do not flip between visits.

## Recommended handling (survivorship in plain terms)
When two records describe the same booking, keep one "golden" record:
1. Prefer the record with the latest, most complete information.
2. If outcomes conflict, prefer the one confirmed by the clinic (needs data owner input).
3. Log which record was kept and why. Do not delete the others silently.

## Suspected duplicates list
[`suspected_duplicate_bookings.csv`](suspected_duplicate_bookings.csv) lists all 1,199 records with a `GroupSize` column.

## How the checks were run
Reproduction steps for Excel are on the **Duplicate Audit** sheet of the workbook. The pandas script in `/verification` independently confirms every number.
