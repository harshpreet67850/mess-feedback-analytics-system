# app_upgraded.py
import csv
import os
from textblob import TextBlob
from datetime import datetime, date
import pandas as pd
from colorama import Fore, Style, init
import matplotlib.pyplot as plt
import uuid

init(autoreset=True)

CSV_FILE = "feedback_data.csv"
EXCEL_FILE = "feedback_data.xlsx"
ADMIN_PASSWORD = "admin123"

# Initialize CSV if not exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Rating", "Comment", "Sentiment", "Polarity", "Timestamp"])

def analyze_sentiment(text):
    if not text or text.strip() == "":
        return {"sentiment": "Neutral", "polarity": 0.0}
    blob = TextBlob(text)
    polarity = round(blob.sentiment.polarity, 3)
    if polarity > 0.05:
        label = "Positive"
    elif polarity < -0.05:
        label = "Negative"
    else:
        label = "Neutral"
    return {"sentiment": label, "polarity": polarity}

def save_feedback_row(row):
    with open(CSV_FILE, "a", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(row)

def read_all_feedbacks():
    if not os.path.exists(CSV_FILE):
        return []
    df = pd.read_csv(CSV_FILE)
    return df

def print_colored_summary(df):
    total = len(df)
    pos = len(df[df['Sentiment'] == 'Positive'])
    neg = len(df[df['Sentiment'] == 'Negative'])
    neu = len(df[df['Sentiment'] == 'Neutral'])
    avg_rating = round(df['Rating'].mean(), 2) if total>0 else 0
    print("\n--- Mess Feedback Summary ---")
    print(f"Total feedbacks: {total}")
    print(Fore.GREEN + f"Positive: {pos}" + Style.RESET_ALL)
    print(Fore.YELLOW + f"Neutral: {neu}" + Style.RESET_ALL)
    print(Fore.RED + f"Negative: {neg}" + Style.RESET_ALL)
    print(f"Average Rating: {avg_rating}\n")

def export_to_excel(df):
    df.to_excel(EXCEL_FILE, index=False)
    print(f"Exported to {EXCEL_FILE}")

def save_charts(df):
    # Sentiment counts
    counts = df['Sentiment'].value_counts().reindex(['Positive','Neutral','Negative']).fillna(0)
    labels = counts.index.tolist()
    values = counts.values.tolist()

    # Pie chart
    plt.figure(figsize=(6,6))
    plt.pie(values, labels=labels, autopct='%1.1f%%', colors=['#4CAF50','#FFC107','#F44336'])
    plt.title("Sentiment Distribution")
    plt.savefig("sentiment_pie.png")
    plt.close()

    # Bar chart for ratings distribution
    plt.figure(figsize=(8,4))
    df['Rating'].value_counts().sort_index().plot(kind='bar')
    plt.title("Rating Distribution")
    plt.xlabel("Rating (1-5)")
    plt.ylabel("Count")
    plt.savefig("rating_bar.png")
    plt.close()

    print("Saved charts: sentiment_pie.png, rating_bar.png")

def add_feedback_interactive():
    print("\n--- Add Feedback ---")
    name = input("Enter your name: ").strip() or "Anonymous"
    while True:
        try:
            rating = float(input("Give rating (1-5): ").strip() or "0")
            if rating < 0 or rating > 5:
                print("Enter rating between 1 and 5")
                continue
            break
        except:
            print("Invalid rating. Enter number 1-5.")
    comment = input("Enter your feedback: ").strip()
    sentiment_res = analyze_sentiment(comment)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    uid = str(uuid.uuid4())[:8]
    row = [uid, name, rating, comment, sentiment_res['sentiment'], sentiment_res['polarity'], timestamp]
    save_feedback_row(row)
    print(Fore.GREEN + "\nFeedback saved successfully!" + Style.RESET_ALL)
    print(f"Sentiment: {sentiment_res['sentiment']} | Polarity: {sentiment_res['polarity']}")

def view_feedbacks(filter_opt=None):
    df = read_all_feedbacks()
    if df.empty:
        print("No feedbacks found.")
        return
    df['Timestamp_dt'] = pd.to_datetime(df['Timestamp'])
    if filter_opt == 'positive':
        df = df[df['Sentiment']=='Positive']
    elif filter_opt == 'negative':
        df = df[df['Sentiment']=='Negative']
    elif filter_opt == 'neutral':
        df = df[df['Sentiment']=='Neutral']
    elif filter_opt == 'today':
        today = pd.to_datetime(date.today())
        df = df[df['Timestamp_dt'].dt.date == today.date()]
    # Print top 10
    print("\n--- Showing feedbacks ---\n")
    for i, row in df.tail(10).iterrows():
        col = Fore.WHITE
        if row['Sentiment'] == 'Positive': col = Fore.GREEN
        elif row['Sentiment'] == 'Negative': col = Fore.RED
        elif row['Sentiment'] == 'Neutral': col = Fore.YELLOW
        print(col + f"[{row['ID']}] {row['Timestamp']} | {row['Name']} | Rating: {row['Rating']} | {row['Sentiment']} ")
        print("   ->", row['Comment'])
    print()
    print_colored_summary(df)

def admin_panel():
    pwd = input("Enter admin password: ").strip()
    if pwd != ADMIN_PASSWORD:
        print(Fore.RED + "Wrong password!" + Style.RESET_ALL)
        return
    while True:
        print("\n--- ADMIN PANEL ---")
        print("1. View all feedbacks")
        print("2. Export to Excel")
        print("3. Save charts as PNG")
        print("4. Delete a feedback by ID")
        print("5. Back to main menu")
        ch = input("Choose: ").strip()
        if ch == "1":
            view_feedbacks()
        elif ch == "2":
            df = read_all_feedbacks()
            if df.empty:
                print("No data to export.")
            else:
                export_to_excel(df)
        elif ch == "3":
            df = read_all_feedbacks()
            if df.empty:
                print("No data to create charts.")
            else:
                save_charts(df)
        elif ch == "4":
            fid = input("Enter feedback ID to delete: ").strip()
            df = read_all_feedbacks()
            if df.empty:
                print("No data.")
            elif fid not in df['ID'].values:
                print("ID not found.")
            else:
                df = df[df['ID'] != fid]
                df.to_csv(CSV_FILE, index=False)
                print("Deleted feedback and updated CSV.")
        elif ch == "5":
            break
        else:
            print("Invalid choice.")

def main_menu():
    while True:
        print("\n--- Smart Mess Feedback System ---")
        print("1. Add Feedback")
        print("2. View All Feedbacks")
        print("3. View Positive Feedbacks")
        print("4. View Negative Feedbacks")
        print("5. View Today's Feedbacks")
        print("6. Admin Panel")
        print("7. Export to Excel & Save Charts")
        print("8. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_feedback_interactive()
        elif choice == "2":
            view_feedbacks()
        elif choice == "3":
            view_feedbacks('positive')
        elif choice == "4":
            view_feedbacks('negative')
        elif choice == "5":
            view_feedbacks('today')
        elif choice == "6":
            admin_panel()
        elif choice == "7":
            df = read_all_feedbacks()
            if df.empty:
                print("No data.")
            else:
                export_to_excel(df)
                save_charts(df)
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()
