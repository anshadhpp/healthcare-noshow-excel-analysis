# Data Dictionary

| Column | Type | Description |
|---|---|---|
| PatientId | Text | Anonymised patient ID (stored as text) |
| AppointmentID | Number | Unique appointment ID |
| Gender | F / M | Patient gender |
| ScheduledDate | Date | Day the appointment was booked |
| AppointmentDate | Date | Day of the appointment |
| Age | Number | Patient age in years |
| Neighbourhood | Text | Clinic neighbourhood |
| Scholarship | 0/1 | Enrolled in a welfare programme |
| Hypertension | 0/1 | Patient has hypertension |
| Diabetes | 0/1 | Patient has diabetes |
| Alcoholism | 0/1 | Patient has alcoholism |
| Handicap | 0-4 | Number/level of disabilities |
| SMS_received | 0/1 | Reminder SMS sent |
| No_show | Yes/No | Yes = patient did not attend |
| WaitDays | Formula | AppointmentDate - ScheduledDate |
| AgeGroup | Formula | 0-12, 13-17, 18-35, 36-55, 56+ |
| DQ_Flag | Formula | OK / Negative age / Age over 100 / Appt before booking |
| Weekday | Formula | Day name of the appointment |
