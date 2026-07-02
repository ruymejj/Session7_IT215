from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
orders_db = []

class OrderCreateRequest(BaseModel):
    product_id: int
    quantity: int

@app.get("/products")
def get_products():
    return products_db

@app.get("/orders")
def get_orders():
    return orders_db

@app.post("/orders", status_code=status.HTTP_201_CREATED)
def create_order(order_data: OrderCreateRequest):
    # Bẫy dữ liệu 2: Số lượng đặt không hợp lệ (<= 0)
    if order_data.quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Số lượng mua phải lớn hơn 0"
        )
        
    product = next((p for p in products_db if p["id"] == order_data.product_id), None)
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sản phẩm không tồn tại"
        )
        
    if order_data.quantity > product["stock"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sản phẩm không đủ số lượng trong kho"
        )
        

    product["stock"] -= order_data.quantity
    
    new_order_id = len(orders_db) + 1
    total_price = order_data.quantity * product["price"]
    
    new_order = {
        "order_id": new_order_id,
        "product_id": product["id"],
        "product_name": product["name"],
        "quantity": order_data.quantity,
        "total_price": total_price
    }
    
    orders_db.append(new_order)
    
    return {
        "message": "Tạo đơn hàng thành công",
        "order": new_order
    }


# 1. Phân tích bài toán (Input/Output)
# Dữ liệu đầu vào (Input Schema):

# Yêu cầu Client gửi lên một request body dạng JSON gồm:

# product_id (kiểu số nguyên int): ID của sản phẩm muốn mua.

# quantity (kiểu số nguyên int): Số lượng sản phẩm muốn đặt.

# Dữ liệu đầu ra mong đợi (Output):

# Trường hợp thành công: Trả về mã trạng thái HTTP 201 Created, kèm thông tin chi tiết đơn hàng vừa tạo và cập nhật lại trừ bớt tồn kho (stock) trong database giả lập.

# Trường hợp thất bại: Trả về lỗi hệ thống thông qua mã HTTP 400 Bad Request hoặc HTTP 404 Not Found kèm thông báo lỗi cụ thể (Sản phẩm không tồn tại, Hàng tồn kho không đủ, hoặc Số lượng mua không hợp lệ).

# 2. Thiết kế các bước xử lý (Luồng logic)
# Mỗi khi nhận được request tạo đơn hàng, API sẽ kiểm tra tuần tự theo các bước sau:

# Bước 1: Tiếp nhận product_id và quantity từ request body.

# Bước 2: Kiểm tra điều kiện số lượng đầu vào: Nếu quantity <= 0, ngay lập tức chặn lại và trả về lỗi 400 Bad Request ("Số lượng mua phải lớn hơn 0").

# Bước 3: Tìm kiếm sản phẩm trong danh sách products_db theo product_id.

# Nếu không tìm thấy, trả về lỗi 404 Not Found ("Sản phẩm không tồn tại").

# Bước 4: Nếu tìm thấy sản phẩm, tiến hành so sánh: Đối chiếu quantity (số lượng đặt mua) với product["stock"] (số lượng tồn kho hiện tại).

# Nếu quantity > product["stock"], lập tức chặn lại và trả về lỗi 400 Bad Request ("Sản phẩm không đủ số lượng trong kho").

# Bước 5: Khi tất cả các điều kiện hợp lệ:

# Trừ bớt số lượng tồn kho của sản phẩm: product["stock"] -= quantity.

# Tính toán tổng tiền: total_price = quantity * product["price"].

# Khởi tạo bản ghi đơn hàng mới, tự động tăng id của đơn hàng và thêm (append) vào orders_db.

# Bước 6: Trả về HTTP status code 201 Created cùng thông tin đơn hàng thành công.