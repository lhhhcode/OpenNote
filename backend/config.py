import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
NOTES_DIR = os.path.join(DATA_DIR, "notes")
UPLOADS_DIR = os.path.join(DATA_DIR, "uploads")

SECRET_KEY = "opennote-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(NOTES_DIR, exist_ok=True)
os.makedirs(UPLOADS_DIR, exist_ok=True)