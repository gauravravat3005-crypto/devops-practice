
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

students = []

class Student(BaseModel):
    id: int
    name: str
    course: str
    marks: float = Field(ge=0, le=100)


@app.post("/students")
def add_student(student: Student):
    students.append(student)
    return {
        "message": "Student added successfully",
        "student": student
    }


@app.get("/students")
def get_students(course: str = None):

    if course:
        return [
            student for student in students
            if student.course.lower() == course.lower()
        ]

    return students


@app.get("/students/{id}")
def get_student(id: int):
    for student in students:
        if student.id == id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):

    for index, student in enumerate(students):
        if student.id == id:
            students[index] = updated_student
            return {
                "message": "Student updated successfully",
                "student": updated_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.delete("/students/{id}")
def delete_student(id: int):

    for student in students:
        if student.id == id:
            students.remove(student)
            return {
                "message": "Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
