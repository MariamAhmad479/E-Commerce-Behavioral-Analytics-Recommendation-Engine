from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce_project"]

print("\n1) USER AFFINITY")
for doc in db["user_affinity"].find({}, {"_id": 0}):
    print(doc)

print("\n2) ITEM PAIRS")
for doc in db["item_pairs"].find({}, {"_id": 0}):
    print(doc)

print("\n3) CART EVENTS")
for doc in db["cart_events"].find({}, {"_id": 0}):
    print(doc)

print("\n4) FINAL ENRICHED RESULTS")
for doc in db["enriched_results"].find({}, {"_id": 0}):
    print(doc)

print("\n5) HIGH DISCOUNT USERS ONLY")
for doc in db["enriched_results"].find(
    {"classification": "High_Discount"},
    {"_id": 0}
):
    print(doc)