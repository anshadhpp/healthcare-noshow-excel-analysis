"""Independent check of the Excel audit results (pandas). Re-run on healthcare_noshows.csv in /data."""
import pandas as pd
d = pd.read_csv('data/healthcare_noshows.csv')
d['Appt'] = pd.to_datetime(d.AppointmentDay).dt.tz_localize(None).dt.normalize()
d['Sched'] = pd.to_datetime(d.ScheduledDay).dt.tz_localize(None).dt.normalize()
cols = [c for c in d.columns if c not in ['AppointmentID', 'Appt', 'Sched']]

print('Records:', len(d), '| Patients:', d.PatientId.nunique())
print('Duplicate AppointmentIDs:', d.AppointmentID.duplicated().sum())

ex = d[d.duplicated(subset=cols, keep=False)].sort_values(cols)
print('Records identical on every field except AppointmentID:', len(ex),
      '| extra copies:', d.duplicated(subset=cols).sum())

g = d.groupby(['PatientId', 'Appt'])
sz = g.size()
print('Patient-days with 2+ bookings:', (sz > 1).sum(), '| rows involved:', sz[sz > 1].sum())
print('...of which conflicting No-show outcome:',
      (d[d.duplicated(['PatientId', 'Appt'], keep=False)].groupby(['PatientId', 'Appt'])['No-show'].nunique() > 1).sum())

p = d.groupby('PatientId')
print('Patients with >1 gender:', (p.Gender.nunique() > 1).sum())
print('Patients with >1 neighbourhood:', (p.Neighbourhood.nunique() > 1).sum())
print('Patients whose age differs by more than 1 year:', ((p.Age.max() - p.Age.min()) > 1).sum())
print('Patients whose age differs by exactly 1 year:', ((p.Age.max() - p.Age.min()) == 1).sum())
for c in ['Hipertension', 'Diabetes', 'Alcoholism', 'Scholarship', 'Handcap']:
    print(f'Patients with changing {c}:', (p[c].nunique() > 1).sum())
print('Under-18 with Alcoholism=1:', ((d.Age.between(0, 17)) & (d.Alcoholism == 1)).sum())
