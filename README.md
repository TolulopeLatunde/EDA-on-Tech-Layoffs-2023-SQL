# Technology layoffs | Workforce trend analysis

Portfolio study of reported technology layoffs, not a complete census of employment losses.

## Run locally
```sh
python -m pip install -r requirements.txt
python run.py
```
The new DuckDB script reads the existing CSV without credentials. Original MySQL scripts and datasets are retained.

## Method
Aggregate reported counts by year-month and industry, calculate cumulative totals using window functions, and expose event counts and count coverage. Reconcile monthly totals to dated source records. Do not sum percentages or treat missing counts as zero.

## Limitations
Source provenance and completeness require verification. Reported layoffs are not a population-adjusted rate. Missing data, duplicate reporting and changing coverage can distort comparisons. No causal or current labour-market claims are made. Automated validation is configured; check workflow results.
