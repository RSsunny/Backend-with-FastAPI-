from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Item(BaseModel):
    name: str
    dis: str
    price: float
@app.get("/")
def read_root():
    return {"Project": "FastAPI Project"}
@app.get("/items")
def read_items():
    return {"items": ["item1", "item2"], "count": 2}

@app.post("/items")
def create_item(item: Item):
    return {"message": "Item created successfully", "item": item}