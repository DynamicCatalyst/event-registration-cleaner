# Event Registration Cleaner

A Python practice project using ten fictional registrations for two workshops.
It runs on Python 3.10+ with the standard library.

## Run

From this folder, run `python3 clean.py`. On Windows use `py clean.py`.
To use a different practice CSV, run `python3 clean.py other.csv` with columns
named name, email and event. The script replaces the two output CSVs on each run.

- signups.csv is the original sample.
- registrations.csv retains every row, its source row number, a status and a reason.
- event_totals.csv groups ready and flagged entries by event.
- Registration_Example.xlsx is an Excel example based on the included data.
  The workbook has a filter and COUNTIF formulas. To refresh the example after
  editing the ten sample records, paste the new CSV values into A2:F11.
  The Python script produces CSV files, while the workbook is a separate example.

## How to demonstrate it

Filter the workbook to Review. Two sign-ups have a missing name or email,
one has a malformed email and one repeats an earlier registration. All ten
records are retained. Six are ready and four need attention.

The script trims whitespace and lowercases emails before comparing records.
It uses a set of (email, event) pairs to flag repeated sign-ups. A participant
can register for multiple events. The first complete entry counts as ready,
and each subsequent match is kept for review. A format check cannot verify
that an email address actually exists.

For practice, correct the malformed address in signups.csv and run the script
again. Check that Excel Lab now has four ready records. Compare the event
totals with the source row count. Try adding an extra validation rule of your own.
