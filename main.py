from fastapi import FastAPI, HTTPException

# Khởi tạo ứng dụng FastAPI
app = FastAPI()

# Danh sách khóa học mẫu
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "DB101",
        "name": "Database Basic",
        "level": "beginner",
        "price": 1800000
    }
]

# API kiểm tra trạng thái hoạt động của hệ thống
@app.get("/health")
def health_check():
    return {
        "message": "API is running"
    }

# API lấy toàn bộ danh sách khóa học
@app.get("/courses")
def get_courses():
    return courses

# API xem chi tiết một khóa học theo id
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):

    # Nếu id nhỏ hơn hoặc bằng 0 thì trả về lỗi 400
    if course_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="course_id phải lớn hơn 0"
        )

    # Duyệt danh sách khóa học để tìm id phù hợp
    for course in courses:
        if course["id"] == course_id:
            return course

    # Nếu không tìm thấy khóa học thì trả về lỗi 404
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )