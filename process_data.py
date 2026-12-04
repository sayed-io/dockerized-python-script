
import pandas as pd

# Read CSV file
df = pd.read_csv("data/data.csv")

# Display original dataset
print("\n===== EMPLOYEE DATA =====")
print(df)

# Display dataset information
print("\n===== DATASET INFORMATION =====")
print(df.info())

# Display statistical summary
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# Display average salary
print("\n===== AVERAGE SALARY =====")
print(df["Salary"].mean())

# Display department-wise employee count
print("\n===== DEPARTMENT-WISE EMPLOYEES =====")
print(df["Department"].value_counts())

print("\nData processing completed successfully!")
