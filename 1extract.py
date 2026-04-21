#pip install pandas seaborn

import seaborn as sns
import pandas as pd

# Load built-in dataset
df = sns.load_dataset("tips")

# Show first 5 rows
print("Dataset Preview:\n", df.head(), "\n")

# Filter: bills greater than 20
high_bills = df[df["total_bill"] > 20]
print("Bills > 20:\n", high_bills.head(), "\n")

# Extract selected columns
selected = df[["total_bill", "tip", "day"]]
print("Selected Columns:\n", selected.head(), "\n")

# Average tip
avg_tip = df["tip"].mean()
print("Average Tip:", avg_tip)




# import pandas as pd

# # Load data
# df = pd.read_csv("data.csv")

# # Show first few rows
# print("Full Data:\n", df, "\n")

# # Filter: People from Mumbai
# mumbai_people = df[df["city"] == "Mumbai"]
# print("People from Mumbai:\n", mumbai_people, "\n")

# # Filter: Salary greater than 45000
# high_salary = df[df["salary"] > 45000]
# print("High Salary (>45000):\n", high_salary, "\n")

# # Extract specific columns
# names_and_salary = df[["name", "salary"]]
# print("Names and Salaries:\n", names_and_salary, "\n")

# # Calculate average salary
# avg_salary = df["salary"].mean()
# print("Average Salary:", avg_salary)



#dataset data.csv
# name,age,city,salary
# Diksha,22,Mumbai,40000
# Rahul,25,Pune,50000
# Anita,23,Delhi,45000
# Amit,28,Mumbai,60000
# Neha,21,Pune,38000