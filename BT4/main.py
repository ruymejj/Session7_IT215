from fastapi import FastAPI, HTTPException, status

app = FastAPI()


orders_dict = {
    1: {"code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
}

@app.get("/orders/{order_id}/payment")
def get_order_payment_history(order_id: int):
    try:

        order_payment = orders_dict.get(order_id)
        
        if not order_payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Đơn hàng không tồn tại trên hệ thống!"
            )
            
        return {
            "order_id": order_id,
            "code": order_payment["code"],
            "payment_status": order_payment["payment_status"],
            "method": order_payment["method"]
        }
        
    except HTTPException as http_ex:
        raise http_ex
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Hệ thống gặp sự cố nội bộ. Vui lòng liên hệ quản trị viên để được hỗ trợ."
        )


# 1. Phân tích Input/Output
# Dữ liệu đầu vào (Input): order_id (kiểu số nguyên int) nhận qua đường dẫn URL (Path Parameter). Ví dụ: /orders/1/payment.

# Dữ liệu đầu ra (Output):

# Thành công (HTTP 200 OK): Trả về thông tin trạng thái thanh toán và phương thức thanh toán của đơn hàng đó.

# Thất bại (HTTP 404 Not Found / HTTP 500 Internal Server Error): Trả về thông báo lỗi dạng JSON an toàn, thân thiện, đã ẩn hoàn toàn các thông tin kỹ thuật thô (Stack Trace).

# 2. Đề xuất giải pháp lưu trữ và tra cứu
# Giải pháp 1: Lưu trữ dữ liệu dạng Mảng (List)

# Dữ liệu được giữ nguyên cấu trúc mảng tuần tự ban đầu.

# Khi tra cứu, hệ thống dùng vòng lặp (hoặc List Comprehension) duyệt qua từng phần tử từ đầu đến cuối (Linear Search) để so sánh id đơn hàng với order_id yêu cầu.

# Giải pháp 2: Lưu trữ dữ liệu dạng Bảng tra cứu nhanh (Dict)

# Chuyển đổi cấu trúc mảng ban đầu thành một Dictionary (Hash Map) với Key chính là id của đơn hàng và Value là các thông tin chi tiết liên quan.

# Khi tra cứu, hệ thống truy cập trực tiếp bằng Key (O(1)): orders_dict.get(order_id).
