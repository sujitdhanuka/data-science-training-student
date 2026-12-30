# 1. Python for data science

The tools used in every later module. Start here even if you know another language.

## Key ideas

- **Lists and dictionaries**: hold small, mixed data. A comprehension builds one in a single readable line.
- **Functions**: give a step a name, so that it can be tested and reused.
- **NumPy arrays**: hold numbers of one type and work on all of them at once, without a Python loop.
- **pandas tables**: add column names, dates, joins and grouping.
- **Leakage**: is when a model learns from information that it would not have in real use.

## When to use what

| Situation | Use |
|---|---|
| A few values or mixed types | Lists and dictionaries |
| Large blocks of numbers | NumPy |
| Tables with named columns | pandas |
| Steps repeated for training and new data | A scikit-learn pipeline |

## Common mistakes

- Changing a NumPy slice and not noticing that the original changed too
- Joining two tables without checking the row count before and after
- Filling missing values or scaling before splitting the data
- Catching every error with a bare `except`

## Labs

| Lab | You will build |
|---|---|
| [01_python_basics](01_python_basics.ipynb) | A sales report in plain Python |
| [02_functions_and_classes](02_functions_and_classes.ipynb) | Input checks and a small alert class |
| [03_numpy](03_numpy.ipynb) | Store analysis without loops |
| [04_pandas](04_pandas.ipynb) | A correct three-table join |
| [05_data_cleaning](05_data_cleaning.ipynb) | A leak-free preparation pipeline |

## Class labs

Longer practice notebooks from classroom teaching, updated for current Python libraries. Labs first taught in R have been rewritten in Python.

| Lab | Topic |
|---|---|
| [01_jupyter_notebooks](class_labs/01_jupyter_notebooks.ipynb) | Jupyter notebooks |
| [02_python_basics](class_labs/02_python_basics.ipynb) | Python basics |
| [03_python_numpy_pandas](class_labs/03_python_numpy_pandas.ipynb) | Python, NumPy and pandas |
| [04_control_flow_and_functions](class_labs/04_control_flow_and_functions.ipynb) | Control flow and functions |
| [05_numpy_and_pandas](class_labs/05_numpy_and_pandas.ipynb) | NumPy and pandas with credit data |
| [06_pandas_preprocessing](class_labs/06_pandas_preprocessing.ipynb) | Preparing cricket data with pandas |
| [07_numpy_and_pandas_in_depth](class_labs/07_numpy_and_pandas_in_depth.ipynb) | NumPy and pandas in depth |
