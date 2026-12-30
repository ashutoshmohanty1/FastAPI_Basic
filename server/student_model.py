from fastapi import FastAPI, HTTPException

from pydantic import BaseModel

# if i want run this then command is
# `uvicorn student_model:app --reload`

app = FastAPI()


class Student(BaseModel):
    student_name: str
    roll_number: int
    course: str
    age: int
    email: str
    phone: str | None = None


student_details = [
    {
        "student_name": "Ashok",
        "roll_number": 1,
        "course": "React",
        "age": 20,
        "email": "ashok@gmail.com",
        "phone": "9638520147",
        "password": "123456",
    },
    {
        "student_name": "Priya",
        "roll_number": 2,
        "course": "NodeJS",
        "age": 22,
        "email": "priya22@gmail.com",
        "phone": "9876543210",
        "password": "priya@123",
    },
    {
        "student_name": "Rahul",
        "roll_number": 3,
        "course": "Python",
        "age": 21,
        "email": "rahul.python@gmail.com",
        "phone": "9123456780",
        "password": "rahul#321",
    },
    {
        "student_name": "Sneha",
        "roll_number": 4,
        "course": "Java",
        "age": 23,
        "email": "sneha.java@gmail.com",
        "phone": "9988776655",
        "password": "sneha@java",
    },
    {
        "student_name": "Vikram",
        "roll_number": 5,
        "course": "React",
        "age": 24,
        "email": "vikram.react@gmail.com",
        "phone": "9012345678",
        "password": "vikram123",
    },
    {
        "student_name": "Anita",
        "roll_number": 6,
        "course": "Full Stack",
        "age": 22,
        "email": "anita.fs@gmail.com",
        "phone": "9090909090",
        "password": "anitaFS@2024",
    },
    {
        "student_name": "Kiran",
        "roll_number": 7,
        "course": "Data Science",
        "age": 25,
        "email": "kiran.ds@gmail.com",
        "phone": "9501234567",
        "password": "kiranDS#789",
    },
    {
        "student_name": "Meena",
        "roll_number": 8,
        "course": "UI/UX",
        "age": 20,
        "email": "meena.uiux@gmail.com",
        "phone": "9876501234",
        "password": "meenaUX@456",
    },
]


# it return all
@app.get("/")
def std_dtls():
    return student_details


# -----------------------------------------------


# it return specific details
@app.get("/", response_model=list[Student])
def std_dtls():
    return student_details


# if you use response_model then it filter
# and show only specific data

# what is response_model?
# response_model is a FastAPI feature that uses a Pydantic model to:
# 1. Validate response data.
# 2. Control the response structure.
# 3. Filter out unwanted fields.
# 4. Generate accurate API documentation.

# --------------------------------------------------

# search specific student according to roll


@app.get("/students/{roll}", response_model=Student)
def specific_student(roll: int):
    for specific_student in student_details:
        if specific_student["roll_number"] == roll:
            return specific_student
    raise HTTPException(status_code=404, detail="User not found")


# --------------------------------------------------------------------------


# add more student
@app.post("/add-student", response_model=Student)
def create_student(student: Student):
    for existing_student in student_details:
        if existing_student["roll_number"] == student.roll_number:
            raise HTTPException(status_code=400, detail="Student with this roll number already exists")

    student_details.append(student.model_dump())
    return student


# When a client sends JSON data,
# FastAPI validates it into a Pydantic BaseModel.
# You unpack `.model_dump()` into your database model to create a new record cleanly
