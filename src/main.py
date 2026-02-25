from fastapi import FastAPI
from pydantic import BaseModel
from src.db import add_data, create_tables, get_all_data, get_element_by_id, remove_element_by_id

app = FastAPI()

create_tables()

class Product(BaseModel):
    name: str
    price: float
    category: str

@app.get("/products")
async def get_products(name = None, category = None):
    if name:
        return [data for data in get_all_data() if data['name'] == name]
    if category:
        return [data for data in get_all_data() if data['category'] == category]
    return get_all_data()

@app.get("/products/{product_id}")
async def get_product(product_id: int):
    return get_element_by_id(product_id)

@app.post("/products")
async def create_product(product: Product):
    return add_data(product.name, product.price, product.category)

@app.delete("/products/{product_id}")
async def delete_product(product_id: int):
    return remove_element_by_id(product_id)