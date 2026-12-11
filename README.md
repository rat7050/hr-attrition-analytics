# 📊 HR Attrition Analytics

### Understanding Employee Turnover Through Data Analytics

A data analytics project focused on understanding why employees leave an organization. The project uses Python for data cleaning and analysis, visualizations to identify patterns, and Power BI to present meaningful business insights.

---

## 📌 Project Overview

Employee attrition is one of the common challenges faced by organizations. Losing employees can affect productivity, increase recruitment costs, and create additional pressure on existing teams.

In this project, I analyzed employee data to understand attrition patterns and identify the factors associated with employees leaving the company.

**Main objective:** Find out which employees are more likely to leave and suggest ways to improve employee retention.

## 🎯 Problem Statement

Out of 1,470 employees, 237 employees left the organization, representing an attrition rate of approximately **16.1%**.

The project focuses on answering questions like:

- Which department has the highest employee attrition?
- Does overtime affect employee retention?
- Which age groups are more likely to leave?
- Does salary or work experience have any relationship with attrition?
- What steps can HR teams take to improve employee retention?

## 📂 Dataset Information

**Dataset:** IBM HR Analytics Employee Attrition Dataset

**Source:** [IBM Employee Attrition Dataset](https://github.com/IBM/employee-attrition-aif360)

| Information | Details |
|---|---|
| Total Records | 1,470 |
| Total Columns | 35 |
| Target Variable | Attrition |
| Data Type | Structured Employee Data |
| Missing Values | None |
| Duplicate Records | None |

The dataset contains employee information such as:

- Age and gender
- Department and job role
- Monthly income
- Job satisfaction
- Years at company
- OverTime
- Work experience

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data cleaning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Exploratory Data Analysis |
| Power BI | Interactive dashboard |
| Git & GitHub | Version control |

## ⚙️ Project Workflow

1. **Data Collection** – Used the IBM HR Analytics dataset.
2. **Data Cleaning** – Checked missing values, duplicates and unnecessary columns.
3. **Feature Engineering** – Created AttritionFlag, AgeGroup, IncomeBand and TenureBand.
4. **Exploratory Data Analysis** – Studied employee patterns and relationships.
5. **Data Visualization** – Created charts to understand attrition.
6. **Power BI Dashboard** – Prepared the data for HR-focused reporting.
7. **Business Recommendations** – Suggested practical ways to improve retention.

## 📈 Exploratory Data Analysis

During the analysis, I explored employee age, salary, experience, department, job role and satisfaction levels.

Some observations:

- Average employee age is approximately 36.9 years.
- Average monthly income is approximately 6,503.
- Average years at the company is 7 years.
- Some outliers were found in income and experience, but they were retained because they represented genuine senior employees.
- Most correlations with attrition were relatively weak.

## 📊 Key Visualizations

The project includes charts for understanding different employee attrition patterns.

**Some visualizations:**

![Attrition by Department and Job Role](visualizations/02_attrition_by_department_and_role.png)

*Employee attrition across different departments and job roles.*

![Attrition by Overtime](visualizations/03_attrition_by_overtime.png)

*Comparison of employee attrition based on overtime.*

All generated charts are available in the `visualizations` folder.

## 💡 Key Findings

The analysis highlighted several interesting patterns:

| No. | Finding |
|---|---|
| 1 | Employees working overtime have a higher attrition rate (30.5% vs 10.4%). |
| 2 | Sales Representatives have the highest attrition rate (39.8%). |
| 3 | Employees in their first two years have a higher attrition rate (29.8%). |
| 4 | Younger employees and employees with lower income leave more frequently. |
| 5 | Managers and Research Directors have relatively low attrition. |
| 6 | Level 1 employees working overtime show an attrition rate of 52.6%. |

## 📉 Power BI Dashboard

Power BI is used to present employee attrition information in an understandable format.

The dashboard is based on the cleaned employee dataset.

**Dashboard guide:** `powerbi/HR-Analysis-Dashboard.pbix`

## 🧠 Business Recommendations

Based on the analysis, here are some suggestions for HR teams:

1. Reduce unnecessary overtime and maintain a healthy work-life balance.
2. Provide proper guidance and mentorship to new employees.
3. Review salary and career growth opportunities for Sales Representatives and Laboratory Technicians.
4. Monitor employee satisfaction through regular feedback.
5. Focus on employee retention during the first two years.

## 📁 Project Structure

```text
hr-attrition-analytics/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│   └── hr_attrition_analysis.ipynb
│
├── scripts/
│   ├── 1_clean_data.py
│   ├── 2_eda.py
│   └── 3_charts.py
│
├── visualizations/
│
├── powerbi/
│   └── HR-Analysis-Dashboard.pbix
│
├── reports/
│
├── presentation/
│
├── git/
│
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Project

**Step 1: Clone the repository**

```bash
git clone https://github.com/rat7050/hr-attrition-analytics.git
```

**Step 2: Open the project folder**

```bash
cd hr-attrition-analytics
```

**Step 3: Install the required libraries**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Python scripts**

```bash
python scripts/1_clean_data.py
python scripts/2_eda.py
python scripts/3_charts.py
```

Run the commands from the main project directory.

## 📚 What I Learned

While working on this project, I got practical experience with:

- Working with a real-world structured HR dataset.
- Data cleaning and preprocessing using Pandas.
- Exploratory Data Analysis.
- Creating meaningful data visualizations.
- Understanding employee attrition patterns.
- Presenting analytical findings for business decisions.
- Managing project files using Git and GitHub.

## ⚠️ Important Note

This project is based on a publicly available IBM HR Analytics practice dataset. The findings show relationships and patterns in the data; they do not establish the actual causes of employee attrition.

## 👨‍💻 Author

**Ratnesh Kumar**

B.Tech – Artificial Intelligence & Data Science

GitHub: [@rat7050](https://github.com/rat7050)

LinkedIn: [Ratnesh Kumar](https://www.linkedin.com/in/ratnesh-kumar-692376338/)

---

⭐ If you find this project useful, feel free to explore the repository.

**Thanks for visiting my project!**