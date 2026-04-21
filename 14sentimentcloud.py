import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("twitter_sentiment.csv")

# Convert sentiment labels
df["target"] = df["target"].map({0: "Negative", 1: "Positive"})

# Combine text for each sentiment
positive_text = " ".join(df[df["target"] == "Positive"]["text"])
negative_text = " ".join(df[df["target"] == "Negative"]["text"])

# Generate word clouds
positive_wc = WordCloud(width=800, height=400, background_color="white").generate(positive_text)
negative_wc = WordCloud(width=800, height=400, background_color="black").generate(negative_text)

# Display Positive Cloud
plt.figure()
plt.imshow(positive_wc)
plt.axis("off")
plt.title("Positive Sentiment Cloud")
plt.show()

# Display Negative Cloud
plt.figure()
plt.imshow(negative_wc)
plt.axis("off")
plt.title("Negative Sentiment Cloud")
plt.show()



# text,target
# "I love this product",1
# "This is terrible",0
# "Absolutely amazing experience",1
# "Worst service ever",0

# pip install pandas wordcloud matplotlib