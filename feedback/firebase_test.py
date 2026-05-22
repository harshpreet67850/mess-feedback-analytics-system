import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase
cred = credentials.Certificate("smart-mess-feedback-firebase-adminsdk-b56f193003.json")
firebase_admin.initialize_app(cred)

# Firestore client
db = firestore.client()

# Test read collection 'feedback'
try:
    docs = db.collection('feedback').stream()
    print("✅ Firebase connection successful. Feedback documents:")
    for doc in docs:
        print(doc.id, doc.to_dict())
except Exception as e:
    print("❌ Firebase connection failed:", e)
