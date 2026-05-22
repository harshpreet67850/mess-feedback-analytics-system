import csv
import uuid
from datetime import datetime
from textblob import TextBlob

CSV_FILE = "feedback_data.csv"

def save_feedback(name, rating, comment):
    feedback_id = str(uuid.uuid4())[:8]
    sentiment, polarity = analyze_sentiment(comment)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([feedback_id, name, rating, comment, sentiment, polarity, timestamp])
def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        return "Positive", polarity
    elif polarity < 0:
        return "Negative", polarity
    else:
        return "Neutral", polarity
