import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

def analyze_sentiment(text):
    # Download the sentiment lexicon if not already downloaded
    nltk.download('vader_lexicon')
    
    sia = SentimentIntensityAnalyzer()
    sentiment_scores = sia.polarity_scores(text)
    
    if sentiment_scores['compound'] > 0.05:
        return "positive"
    elif sentiment_scores['compound'] < -0.05:
        return "negative"
    else:
        return "neutral"

# Test the function
text = "I love working with local AI models!"
result = analyze_sentiment(text)
print(f"Text: {text}")
print(f"Local NLTK Result: {result}")

# Test with more examples
test_texts = [
    "This is amazing!",
    "I hate this product",
    "The weather is cloudy today"
]

print("\n--- Additional Tests ---")
for test_text in test_texts:
    result = analyze_sentiment(test_text)
    print(f"Text: '{test_text}' -> {result}")