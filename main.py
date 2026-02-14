from fastapi import FastAPI, HTTPException
from database import db
from pymongo import MongoClient
from models import Item, ItemInDB
from typing import List
from bson import ObjectId

MONGO_URL = "mongodb://localhost:27017"
client = MongoClient(MONGO_URL)
db = client["FASTAPIPYTHON_DB"]

app = FastAPI()

@app.post("/items/", response_model=ItemInDB)
def create_item(item: Item):
    item_dict = item.model_dump()
    result = db.items.insert_one(item_dict)
    item_dict["id"] = str(result.inserted_id)
    return item_dict

@app.get("/items/", response_model=List[ItemInDB])
def read_items():
    items = []
    for item in db.items.find():
        item["id"] = str(item["_id"])
        items.append((item))
    return items

@app.get("/items/{item_id}", response_model=ItemInDB)
def read_item(item_id: str):
    item = db.items.find_one({"_id": ObjectId(item_id)})
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    item["id"] = str(item["_id"])
    return item

@app.put("/items/{item_id}", response_model=ItemInDB)
def update_item(item_id: str, item: Item):
    result = db.items.update_one({"_id": ObjectId(item_id)}, {"$set": item.model_dump()})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    item_data = db.items.find_one({"_id": ObjectId(item_id)})
    item_data["id"] = str(item_data["_id"])
    return item_data

@app.delete("/items/{item_id}", response_model=dict)
def delete_item(item_id: str):
    result = db.items.delete_one({"_id": ObjectId(item_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"detail": "Item deleted"}   
