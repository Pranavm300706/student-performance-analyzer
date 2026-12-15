# Student Performance Analyzer

A Python capstone project that cleans and analyzes student marks data
(500 students, 5 subjects) using Python, NumPy, Pandas and Matplotlib.

## What it does
- Cleans the data: duplicates, missing values, outliers, inconsistent text, dates
- Adds Total, Average, Grade and Result columns
- EDA: IQR outliers, correlation, covariance, percentiles
- Builds a 2x3 Matplotlib dashboard
- Exports `cleaned_students.csv` and `summary.json`

## Key findings
- Study hours vs average marks: correlation 0.77 (strongest factor)
- Students with attendance above 85% average about 12.5 marks more than those below 65%
- Statistics is the weakest subject (average 55.5)
- 49 of 500 students are at risk (average < 40 or attendance < 65%)

## How to run

```
python -m pip install -r requirements.txt
python main.py
```

## Files
- `main.py` runs the full analysis and dashboard
- `loader.py`, `analysis.py`, `charts.py` are the modules
- `part1.py`, `part2.py`, `numpy_part.py` are the Python core, OOP and NumPy exercises
- `test_load.py` tests safe CSV loading with try/except/else/finally

## Dashboard
![Dashboard](dashboard.png)
