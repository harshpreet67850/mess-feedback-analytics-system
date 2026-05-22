import firebase_admin
from firebase_admin import credentials, firestore

# Use your Firebase Admin SDK JSON key
cred = credentials.Certificate("path/to/your-servicekey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()
