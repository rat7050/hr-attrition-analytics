# Step 3: make the charts and save them in the visualizations folder
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/cleaned/hr_employee_attrition_cleaned.csv")
folder = "visualizations/"

def rate(column):
    # attrition rate (%) for each group in a column
    return (df.groupby(column)["AttritionFlag"].mean() * 100).round(1)

# 1. department and job role
dept = rate("Department").sort_values()
role = rate("JobRole").sort_values()
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
axes[0].barh(dept.index, dept.values, color="steelblue")
axes[0].set_title("Attrition Rate by Department")
axes[0].set_xlabel("Attrition rate (%)")
axes[1].barh(role.index, role.values, color="steelblue")
axes[1].set_title("Attrition Rate by Job Role")
axes[1].set_xlabel("Attrition rate (%)")
plt.tight_layout()
plt.savefig(folder + "02_attrition_by_department_and_role.png")
plt.close()

# 2. overtime
overtime = rate("OverTime")
plt.figure(figsize=(6, 4.5))
plt.bar(["No Overtime", "Overtime"], overtime.values, color=["steelblue", "indianred"])
plt.title("Attrition Rate: Overtime vs No Overtime")
plt.ylabel("Attrition rate (%)")
plt.tight_layout()
plt.savefig(folder + "03_attrition_by_overtime.png")
plt.close()

# 3. age group and tenure
age = rate("AgeGroup")
tenure = rate("TenureBand")
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
axes[0].bar(age.index, age.values, color="steelblue")
axes[0].set_title("Attrition Rate by Age Group")
axes[0].set_xlabel("Age group")
axes[0].set_ylabel("Attrition rate (%)")
axes[1].bar(tenure.index, tenure.values, color="steelblue")
axes[1].set_title("Attrition Rate by Tenure")
axes[1].set_xlabel("Years at company")
axes[1].set_ylabel("Attrition rate (%)")
plt.tight_layout()
plt.savefig(folder + "04_attrition_by_age_and_tenure.png")
plt.close()

# 4. income histogram and box plot
fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
sns.histplot(data=df, x="MonthlyIncome", hue="Attrition", bins=30, multiple="stack", ax=axes[0])
axes[0].set_title("Monthly Income Distribution by Attrition")
sns.boxplot(data=df, x="Attrition", y="MonthlyIncome", ax=axes[1])
axes[1].set_title("Monthly Income: Stayed vs Left")
plt.tight_layout()
plt.savefig(folder + "05_income_distribution_and_boxplot.png")
plt.close()

# 5. income band
income = rate("IncomeBand")
plt.figure(figsize=(7, 4.5))
plt.bar(income.index, income.values, color="steelblue")
plt.title("Attrition Rate by Income Band")
plt.xlabel("Monthly income band")
plt.ylabel("Attrition rate (%)")
plt.tight_layout()
plt.savefig(folder + "06_attrition_by_income_band.png")
plt.close()

# 6. correlation heatmap
columns = ["Age", "MonthlyIncome", "JobLevel", "TotalWorkingYears", "YearsAtCompany",
           "YearsInCurrentRole", "YearsSinceLastPromotion", "YearsWithCurrManager",
           "DistanceFromHome", "JobSatisfaction", "EnvironmentSatisfaction",
           "WorkLifeBalance", "StockOptionLevel", "AttritionFlag"]
plt.figure(figsize=(11, 8.5))
sns.heatmap(df[columns].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(folder + "07_correlation_heatmap.png")
plt.close()

# 7. job satisfaction and work-life balance
sat = rate("JobSatisfactionLabel")[["Low", "Medium", "High", "Very High"]]
wlb = rate("WorkLifeBalanceLabel")[["Bad", "Good", "Better", "Best"]]
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
axes[0].bar(sat.index, sat.values, color="steelblue")
axes[0].set_title("Attrition Rate by Job Satisfaction")
axes[0].set_ylabel("Attrition rate (%)")
axes[1].bar(wlb.index, wlb.values, color="steelblue")
axes[1].set_title("Attrition Rate by Work-Life Balance")
axes[1].set_ylabel("Attrition rate (%)")
plt.tight_layout()
plt.savefig(folder + "09_attrition_by_satisfaction_and_worklife.png")
plt.close()

print("Charts saved in", folder)
