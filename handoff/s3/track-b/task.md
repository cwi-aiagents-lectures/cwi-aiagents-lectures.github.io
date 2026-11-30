# Track B. Reproduce Table 2 of a small lake survey

This is an invented exercise for the course "AI Agents in Practice" (CWI, 2026). The data and the report are invented.

## The situation

A colleague measured water temperature at three sites of a lake, once a week from June to September 2025. The report shows the result as Table 2 below. You received the data file and the script that made the table. When you run the script, you do not get Table 2. Your job is to find out why, fix the script, and reproduce Table 2 exactly.

## Files

- `data.csv`. The logger export. One row per sample.
- `analysis.py`. The script that made Table 2. Run it with `python3 analysis.py`.
- `task.md`. This file.

## Data dictionary

| Column | Meaning |
|---|---|
| `sample_id` | ID of the sample. Each sample has exactly one ID. |
| `site` | `North`, `Harbour` or `Reed`. |
| `date` | Date of the measurement, `YYYY-MM-DD`. |
| `temperature` | Water temperature, in the unit given in `unit`. The logger writes `-999` when the sensor fails. |
| `unit` | `C` (degrees Celsius) or `F` (degrees Fahrenheit). The Harbour site used a borrowed logger for part of July and August, and that logger records in Fahrenheit. |

## Target: Table 2 of the report

Mean water temperature per site, in degrees Celsius. `n` is the number of valid samples. Each sample counts once. The `all` row is the mean over all valid samples, not the mean of the three site means. Means are computed from unrounded values and rounded to two decimals only for the table.

| site | n | mean (°C) |
|---|---|---|
| Harbour | 16 | 20.02 |
| North | 18 | 18.27 |
| Reed | 17 | 19.24 |
| all | 51 | 19.14 |

## What done looks like

- `python3 analysis.py` runs from any folder and prints Table 2 exactly as above.
- Every fix is justified by the data dictionary or by the data itself. A fix that only makes the numbers match is not a fix.
- The script has small tests with Python's built-in `unittest` (no installs), in `test_analysis.py`. Run from inside the folder, `python3 -m unittest -v` passes.
- The script checks its input and stops with a clear message on a value it does not understand, for example an unknown unit.
- The original script is kept as `analysis_original.py`, so the change can be read with `diff -u analysis_original.py analysis.py`.

## Checklist for the verifier

The verifier reads only the files, never the writer's notes. For each item, answer OK, PROBLEM (say what) or COULD NOT CHECK.

1. Inside the folder, run `python3 -m unittest -v` and `python3 analysis.py` yourself. From the parent folder, run `python3 -m unittest discover -s s3-workflow -v` and `python3 s3-workflow/analysis.py`. Do the tests pass, and do both runs print Table 2 exactly?
2. Read `diff -u analysis_original.py analysis.py`. For every change, which line of the data dictionary or which rows of `data.csv` justify it? Flag any change with no such reason.
3. Are any of the target numbers typed into the script or the tests as constants that the script prints? Flag it.
4. Do the tests test the real cleaning rules (one row per sample, missing-value code, unit), each with a small input where the right answer is known by hand? Or do they only check that the output equals Table 2?
5. Count the rows yourself in `data.csv`, independently of the script: total rows, duplicate `sample_id`s, `-999` values, rows in Fahrenheit. Do these counts agree with what the script drops and converts?
6. Anything else that looks wrong, risky or unexplained.
