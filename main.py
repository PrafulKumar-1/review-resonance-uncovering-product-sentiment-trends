import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
from datetime import datetime

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Synthetic data (replace with your actual data loading)
data = {
    'review': [
        "This product is amazing! I love it.",
        "It's okay, nothing special.",
        "Terrible experience. Waste of money.",
        "Good value for the price.",
        "The worst product I've ever bought.",
        "Excellent! Highly recommended.",
        "Mediocre. Could be better.",
        "Fantastic! Works perfectly.",
        "Disappointed. Didn't meet expectations.",
        "Great product, fast delivery.",
        "This broke after only a week!",
        "I am so happy with this purchase!",
        "It's alright, I guess.",
        "Completely useless.",
        " exceeded my expectations!",
    ],
    'date': [
        '2023-01-15',
        '2023-01-20',
        '2023-02-01',
        '2023-02-10',
        '2023-02-15',
        '2023-03-01',
        '2023-03-10',
        '2023-03-15',
        '2023-04-01',
        '2023-04-10',
        '2023-04-15',
        '2023-05-01',
        '2023-05-10',
        '2023-05-15',
        '2023-06-01'
    ]
}
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])

# Sentiment Analysis using VADER
analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    scores = analyzer.polarity_scores(text)
    compound_score = scores['compound']
    if compound_score >= 0.05:
        return 'positive'
    elif compound_score <= -0.05:
        return 'negative'
    else:
        return 'neutral'

df['sentiment'] = df['review'].apply(get_sentiment)

# Numerical sentiment score
def get_sentiment_score(text):
    scores = analyzer.polarity_scores(text)
    return scores['compound']

df['sentiment_score'] = df['review'].apply(get_sentiment_score)

# Time series analysis (monthly average sentiment)
df['month'] = df['date'].dt.to_period('M')
monthly_sentiment = df.groupby('month')['sentiment_score'].mean()

# Plotting the sentiment trend
plt.figure(figsize=(12, 6))
monthly_sentiment.plot(kind='line', marker='o')
plt.title('Monthly Average Sentiment Score')
plt.xlabel('Month')
plt.ylabel('Average Sentiment Score')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Print some results
print(df.head())
print("\nMonthly Sentiment Trend:")
print(monthly_sentiment)