from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Dữ liệu nội bộ trong bộ nhớ tạm - Chứa các trường nhạy cảm
orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,      # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_DELL_01" # Nhạy cảm - Cấm lộ!
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,       # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_LOGI_02"  # Nhạy cảm - Cấm lộ!
    }
]

# Schema đầy đủ cho dữ liệu nội bộ
class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

# Schema công khai - Chỉ chứa các trường an toàn cho khách hàng
class OrderResponse(BaseModel):
    id: int
    customer_name: str
    total_amount: float

# Sử dụng response_model để tự động filter và chuẩn hóa dữ liệu đầu ra
@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order 
            
    # Thay vì return dict kèm status 200, raise lỗi 404 đúng chuẩn RESTful
    raise HTTPException(status_code=404, detail="Order not found")

#test case