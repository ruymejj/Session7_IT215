from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel
from enum import Enum

app = FastAPI()

# 1. Định nghĩa Enum để loại bỏ "Magic String", quản lý trạng thái tập trung
class OrderStatus(str, Enum):
    PENDING = "PENDING"
    SHIPPING = "SHIPPING"
    DELIVERED = "DELIVERED"

# Mock Database
orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": OrderStatus.PENDING},
    {"id": 2, "customer_name": "Tran Thi B", "status": OrderStatus.SHIPPING}
]

# 2. Pydantic Model tự động validate status dựa trên Enum (Nếu gửi lên sai sẽ tự động trả về lỗi 422)
class StatusUpdate(BaseModel):
    status: OrderStatus

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    # Tìm kiếm đơn hàng
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    # SỬA LỖI LỌT LUỒNG: Sai thì raise lập tức để ngắt luồng xử lý phía dưới
    if not order:
        raise HTTPException(status_code=404, detail="Order not found!") 
        
    # Cập nhật trạng thái khi mọi thứ đã hợp lệ (Pydantic đã chặn sẵn nếu status sai)
    order["status"] = data.status

    return {"message": "Cập nhật thành công", "data": order}