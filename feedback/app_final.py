# app_final.py
import csv
import os
import uuid
from datetime import datetime, date
from textblob import TextBlob
import pandas as pd
from colorama import Fore, Style, init
import matplotlib.pyplot as plt

init(autoreset=True)

CSV_FILE = "feedback_data.csv"
EXCEL_FILE = "feedback_data.xlsx"
ADMIN_PASSWORD = "admin123"

# Ensure CSV header for advanced schema
ADV_HEADER = ["ID","Name","Rating","Comment","Sentiment","Polarity","Timestamp"]
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(ADV_HEADER)

def analyze_sentiment(text):
    if not isinstance(text, str) or text.strip() == "":
        return "Neutral", 0.0
    blob = TextBlob(text)
    polarity = round(blob.sentiment.polarity, 3)
    if polarity > 0.05:
        label = "Positive"
    elif polarity < -0.05:
        label = "Negative"
    else:
        label = "Neutral"
    return label, polarity

def save_feedback_row(uid, name, rating, comment, sentiment, polarity, timestamp):
    with open(CSV_FILE, "a", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([uid, name, rating, comment, sentiment, polarity, timestamp])

def read_all_feedbacks():
    # Always return DataFrame with correct columns (even if file empty)
    try:
        df = pd.read_csv(CSV_FILE, dtype=str)
        # ensure columns exist and order
        for col in ADV_HEADER:
            if col not in df.columns:
                df[col] = ""
        df = df[ADV_HEADER]
        # Convert types
        df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce').fillna(0)
        df['Polarity'] = pd.to_numeric(df['Polarity'], errors='coerce').fillna(0.0)
        df['Timestamp'] = df['Timestamp'].fillna("")
        return df
    except Exception as e:
        print("Error reading CSV:", e)
        # create new safe df
        return pd.DataFrame(columns=ADV_HEADER)

def print_colored_summary(df_all):
    total = len(df_all)
    pos = len(df_all[df_all['Sentiment']=='Positive'])
    neg = len(df_all[df_all['Sentiment']=='Negative'])
    neu = len(df_all[df_all['Sentiment']=='Neutral'])
    avg_rating = round(df_all['Rating'].mean(), 2) if total>0 else 0
    print("\n--- Mess Feedback Summary ---")
    print(f"Total feedbacks: {total}")
    print(Fore.GREEN + f"Positive: {pos}")
    print(Fore.YELLOW + f"Neutral: {neu}")
    print(Fore.RED + f"Negative: {neg}")
    print(f"Average Rating: {avg_rating}\n")

def export_to_excel(df):
    try:
        df.to_excel(EXCEL_FILE, index=False)
        print(Fore.GREEN + f"Exported to {EXCEL_FILE}")
    except Exception as e:
        print("Excel export error:", e)

def save_charts(df):
    if df.empty:
        print("No data to create charts.")
        return
    # Sentiment counts (keep order Positive, Neutral, Negative)
    counts = df['Sentiment'].value_counts().reindex(['Positive','Neutral','Negative']).fillna(0)
    labels = counts.index.tolist()
    values = counts.values.tolist()

    # Pie chart
    try:
        plt.figure(figsize=(6,6))
        plt.pie(values, labels=labels, autopct='%1.1f%%', colors=['#4CAF50','#FFC107','#F44336'])
        plt.title("Sentiment Distribution")
        plt.savefig("sentiment_pie.png")
        plt.close()
    except Exception as e:
        print("Pie chart error:", e)

    # Bar chart for rating distribution
    try:
        plt.figure(figsize=(8,4))
        df['Rating'].value_counts().sort_index().plot(kind='bar')
        plt.title("Rating Distribution")
        plt.xlabel("Rating (1-5)")
        plt.ylabel("Count")
        plt.savefig("rating_bar.png")
        plt.close()
    except Exception as e:
        print("Bar chart error:", e)

    print(Fore.GREEN + "Saved charts: sentiment_pie.png, rating_bar.png")

def add_feedback_interactive():
    print("\n--- Add Feedback ---")
    name = input("Enter your name (leave blank for Anonymous): ").strip() or "Anonymous"
    while True:
        try:
            rating = input("Give rating (1-5): ").strip()
            rating_val = float(rating) if rating != "" else 0.0
            if rating_val < 0 or rating_val > 5:
                print("Enter rating between 1 and 5")
                continue
            break
        except:
            print("Invalid rating. Enter number 1-5.")
    comment = input("Enter your feedback: ").strip()
    sentiment, polarity = analyze_sentiment(comment)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    uid = str(uuid.uuid4())[:8]
    save_feedback_row(uid, name, rating_val, comment, sentiment, polarity, timestamp)
    color = Fore.WHITE
    if sentiment == "Positive": color = Fore.GREEN
    elif sentiment == "Negative": color = Fore.RED
    elif sentiment == "Neutral": color = Fore.YELLOW
    print(color + "\nFeedback saved successfully!")
    print(color + f"ID: {uid} | Sentiment: {sentiment} | Polarity: {polarity}")

def view_feedbacks(filter_opt=None, search_term=None):
    df = read_all_feedbacks()
    if df.empty:
        print("No feedbacks found.")
        return
    # convert timestamp for filtering
    df['Timestamp_dt'] = pd.to_datetime(df['Timestamp'], errors='coerce')
    filtered = df.copy()
    if filter_opt == 'positive':
        filtered = df[df['Sentiment']=='Positive']
    elif filter_opt == 'negative':
        filtered = df[df['Sentiment']=='Negative']
    elif filter_opt == 'neutral':
        filtered = df[df['Sentiment']=='Neutral']
    elif filter_opt == 'today':
        today = date.today()
        filtered = df[df['Timestamp_dt'].dt.date == today]
    if search_term:
        st = str(search_term).lower()
        filtered = filtered[filtered.apply(lambda r: st in str(r['Comment']).lower() or st in str(r['Name']).lower() or st in str(r['ID']).lower(), axis=1)]

    print("\n--- Showing feedbacks ---\n")
    # show last 20 rows
    for i, row in filtered.tail(20).iterrows():
        col = Fore.WHITE
        if row['Sentiment'] == 'Positive': col = Fore.GREEN
        elif row['Sentiment'] == 'Negative': col = Fore.RED
        elif row['Sentiment'] == 'Neutral': col = Fore.YELLOW
        print(col + f"[{row['ID']}] {row['Timestamp']} | {row['Name']} | Rating: {row['Rating']} | {row['Sentiment']}")
        print("   ->", row['Comment'])
    print()
    print_colored_summary(filtered)

def admin_panel():
    pwd = input("Enter admin password: ").strip()
    if pwd != ADMIN_PASSWORD:
        print(Fore.RED + "Wrong password!")
        return
    while True:
        print("\n--- ADMIN PANEL ---")
        print("1. View all feedbacks")
        print("2. Search feedbacks (by name/ID/comment)")
        print("3. Export to Excel")
        print("4. Save charts as PNG")
        print("5. Delete a feedback by ID")
        print("6. Clear ALL feedbacks (use carefully)")
        print("7. Back to main menu")
        ch = input("Choose: ").strip()
        if ch == "1":
            view_feedbacks()
        elif ch == "2":
            s = input("Enter search term: ").strip()
            view_feedbacks(search_term=s)
        elif ch == "3":
            df = read_all_feedbacks()
            if df.empty:
                print("No data to export.")
            else:
                export_to_excel(df)
        elif ch == "4":
            df = read_all_feedbacks()
            if df.empty:
                print("No data to create charts.")
            else:
                save_charts(df)
        elif ch == "5":
            fid = input("Enter feedback ID to delete: ").strip()
            df = read_all_feedbacks()
            if df.empty:
                print("No data.")
            elif fid not in df['ID'].values:
                print("ID not found.")
            else:
                df2 = df[df['ID'] != fid]
                df2.to_csv(CSV_FILE, index=False)
                print(Fore.GREEN + "Deleted feedback and updated CSV.")
        elif ch == "6":
            confirm = input(Fore.RED + "ARE YOU SURE? Type YES to delete ALL feedbacks: ").strip()
            if confirm == "YES":
                with open(CSV_FILE, "w", newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(ADV_HEADER)
                print(Fore.GREEN + "All feedbacks cleared.")
            else:
                print("Canceled.")
        elif ch == "7":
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
        print("8. Search feedbacks (quick)")
        print("9. Exit")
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
            s = input("Enter search term (name/id/comment): ").strip()
            view_feedbacks(search_term=s)
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()
