from fastapi import fastapi,FTTPException
from pydantic import BaseModel,Field

app=fastapi()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class productcreat(BaseModel):
    id:int |None=None
    name:str =Field(...,min=1,max=100)
    price:float =Field(...,gt=0)

@app.post("/product")
def them(product:productcreat):
    products.append(product)
    return {"message":"thêm thành công"}


@app.get("/product")
def show_all():
    return {"message":"danh sách","date":products}

@app.delete("/product/{product_id}")
def xoa(product_id:int):
    for i in products:
        if i["id"]==product_id:
            products.remove(i)
            return {"message":"xóa thành công"}
        
    raise FTTPException(status=404,detail= "Product not found")
    












