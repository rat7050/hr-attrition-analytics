# Step 2: exploratory data analysis
import pandas as pd

df = pd.read_csv("data/cleaned/hr_employee_attrition_cleaned.csv")

# descriptive statistics
stats = df.describe().T.round(2)
print(stats)
stats.to_csv("data/cleaned/descriptive_statistics.csv")

# overall attrition
print("\nEmployees who left:", df["AttritionFlag"].sum())
print("Attrition rate:", round(df["AttritionFlag"].mean() * 100, 2), "%")

# attrition rate for different groups
for col in ["OverTime", "Department", "JobRole", "AgeGroup", "IncomeBand",
            "TenureBand", "MaritalStatus", "BusinessTravel"]:
    print("\nAttrition rate by", col)
    print((df.groupby(col)["AttritionFlag"].mean() * 100).round(1))

# correlation with attrition
numbers = df.select_dtypes("number").drop(columns=["EmployeeNumber"])
print("\nCorrelation with attrition:")
print(numbers.corr()["AttritionFlag"].sort_values().round(3))

# outliers using the IQR method
print("\nOutliers:")
for col in ["MonthlyIncome", "YearsAtCompany", "TotalWorkingYears"]:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    outliers = df[(df[col] < q1 - 1.5 * iqr) | (df[col] > q3 + 1.5 * iqr)]
    print(col, ":", len(outliers))
