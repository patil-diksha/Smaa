# text,target
# "bahut accha hai",1
# "ye product bekar hai",0
# "खूप छान आहे",1
# "bilkul bakwas",0
# "awesome product",1

import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("regional_twitter.csv")

# Convert sentiment labels
df["target"] = df["target"].map({0: "Negative", 1: "Positive"})

# Basic cleaning
df["text"] = df["text"].astype(str).str.lower().str.strip()

# Define simple regional stopwords
stopwords = set([
    "hai", "ye", "ka", "ki", "hai", "are", "the", "is",
    "ahe", "aahe", "hai", "haii"
])

# Function to remove stopwords
def clean_text(text):
    words = text.split()
    words = [w for w in words if w not in stopwords]
    return " ".join(words)

df["clean_text"] = df["text"].apply(clean_text)

# Separate sentiments
positive_text = " ".join(df[df["target"] == "Positive"]["clean_text"])
negative_text = " ".join(df[df["target"] == "Negative"]["clean_text"])

# Generate word clouds (use font for regional language support)
positive_wc = WordCloud(
    width=800,
    height=400,
    background_color="white",
    font_path="arial.ttf"   # change to a Unicode font if needed
).generate(positive_text)

negative_wc = WordCloud(
    width=800,
    height=400,
    background_color="black",
    font_path="arial.ttf"
).generate(negative_text)

# Display Positive Cloud
plt.figure()
plt.imshow(positive_wc)
plt.axis("off")
plt.title("Positive Sentiment Cloud (Regional)")
plt.show()

# Display Negative Cloud
plt.figure()
plt.imshow(negative_wc)
plt.axis("off")
plt.title("Negative Sentiment Cloud (Regional)")
plt.show()