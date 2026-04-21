import pandas as pd
import random
import seaborn as sns
import matplotlib.pyplot as plt
import re

# Load dataset
df = pd.read_csv("twitter_sentiment.csv")

# Clean data
df.dropna(inplace=True)

df["text"] = df["text"].astype(str)
df["text"] = df["text"].apply(lambda x: re.sub(r"http\S+", "", x))
df["text"] = df["text"].apply(lambda x: re.sub(r"[^a-zA-Z\s]", "", x))
df["text"] = df["text"].str.lower().str.strip()

# Convert sentiment
df["target"] = df["target"].map({0: "Negative", 1: "Positive"}).fillna("Unknown")

# Add realistic engagement
df["likes"] = df["target"].apply(lambda x: random.randint(200,500) if x=="Positive" else random.randint(10,200))
df["retweets"] = df["likes"] // random.randint(2,5)

# Save cleaned data
df.to_csv("twitter_cleaned_10K.csv", index=False)

print("Cleaned CSV saved successfully!")

# Visualization
sns.countplot(x="target", data=df)
plt.title("Sentiment Distribution")
plt.show()

sns.boxplot(x="target", y="likes", data=df)
plt.title("Likes by Sentiment")
plt.show()


#download twitter sentiment