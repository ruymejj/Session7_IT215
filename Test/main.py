from fastapi import FastAPI, HTTPException, status, requests
from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime, timezone

app = FastAPI(
    title = "Manager Student"
)

class APIRespone(BaseModel):
    statusCode: int
    message: str
    data: Optional[Any]
    error: Optional[Any]
    timestamp: datetime
    path: str

def create_success(statusCode: int, message: str, data: Any, path: str ) -> APIRespone:
    return APIRespone(
        statusCode = statusCode,
        message = message,
        data = data,
        error = None,
        timestamp = datetime.now(timezone.utc).isoformat(),
        path = 
    )

#Định nghĩa client gửi lên
class StudentRequestDTO(BaseModel):
    username: str
    email: str
    password: str

#Định nghĩa trả về cho client
class StudentResponseDTO(BaseModel):
    username: str
    email: str

student_dtb = [
    {"id": 1, "username": "Quang Long", "email": "ruymej@gmail.com", "password": "123456"},
    {"id": 2, "username": "Xuân Tân", "email": "doxuantan1999@gmail.com", "password": "789012"},
    {"id": 3, "username": "Minh Đặng", "email": "minhdang12@gmail.com", "password": "000000"}
]

#Thêm sinh viên
@app.post("/students")
def create_student(student: StudentRequestDTO):
    student_id = len(student_dtb) + 1
    new_student = {
        "id": student_id,
        "username": student.username,
        "email": student.email,
        "password": student.password
    }
    student_dtb.append(new_student)
    # return {
    #     "status_code": status.HTTP_201_CREATED,
    #     "message": "Thêm thành công",
    #     "data": new_student
    # }
    return create_success(201, "Thêm thành công", new_student, )

#api lấy sinh viên theo id (không gửi lại password)

@app.get("/students/{student_id}",tags=["Students"], status_code= status.HTTP_200_OK, response_model= StudentResponseDTO)
def get_student(student_id: int):
    student_find = next((s for s in student_dtb if s.get("id") == student_id), None)
    if student_find is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Không tìm thấy"
        )
    # return {
    #     "status_code": status.HTTP_200_OK,
    #     "message": "Lấy id sinh viên thành công",
    #     "data": student_find
    # }
    return student_find

#Yêu cầu: trả về đúng cú pháp
# "status_code": status.HTTP_201_CREATED,
#         "message": "Thêm thành công",
#         "data": new_student
# Tuy nhiên ẩn thông tin password
