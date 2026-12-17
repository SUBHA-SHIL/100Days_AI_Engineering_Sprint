# AI Dataset Explorer

A modular Python project for exploring, cleaning, analyzing, and visualizing employee datasets using Pandas, NumPy-compatible data workflows, and Matplotlib.

## Project Overview

AI Dataset Explorer is a beginner-friendly data processing application that automates essential steps in a data analysis workflow.

It loads an employee dataset from a CSV file, inspects its structure, handles missing values and duplicate records, performs statistical analysis, generates visualizations, and exports the cleaned dataset.

## Features

- Load datasets from CSV files.
- Inspect dataset dimensions, columns, and data types.
- Identify missing values and duplicate records.
- Clean data using median imputation and categorical placeholders.
- Calculate statistical summaries.
- Analyze employee counts and average salaries by department.
- Generate salary distribution and department comparison charts.
- Export the cleaned dataset as a CSV file.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Git and GitHub

## Project Structure

```text
day_06_Project-AI-Dataset-Explorer/
│
├── data/
│   └── sample_employees.csv
│
├── output/
│   └── cleaned_emp.csv
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── loader.py
│   ├── inspector.py
│   ├── cleaner.py
│   ├── analyzer.py
│   ├── visualizer.py
│   └── exporter.py
│
└── README.md
```

## Installation

Make sure Python is installed.

Install the required dependencies:

```bash
pip install pandas matplotlib
```

## How to Run

Open a terminal in the project directory:

```bash
python -m src.main
```

The application will:

1. Load the employee dataset.
2. Inspect the original data.
3. Clean missing values and duplicates.
4. Perform statistical analysis.
5. Generate three visualizations.
6. Export the cleaned dataset.

## Output

The processed dataset is saved to:

```text
output/cleaned_emp.csv
```

The application generates:

- Salary distribution histogram.
- Employee count by department.
- Average salary by department.

## Learning Outcomes

Through this project, I practised:

- Modular Python programming.
- Pandas data manipulation and cleaning.
- Statistical analysis.
- Data visualization with Matplotlib.
- CSV file handling.
- Python imports and project organization.

---

**Project:** 100 Days AI Engineering Sprint  
**Module:** Python & Engineering Foundations  
**Minor Project:** AI Dataset Explorer