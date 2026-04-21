import seaborn as sns
import pandas as pd

# Load inbuilt dataset
df = sns.load_dataset("tips")

print("Original Data:\n", df.head(), "\n")

# 1. Check missing values
print("Missing Values:\n", df.isnull().sum(), "\n")

# 2. Fill missing values (example: tip column)
df["tip"].fillna(df["tip"].mean(), inplace=True)

# 3. Remove duplicates
df = df.drop_duplicates()

# 4. Convert data types (example)
df["size"] = df["size"].astype(int)

# 5. Standardize text (make all days uppercase)
df["day"] = df["day"].str.upper()

# 6. Filter out unrealistic values (example cleaning)
df = df[df["total_bill"] > 0]

print("Cleaned Data:\n", df.head())







# import pandas as pd

# # Load data
# df = pd.read_csv("data.csv")

# print("Original Data:\n", df, "\n")

# # 1. Handle missing values
# df["age"].fillna(df["age"].mean(), inplace=True)
# df["salary"].fillna(0, inplace=True)

# # 2. Remove duplicate rows
# df = df.drop_duplicates()

# # 3. Convert data types
# df["age"] = df["age"].astype(int)

# # 4. Standardize text (optional cleaning)
# df["city"] = df["city"].str.upper()

# # Final cleaned data
# print("Cleaned Data:\n", df)


# name,age,city,salary
# Diksha,22,Mumbai,40000
# Rahul,,Pune,50000
# Anita,23,Delhi,
# Amit,28,Mumbai,60000
# Rahul,,Pune,50000