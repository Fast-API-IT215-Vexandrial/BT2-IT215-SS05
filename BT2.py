from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel
app = FastAPI()
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]
class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int
    
    
@app.post("/enrollments")
def create_enrollment(enrollment: EnrollmentCreate):
    for en in enrollments:
        if en.get("student_id") == enrollment.student_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Sinh viên đã đăng ký khoá này"
            )
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    enrollments.append(new_enrollment)
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }
    
#   STT

# Dữ liệu gửi lên

# Kết quả hiện tại

# Kết quả đúng mong muốn

# Lỗi phát hiện

# 1

# student_id = "SV001", course_id = 1

# in ra detail

# Báo lỗi học viên đã đăng ký khóa học này

# kiểm tra đăng ký trùng

# STT

# Dữ liệu gửi lên

# Kết quả hiện tại

# Kết quả đúng mong muốn

# Lỗi phát hiện

# 1

# student_id = "SV003", course_id = 1

#  đăng ký được

# Không báo lỗi

# Không có lỗi