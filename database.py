from pymongo import MongoClient

# Connection String
MONGO_URL = "mongodb://localhost:27017"

# Error handling
try:
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    # Check the connection
    client.server_info()
    print("Connected to MongoDB")
except Exception as error:
    print(f"Error connecting to MongoDB: {error}")

# Create a MongoDB client
client = MongoClient(MONGO_URL)

# Access the database
db = client["FASTAPIPYTHON_DB"]