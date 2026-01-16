from fastapi import APIRouter, HTTPException, status
from models.item import Item, ItemResponse
from typing import List

router = APIRouter()

items: List[Item] = [
    Item(id=1, name="Laptop", description="High-performance laptop", price=999.99, in_stock=True),
    Item(id=2, name="Mouse", description="Wireless mouse", price=29.99, in_stock=True),
    Item(id=3, name="Keyboard", description="Mechanical keyboard", price=79.99, in_stock=False),
    Item(id=4, name="Monitor", description="4K UHD monitor", price=399.99, in_stock=True),
    Item(id=5, name="Printer", description="All-in-one printer", price=149.99, in_stock=False),
    Item(id=6, name="Webcam", description="HD webcam", price=89.99, in_stock=True),
    Item(id=7, name="Headphones", description="Noise-cancelling headphones", price=199.99, in_stock=True),
    Item(id=8, name="Speakers", description="Bluetooth speakers", price=59.99, in_stock=False),
    Item(id=9, name="External Hard Drive", description="2TB external hard drive", price=119.99, in_stock=True),
    Item(id=10, name="USB Flash Drive", description="128GB USB flash drive", price=19.99, in_stock=True),
]

@router.get("/", response_model=List[ItemResponse])
def get_items():
    return items

@router.get("/{id}", response_model=ItemResponse)
def get_item_by_id(id: int):
    if id < 0 or id >= len(items):
        raise HTTPException(status_code=400, detail="Invalid item ID")
    for item in items:
        if item.id == id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@router.get("/paginated/")
def get_filtered_paginated_items(skip: int = 0, limit: int = 10, in_stock: bool = True):
    filtered_items = [item for item in items if item.in_stock == in_stock]
    print(f"Filtered items: {filtered_items}")
    return filtered_items[skip : skip + limit]

@router.post("/", status_code=201)
def create_item(item: Item):
    items.append(item)
    return {"item_name": item.name, "item_price": item.price}

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(id: int):
    for item in items:
        if item.id == id:
            items.remove(item)
            return
    raise HTTPException(status_code=404, detail="Item not found")

