from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Initialize FastAPI application
app = FastAPI(title="Student API", version="1.0.0")

# ==================== Data Models ====================
# Define Pydantic models for request/response validation

class StudentBase(BaseModel):
    name: str
    email: str
    grade: int

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int

    class Config:
        from_attributes = True


# ==================== In-Memory Data Store ====================
# Store students in memory (will reset when server restarts)

students_db: List[dict] = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "grade": 10},
    {"id": 2, "name": "Bob Smith", "email": "bob@example.com", "grade": 11},
]

next_id = 3


# ==================== API Endpoints ====================
# Implement CRUD operations here

@app.get("/")
def read_root():
    """Welcome endpoint"""
    return {"message": "Welcome to Student API"}


@app.get("/students", response_model=List[Student])
def list_students(grade: Optional[int] = None):
    """Retrieve all students, optionally filtered by grade"""
    # TODO: Implement filtering by grade if provided
    return students_db


@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    """Retrieve a specific student by ID"""
    # TODO: Implement this endpoint
    pass


@app.post("/students", response_model=Student, status_code=201)
def create_student(student: StudentCreate):
    """Create a new student"""
    # TODO: Implement this endpoint
    pass


@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, student: StudentCreate):
    """Update an existing student"""
    # TODO: Implement this endpoint
    pass


@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int):
    """Delete a student"""
    # TODO: Implement this endpoint
    pass


if __name__ == "__main__":
    # To run this server, use: uvicorn starter-code:app --reload
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
