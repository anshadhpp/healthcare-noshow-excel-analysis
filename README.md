# Healthcare Appointment No-Show Analysis (Advanced Excel)

An end-to-end Excel analysis of **110,527 medical appointments** to understand why about **1 in 5 patients miss their appointment**. The project covers data cleaning, a data quality audit, KPI reporting and a dashboard, mirroring the data collection, quality-audit and reporting tasks of a health-centre data analyst.

**Tools:** Microsoft Excel (COUNTIFS/SUMIFS/AVERAGEIFS, nested IF, PivotTables, slicers, charts, conditional formatting); Python (pandas) used only to independently verify the audit counts

---

## Business question
Missed appointments waste clinic capacity and delay care for other patients. Which patients and booking patterns are linked to no-shows, and what could a health centre do about it?

## Key findings
| Finding | Evidence |
|---|---|
| Overall no-show rate is about **20.2%** | 22,319 of 110,527 appointments |
| **Booking lead time is the strongest pattern** | Same-day appointments: 4.6% no-show. Booked 15+ days ahead: 32.7% |
| Younger patients miss more | Ages 13-17: 26.6%. Ages 56+: 15.6% |
| Patients who got an SMS missed *more* overall (27.6% vs 16.7%), but this reverses once wait time is controlled | SMS patients wait 19 days on average vs 6 for others. Within each wait band they miss less (15-30 days: 29.8% vs 36.9%) |
| Gender makes almost no difference | Female 20.3%, Male 20.0% |

## Recommendations
1. Offer more same-day / short-lead slots, since waiting is the main driver.
2. Send reminders to long-lead bookings and test whether they reduce no-shows.
3. Target outreach at the 13-35 age group.
4. Add a duplicate-booking check at entry (see duplicate checks below) and fix data entry at source.

## Data quality audit
13 records were flagged and kept for review rather than deleted:
- 1 negative age
- 7 ages over 100
- 5 appointments dated before the booking date

Also found 3,539 records with age 0 (possible newborns or entry errors, needs the data owner to confirm). Full log: [`docs/data_quality_log.md`](docs/data_quality_log.md)

### Duplicate and consistency checks
- 0 duplicate AppointmentIDs, but **1,199 records (581 groups) are identical on every field except AppointmentID**. In 576 of those groups the IDs are consecutive, suggesting double-entry at booking.
- 7,481 patient-days have 2+ bookings, and **1,341 of them have conflicting attended/missed outcomes**.
- 0 of 62,299 patients change gender or neighbourhood across visits, and chronic-condition flags are stable.
- Details, handling approach and the suspected-duplicates list: [`docs/duplicate_and_consistency_checks.md`](docs/duplicate_and_consistency_checks.md)

## Workbook structure (`excel/Healthcare_NoShow_Analysis.xlsx`)
| Sheet | Contents |
|---|---|
| Start Here | Method and legend |
| Dashboard | KPI cards, 6 charts with an overall-average benchmark line, and formula-driven key insights |
| Summary | No-show rate by gender, age group, weekday, wait band, condition and top 10 neighbourhoods |
| DQ Audit | Formula-driven quality checks |
| Pivot | PivotTable of no-show rate by age group with Gender and Neighbourhood slicers |
| Duplicate Audit | Duplicate and demographic-consistency results with Excel reproduction steps |
| Formula Lab | Formula reference used in the project |
| Data | Cleaned data with helper columns: `WaitDays`, `AgeGroup`, `DQ_Flag`, `Weekday` |

## Screenshots
![Dashboard](images/dashboard.png)
![PivotTable](images/pivot.png)

## Cleaning steps
1. Converted ISO text timestamps to real Excel dates.
2. Fixed header typos (`Hipertension`, `Handcap`, `No-show`).
3. Stored `PatientId` as text to avoid scientific-notation corruption.
4. Added `WaitDays`, `AgeGroup`, `DQ_Flag`, `Weekday` helper columns.

## Data source
Public ["Medical Appointment No Shows" dataset on Kaggle](https://www.kaggle.com/datasets/joniarroba/noshowappointments) (public hospitals in Vitória, Brazil, Apr-Jun 2016). The raw CSV is not committed; see [`data/README.md`](data/README.md). The data is anonymised and used here for learning and portfolio purposes only.

## Limitations
- No names, dates of birth or addresses, so true patient-matching (MPI) cannot be tested.
- Only 6 weeks of data, so no seasonal or quarterly trend.
- Correlation is not causation (see the SMS finding).
- Brazilian public clinic data, so patterns may differ in Qatar's PHCC health centres.

## How to use
1. Download the workbook from `/excel`.
2. Open the **Dashboard** sheet first.
3. Click any cell in **Summary** or **DQ Audit** to see the formula behind it.
4. Optional: to re-run the pandas verification, install Python with pandas, place the Kaggle CSV at `data/healthcare_noshows.csv`, and run `python verification/duplicate_and_consistency_checks.py`.

## Repo contents
- `excel/` workbook, `docs/` data dictionary, quality log and duplicate checks, `verification/` pandas script that re-checks the audit numbers

## Author
**Anshad** | Aspiring Data Analyst | Doha, Qatar | [LinkedIn](https://www.linkedin.com/in/YOUR-PROFILE)
