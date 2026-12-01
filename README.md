# Empirical Analysis of Insertion Sort

## Contents
- `src/insertion_sort.py` — insertion sort with comparison/shift counters.
- `src/merge_sort.py` — merge sort baseline.
- `src/benchmark.py` — repeatable experiment runner.
- `tests/test_project.py` — correctness and required-count tests.
- `results/benchmark_results.csv` — measured times and operation counts for 30 conditions.
- `results/worked_examples.csv` — required best/worst examples.
- `results/experiment_metadata.json` — environment and run settings.
- `charts/` — runtime and shift charts.
- `Project_Report.pdf` — concise one-page academic report.

## Requirements
Python 3.9+; `pandas`; `matplotlib`.

## Setup on Windows 11 (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install pandas matplotlib reportlab
```

## Run tests
```powershell
py tests/test_project.py
```

## Re-run experiments
```powershell
py src/benchmark.py
# Optional: py src/benchmark.py --repeats 5 --seed 42
```
The default uses 3 repetitions and records the median. Fresh runs overwrite `results/benchmark_results.csv`. Times vary by computer.

## Counting convention
A comparison is counted whenever `arr[j]` is compared with the current key. A shift is counted whenever an existing element is copied one position right. Placing the key in its final position is not counted as a shift.

## Required example counts
- `[4, 3, 2, 1]`: 6 comparisons, 6 shifts.
- `[1, 2, 3, 4]`: 3 comparisons, 0 shifts.

The included benchmark results were actually measured in the environment used to create this project. They are not expected to match exactly on other hardware.
