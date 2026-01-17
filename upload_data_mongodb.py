import pandas as pd
from pymongo import MongoClient
from urllib.parse import quote_plus

# CSV
df = pd.read_csv("spamham.csv")

# Raw credentials
username = "shrisantbarate_db_user"
password = "@Shri1717"   # raw password

# Encode credentials
username_enc = quote_plus(username)
password_enc = quote_plus(password)

# Build URI
mongo_uri = (
    f"mongodb+srv://{username_enc}:{password_enc}"
    f"@cluster0.4ugfxku.mongodb.net/pws_projects"
    f"?retryWrites=true&w=majority"
)

# Connect
client = MongoClient(mongo_uri)

db = client["pws_projects"]
collection = db["spam_ham"]

# Insert data
data = df.to_dict(orient="records")
collection.insert_many(data)

print(f"Inserted {len(data)} documents into MongoDB")
