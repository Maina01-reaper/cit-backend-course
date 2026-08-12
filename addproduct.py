from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()


class ProductCreate(BaseModel):
    name: str
    price: float

products = []

@app.post("/products")
def create_product(product: ProductCreate):
    new_id = len(products) + 1
    new_product = {"id": new_id, "name": product.name, "price": product.price}
    products.append(new_product)
    return {"message": "Product created", "product": new_product}
