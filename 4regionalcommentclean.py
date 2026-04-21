import pandas as pd
import re

# Sample dataset
data = {
    "comment": [
        "Awesome product!!! 😍",
        "bahut accha hai",
        "VERY GOOD!!!",
        "Not good 😡",
        "mast hai yaar",
        "   great   "
    ]
}

df = pd.DataFrame(data)

print("Original Data:\n", df, "\n")

# 1. Convert to lowercase
df["clean_comment"] = df["comment"].str.lower()

# 2. Remove emojis & special characters
df["clean_comment"] = df["clean_comment"].apply(
    lambda x: re.sub(r"[^a-zA-Z\s]", "", x)
)

# 3. Remove extra spaces
df["clean_comment"] = df["clean_comment"].str.strip()

# 4. Normalize common regional words (example)
replacements = {
    "bahut accha hai": "very good",
    "mast hai yaar": "very good"
}

df["clean_comment"] = df["clean_comment"].replace(replacements)

print("Cleaned Data:\n", df)