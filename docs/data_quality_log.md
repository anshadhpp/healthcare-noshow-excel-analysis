# Data Quality Log

| # | Issue | Records | Action |
|---|---|---|---|
| 1 | Negative age | 1 | Flagged, kept, report to data owner |
| 2 | Age over 100 | 7 | Flagged, kept, verify with source |
| 3 | Appointment date before booking date | 5 | Flagged, kept, likely date-entry error |
| 4 | Age = 0 | 3,539 | Not flagged (may be infants); confirm with data owner |
| 5 | Timestamps stored as text | All | Converted to dates |
| 6 | Column name typos | 3 columns | Renamed |
| 7 | PatientId in scientific notation risk | All | Stored as text |
| 8 | Records identical except AppointmentID | 1,199 (581 groups) | Flagged for review, see duplicate checks |
| 9 | Same patient and day with conflicting No_show | 1,341 patient-days | Flagged for review |

Principle followed: never silently delete records; flag, document and report.
