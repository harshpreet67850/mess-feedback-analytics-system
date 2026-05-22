import csv
from textblob import TextBlob
import os

CSV_FILE = "feedback_data.csv"

# Initialize CSV if not exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Rating", "Comment", "Sentiment"])

# Function to calculate sentiment
def analyze_sentiment(text):
    score = TextBlob(text).sentiment.polarity
    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

# Take feedback
print("\n--- Smart Mess Feedback System ---\n")
name = input("Enter your name: ")
rating = input("Give rating (1-5): ")
comment = input("Enter your feedback: ")

sentiment = analyze_sentiment(comment)

# Save to CSV
with open(CSV_FILE, "a", newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow([name, rating, comment, sentiment])

print("\nFeedback saved successfully!")

# ANALYTICS
positive = negative = neutral = 0

with open(CSV_FILE, "r", encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["Sentiment"] == "Positive":
            positive += 1
        elif row["Sentiment"] == "Negative":
            negative += 1
        else:
            neutral += 1

print("\n--- Mess Feedback Summary ---")
print(f"Total Positive Feedback: {positive}")
print(f"Total Negative Feedback: {negative}")
print(f"Total Neutral Feedback: {neutral}")
