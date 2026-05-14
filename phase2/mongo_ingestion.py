from pymongo import MongoClient
import json

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Select database
db = client["ecommerce_project"]


def insert_json(file_path, collection_name):
    with open(file_path, "r") as file:
        data = json.load(file)

    # If data is one object, convert it to list
    if isinstance(data, dict):
        data = [data]

    # Clear old data before inserting new data
    db[collection_name].delete_many({})

    # Insert new data
    db[collection_name].insert_many(data)

    print(f"Inserted {len(data)} records into {collection_name}")


insert_json("data/user_affinity.json", "user_affinity")
insert_json("data/item_pairs.json", "item_pairs")
insert_json("data/cart_events.json", "cart_events")
insert_json("data/enriched_results.json", "enriched_results")