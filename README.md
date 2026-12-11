# Employee Attrition Analysis

A data analytics project on why employees leave a company. I cleaned the data, explored it in Python, made charts and built a Power BI dashboard.

## Project Overview
Employee attrition means employees leaving the company. This project finds out which employees leave the most and gives a few suggestions to reduce it.

## Problem Statement
237 out of 1,470 employees left the company (16.1%). Who is leaving, and what can the company do about it?

## Dataset Description
IBM HR Analytics Employee Attrition dataset (public practice dataset, from the [IBM GitHub repo](https://github.com/IBM/employee-attrition-aif360)).
- 1,470 rows, 35 columns
- Each row is one employee
- Target column: `Attrition` (Yes / No)
- Columns include age, department, job role, monthly income, overtime and satisfaction ratings

## Tools Used
Python (pandas, matplotlib, seaborn), Jupyter Notebook, Power BI, Git and GitHub

## Data Cleaning Process
- Missing values: none
- Duplicate rows: none
- Wrong values: none found
- Removed 3 columns that had the same value in every row (EmployeeCount, Over18, StandardHours)
- Added new columns: AttritionFlag, AgeGroup, IncomeBand, TenureBand

The data was already clean. Cleaned file: `data/cleaned/hr_employee_attrition_cleaned.csv`

## EDA
- Average age is 36.9, average income is 6,503 per month, average time at company is 7 years.
- All correlations with attrition are weak. Experience, job level and income have a small negative relation (more experience and pay, less attrition).
- Outliers found in monthly income and years at company. They are real senior employees, so I kept them.

The code is in `notebooks/hr_attrition_analysis.ipynb`.

## Visualizations
All charts are in the `visualizations` folder.

![Attrition by department and job role](visualizations/02_attrition_by_department_and_role.png)
![Attrition by overtime](visualizations/03_attrition_by_overtime.png)

## Power BI Dashboard
The dashboard uses the cleaned CSV file. Steps are in `powerbi/POWERBI_DASHBOARD_GUIDE.md`.

(Add dashboard screenshot here)

## Key Insights
1. Overtime employees leave more: 30.5% vs 10.4%.
2. Sales Representatives have the highest attrition: 39.8%.
3. The first two years are risky: 29.8% leave.
4. Young (18-25) and low paid (under 3,000) employees leave more.
5. Managers and Research Directors rarely leave.
6. Level 1 employees with overtime leave at 52.6%.

## Business Recommendations
1. Reduce overtime, especially for junior employees.
2. Give new joiners a mentor and regular check-ins in the first two years.
3. Review pay and growth for Sales Representatives and Laboratory Technicians.
4. Reduce unnecessary travel and check on work-life balance.

## Conclusion
Attrition is highest among young, new and low paid employees, overtime workers and Sales Representatives. The analysis shows relationships, not proven causes.

## Folder Structure
```
data/            raw and cleaned data
notebooks/       analysis notebook
scripts/         3 simple python scripts
visualizations/  charts
reports/         project report
presentation/    slides
powerbi/         dashboard guide
git/             git commands guide
```

## How to Run
```
pip install -r requirements.txt
python scripts/1_clean_data.py
python scripts/2_eda.py
python scripts/3_charts.py
```
Run these from the main project folder.
