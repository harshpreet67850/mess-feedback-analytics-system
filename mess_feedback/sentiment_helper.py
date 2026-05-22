from textblob import TextBlob

def analyze_sentiment(feedback_text):
    """
    Analyzes the sentiment of given feedback text.
    Returns sentiment type and polarity score.
    """
    blob = TextBlob(feedback_text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {"sentiment": sentiment, "polarity": polarity}
