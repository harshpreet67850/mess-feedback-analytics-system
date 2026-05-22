# project_health_check.py
import os
import csv
from datetime import datetime
from save_feedback import save_feedback, analyze_sentiment

# Firebase imports
try:
    import firebase_admin
    from firebase_admin import credentials, firestore
    FIREBASE_AVAILABLE = True
except:
    FIREBASE_AVAILABLE = False

CSV_FILE = "feedback_data.csv"
ANALYTICS_IMAGES = ["rating_bar.png", "sentiment_pie.png"]
REPORT = []

# 1️⃣ Check CSV file
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)
        if len(rows) > 1:
            REPORT.append(f"✅ CSV file '{CSV_FILE}' exists with {len(rows)-1} feedback entries")
        else:
            REPORT.append(f"⚠ CSV file '{CSV_FILE}' exists but empty")
else:
    REPORT.append(f"❌ CSV file '{CSV_FILE}' not found")

# 2️⃣ Test feedback saving
try:
    test_comment = "Project health check feedback"
    save_feedback("HealthCheck", 5, test_comment)
    REPORT.append("✅ Feedback saving test passed (row added to CSV)")
except Exception as e:
    REPORT.append(f"❌ Feedback saving test failed: {e}")

# 3️⃣ Test sentiment analysis
try:
    sentiment, polarity = analyze_sentiment("This is awesome!")
    REPORT.append(f"✅ Sentiment analysis working ('awesome' -> {sentiment}, polarity {polarity})")
except Exception as e:
    REPORT.append(f"❌ Sentiment analysis failed: {e}")

# 4️⃣ Check analytics images
for img in ANALYTICS_IMAGES:
    if os.path.exists(img):
        REPORT.append(f"✅ Analytics image '{img}' exists")
    else:
        REPORT.append(f"⚠ Analytics image '{img}' not found")

# 5️⃣ Firebase connection check
if FIREBASE_AVAILABLE:
    try:
        cred_path = "smart-mess-feedback-firebase-adminsdk-b56f193003.json"
        if os.path.exists(cred_path):
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred)
            db = firestore.client()
            REPORT.append("✅ Firebase connection OK")
        else:
            REPORT.append(f"⚠ Firebase JSON '{cred_path}' not found")
    except Exception as e:
        REPORT.append(f"❌ Firebase connection failed: {e}")
else:
    REPORT.append("⚠ Firebase module not installed, skipping check")

# 6️⃣ Print summary
print("\n===== SMART MESS FEEDBACK PROJECT HEALTH CHECK =====\n")
for r in REPORT:
    print(r)
print("\n===================================================\n")
