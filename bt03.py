from fastapi import FastAPI, Query, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]


@app.get("/")
def home():
    return {
        "message": "API quản lý sản phẩm"
    }


@app.get("/products")
def get_products(
    keyword: str = Query(default=None),
    max_price: float = Query(default=None)
):
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )

    result = products

    if keyword:
        result = [
            product
            for product in result
            if keyword.lower() in product["name"].lower()
        ]

    if max_price is not None:
        result = [
            product
            for product in result
            if product["price"] <= max_price
        ]

    return result