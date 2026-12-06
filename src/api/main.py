from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class OrderCreate(BaseModel):
    user_id : int
    product_id : int
    quantity : int

class UserCreate(BaseModel):
    name : str
    email : str

app = FastAPI()

products = [{"id": 1, "name" : "Ноутбук", "price": 50000},
            {"id": 2, "name" : "Монитор", "price": 20000},
            {"id": 3, "name" : "Мышь", "price": 800}]

users = [{"id": 1, "name":"Alex", "email" :"alex@test.com"},
         {"id": 2, "name":"Marina", "email" :"marina@test.com"}]

orders = []

@app.post("/orders",status_code=201)
def create_order(order: OrderCreate):
    new_order =  {
        "id": len(orders) +1,
        "user_id": order.user_id,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "message": "Заказ создан"
    }
    orders.append(new_order)
    return new_order

@app.get("/products")
def get_products(limit: int = 10, offset: int = 0):
    return {
        'limit': limit,
        'offset': offset,
        'products' : products[offset:offset + limit]
    }

@app.get("/products/{product_id}")
def get_product(product_id: int):
    for el in products:
        if el['id'] == product_id:
            return el
    raise HTTPException(status_code=404, detail="Товар не найден")


@app.post('/users',status_code=201)
def create_user(user : UserCreate):
    new_user =  {
        'id': len(users) + 1,
        'name': user.name,
        'email': user.email
    }
    users.append(new_user)
    return new_user

@app.get('/users')
def get_users():
    return users

@app.get('/users/{user_id}')
def get_user(user_id : int):
    for el in users:
        if el['id'] == user_id:
            return el
    raise HTTPException(status_code=404,detail='Пользователь не найден')

