# Technology layoffs | Workforce trend analysis

This SQL analysis tracks when reported technology layoffs rose or fell and which industries accounted for those changes.

## Run locally
```sh
python -m pip install -r requirements.txt
python run.py
```
Run the current workflow in DuckDB using the CSV in the repository. The original MySQL work is also available.

## Method
Aggregate reported counts by year-month and industry, calculate cumulative totals using window functions, and expose event counts and count coverage. Reconcile monthly totals to dated source records. Do not sum percentages or treat missing counts as zero.

## Limitations
These totals describe the records in the dataset. Missing values, repeat reports and changes in coverage can affect comparisons, and the source coverage needs verification. The dataset does not give a workforce denominator for calculating layoff rates.
