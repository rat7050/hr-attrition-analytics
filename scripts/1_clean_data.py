# Step 1: load the data, check it, clean it and save the cleaned file
import pandas as pd

df = pd.read_csv("data/raw/hr_employee_attrition_raw.csv")

# look at the data
print("Rows and columns:", df.shape)
print(df.dtypes)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

# check for wrong values
print("YearsInCurrentRole > YearsAtCompany:", (df["YearsInCurrentRole"] > df["YearsAtCompany"]).sum())
print("YearsAtCompany > TotalWorkingYears:", (df["YearsAtCompany"] > df["TotalWorkingYears"]).sum())

# remove columns that have the same value in every row
same_value_cols = [col for col in df.columns if df[col].nunique() == 1]
print("Columns removed:", same_value_cols)
df = df.drop(columns=same_value_cols)

# new columns
df["AttritionFlag"] = (df["Attrition"] == "Yes").astype(int)
df["AgeGroup"] = pd.cut(df["Age"], [17, 25, 35, 45, 55, 100],
                        labels=["18-25", "26-35", "36-45", "46-55", "56+"])
df["IncomeBand"] = pd.cut(df["MonthlyIncome"], [0, 3000, 6000, 9000, 12000, 100000],
                          labels=["<3K", "3K-6K", "6K-9K", "9K-12K", "12K+"])
df["TenureBand"] = pd.cut(df["YearsAtCompany"], [-1, 2, 5, 10, 20, 100],
                          labels=["0-2 yrs", "3-5 yrs", "6-10 yrs", "11-20 yrs", "20+ yrs"])
df["JobSatisfactionLabel"] = df["JobSatisfaction"].map({1: "Low", 2: "Medium", 3: "High", 4: "Very High"})
df["WorkLifeBalanceLabel"] = df["WorkLifeBalance"].map({1: "Bad", 2: "Good", 3: "Better", 4: "Best"})

df.to_csv("data/cleaned/hr_employee_attrition_cleaned.csv", index=False)
print("Cleaned data saved. Shape:", df.shape)
